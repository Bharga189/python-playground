# Python 3.15 — real-world encoding scenarios

Three production situations affected by PEP 686, each backed by an example executed on 2026-12-08. The 3.14.3 and 3.15.2 runs use the same source files; only the interpreter changes. See [the verification log](#verification-log).

## Scenario 1 — A Windows log shipper receives UTF-8 after the upgrade

- **Situation:** a service writes human-readable logs to stdout; a sidecar reads raw bytes, assumes the Windows ANSI code page, and indexes the text. The service is upgraded from 3.14 to 3.15.
- **Before (3.14.3):** `sys.stdout.encoding` is `cp1252`; `"café"` is emitted as `b'caf\xe9'` — one byte for `é`.
- **After (3.15.2):** `sys.stdout.encoding` is `utf-8`; the same text is `b'caf\xc3\xa9'` — two bytes. A consumer still decoding cp1252 sees `cafÃ©`.
- **When to adopt:** any service or CLI whose stdout/pipes cross a process or host boundary and is upgraded to 3.15.
- **When not to:** a deployment pinned to 3.14 can keep the old contract, but should still pass an explicit encoding so the eventual upgrade is deliberate.
- **Tradeoffs:** the shipper's decoder and byte-size assumptions must change together; per-character byte counts for non-ASCII text increase under UTF-8 (`é` 1 → 2 bytes, `€` 1 → 3, `😀` 4). Keeping the old bytes requires `PYTHONUTF8=0` for the whole tree.
- **Example:** [`examples/01_utf8_default.py`](examples/01_utf8_default.py)
- **Verification:** run on both interpreters; the script asserts the default matches `sys.flags.utf8_mode`.

| Dimension | 3.14.3 (baseline) | 3.15.2 | Evidence |
|---|---|---|---|
| `sys.flags.utf8_mode` | 0 | 1 | observed |
| `sys.stdout.encoding` | `cp1252` | `utf-8` | observed |
| Implicit file bytes for `café` | `b'caf\xe9'` | `b'caf\xc3\xa9'` | observed |
| Explicit `encoding="utf-8"` | `b'caf\xc3\xa9'` | `b'caf\xc3\xa9'` | observed |
| `encoding="locale"` | `b'caf\xe9'` | `b'caf\xe9'` | observed |
| `locale.getencoding()` | `cp1252` | `cp1252` | observed |

Measured 3.14.3 output:

```text
version:            3.14.3
utf8_mode:          0
stdout encoding:    cp1252
preferred encoding: cp1252
locale encoding:    cp1252
implicit file:      b'caf\xe9'
explicit utf-8:     b'caf\xc3\xa9'
encoding='locale':  b'caf\xe9'
PASS: file and stdout defaulted to the locale (cp1252)
```

Measured 3.15.2 output:

```text
version:            3.15.2
utf8_mode:          1
stdout encoding:    utf-8
preferred encoding: utf-8
locale encoding:    cp1252
implicit file:      b'caf\xc3\xa9'
explicit utf-8:     b'caf\xc3\xa9'
encoding='locale':  b'caf\xe9'
PASS: file and stdout defaulted to UTF-8 (PEP 686)
```

Migration sketch:

```python
# Log producer: make the contract explicit instead of relying on either default.
sys.stdout.reconfigure(encoding="utf-8")

# Shipper: decode what the producer actually emits.
text = raw_bytes.decode("utf-8", errors="replace")
```

## Scenario 2 — A legacy file importer starts failing after the upgrade

- **Situation:** an importer reads vendor files that are genuinely Windows-1252, without an `encoding` argument. It worked for years on 3.14. After the 3.15 upgrade it crashes or produces mojibake.
- **Before (3.14.3):** implicit `open()` uses the locale codec, here cp1252, so `b'caf\xe9'` reads as `café`.
- **After (3.15.2):** implicit `open()` uses UTF-8; the same bytes raise `UnicodeDecodeError: unexpected end of data at byte 3`. Passing `encoding="locale"` reads them correctly because the locale is still cp1252; `locale.getencoding()` reports it even while `getpreferredencoding(False)` reports UTF-8.
- **When to adopt:** any reader of files whose real encoding is known but not declared.
- **When not to:** do not use `encoding="locale"` as a blanket fix for files from mixed sources — it makes behavior machine-dependent. Name the codec (`cp1252`, `latin-1`, `utf-8-sig`) whenever it is known.
- **Tradeoffs:** explicit codecs are more verbose but stable; `encoding="locale"` preserves today's behavior on this host but changes with the host locale. Detecting a codec by guesswork is not a fix.
- **Example:** [`examples/02_opt_out_inheritance.py`](examples/02_opt_out_inheritance.py) (shows `encoding="locale"` and the `-X` vs `PYTHONUTF8` distinction)
- **Verification:** the example runs on 3.15.2 and asserts the opt-out scope; the decode failure was reproduced separately.

| Dimension | 3.14.3 | 3.15.2 | Evidence |
|---|---|---|---|
| Implicit read of `b'caf\xe9'` | `café` | `UnicodeDecodeError` | observed |
| `open(..., encoding="locale")` | `café` | `café` | observed |
| `locale.getencoding()` | `cp1252` | `cp1252` | observed |
| `locale.getpreferredencoding(False)` | `cp1252` | `utf-8` | observed |

Measured decode result on 3.15.2:

```text
implicit read: UnicodeDecodeError unexpected end of data at byte 3
encoding=locale: 'caf\xe9' | locale: cp1252
```

Measured opt-out scope on 3.15.2:

```text
default:        parent_mode=1 child_mode=1 stdout=utf-8
-X utf8=0:      parent_mode=0 child_mode=1 stdout=cp1252
PYTHONUTF8=0:   parent_mode=0 child_mode=0 stdout=cp1252
encoding='locale' bytes: b'caf\xe9' (locale=cp1252)
PASS: -X utf8=0 is process-local; PYTHONUTF8=0 reaches children
```

## Scenario 3 — CI finds implicit I/O before the runtime swap

- **Situation:** a team plans the 3.15 upgrade and wants to find every `open()` that depends on the platform default before the behavior changes in production.
- **Before:** the test suite runs without encoding warnings; implicit calls are invisible until the upgrade.
- **After:** CI adds `-X warn_default_encoding -W error::EncodingWarning`; an implicit open fails the gate, and the same call with `encoding="utf-8"` passes. The 3.15 notes recommend this opt-in warning for the transition.
- **When to adopt:** during any 3.14 → 3.15 migration, especially for services that read third-party files or spawn subprocesses.
- **When not to:** as a permanent blanket error if legacy dependencies emit warnings you cannot fix yet; start with warnings visible, then ratchet.
- **Tradeoffs:** the warning only covers code paths that honor PEP 597; it is a detector, not a proof that every boundary is explicit. Fixing warnings can produce a large, low-risk diff.
- **Example:** [`examples/03_audit_implicit_io.py`](examples/03_audit_implicit_io.py)
- **Verification:** exit 1 with `EncodingWarning` for implicit I/O and exit 0 for explicit encoding, on both runtimes.

| Dimension | 3.14.3 | 3.15.2 | Evidence |
|---|---|---|---|
| Implicit open under the audit | exit 1, `EncodingWarning` | exit 1, `EncodingWarning` | observed |
| Explicit `encoding="utf-8"` | exit 0 | exit 0 | observed |
| Behavior being prevented | silent locale dependency | default changes to UTF-8 | [S2](SOURCES.md#s2), [S3](SOURCES.md#s3) |

Measured output (identical on both):

```text
implicit encoding: exit=1 EncodingWarning=True
explicit encoding: exit=0
PASS: the audit gate fails implicit text I/O and passes explicit codecs
```

<a id="verification-log"></a>

## Verification log

- **Date:** 2026-12-08, 11:02 +05:30 (05:32 UTC)
- **3.14.3:** installed CPython, Windows, `sys.stdout.encoding=cp1252`, `utf8_mode=0`
- **3.15.2:** portable CPython embeddable build, `tags/v3.15.2:5e58eaa`, Oct 25 2026, `utf8_mode=1`, `stdout=utf-8`, `locale.getencoding()=cp1252`
- **Commands** (from `briefings/python/2026-12-08/`):

```bash
python examples/01_utf8_default.py
python examples/03_audit_implicit_io.py

$PY315 examples/01_utf8_default.py
$PY315 examples/02_opt_out_inheritance.py
$PY315 examples/03_audit_implicit_io.py
```

- **Result:** every run exited 0 and printed `PASS`; no stderr output.
- **Existing pack:** all **23/23** example and solution scripts passed on 3.14.3 and 3.15.2, executed from each script's directory with a 90-second timeout. The pack was not modified.
- **Not verified:** macOS and Linux defaults, CPython 3.15.0/3.15.1 specifically, free-threaded builds, third-party libraries, and `PYTHONIOENCODING` interactions. The cp1252 result is specific to this Windows host's locale.
- **Cleanup:** the portable 3.15.2 runtime used for verification is not part of the deliverable.
