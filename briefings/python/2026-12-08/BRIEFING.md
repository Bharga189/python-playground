# Python 3.15 — briefing 2026-12-08

- **Latest stable:** 3.15.2 (2026-10-25) — [S1](SOURCES.md#s1)
- **Window covered:** 2026-10-09 (3.15.0) → 2026-10-25 (3.15.2)
- **Baseline:** `learn/python-strings`, tested on **3.14.3** (Windows), targets 3.11+
- **Confidence:** high — release dates and encoding behavior come from python.org, the 3.15 docs, and a measured 3.14.3 vs 3.15.2 comparison
- **Network verified:** 2026-12-08 11:02 +05:30 (05:32 UTC)

## TL;DR

- **3.15.2 is the current 3.15 patch** (2026-10-25), an expedited security release that distrusts compromised eMudhra intermediate CA keys, hardens `tarfile.tar_filter`, and rejects a malformed cookie case. 3.15.0 shipped on 2026-10-09. [S1](SOURCES.md#s1), [S4](SOURCES.md#s4)
- **PEP 686 makes UTF-8 the default text encoding** for files, stdio, and pipes. On this Windows machine, `open()` with no `encoding` produced `b'caf\xe9'` on 3.14.3 and `b'caf\xc3\xa9'` on 3.15.2. [S2](SOURCES.md#s2), [S3](SOURCES.md#s3)
- **`str` itself did not change.** Code points, `len()`, slicing, encode/decode, and the pack's grapheme lessons are unaffected; this is an I/O-boundary change, not a new string model.
- **Explicit codecs still win.** `encoding="utf-8"` produced the same bytes on both versions; `encoding="locale"` preserved the old cp1252 bytes even on 3.15.2. `PYTHONUTF8=0` disables UTF-8 mode, while `-X utf8=0` affects only the current process — a child launched without the env var reverts to 3.15's UTF-8 default. [S2](SOURCES.md#s2), [S3](SOURCES.md#s3)
- **The pack still runs on 3.15.2:** all 23 example/solution scripts passed on both 3.14.3 and 3.15.2. The comparison found **3 outdated claims, 1 missing note, and 5 claims that still hold** about default encoding.

## What changed

| Date | Version | Change | Impact | Source |
|---|---|---|---|---|
| 2026-10-09 | 3.15.0 | PEP 686: UTF-8 mode enabled by default; files, stdio, and pipes default to UTF-8; `encoding="locale"` remains available | Windows and legacy-locale code sees different bytes and default codecs | [S2](SOURCES.md#s2), [S3](SOURCES.md#s3), [S4](SOURCES.md#s4) |
| 2026-10-09 | 3.15.0 | `locale.getdefaultlocale()` undeprecated; `setlocale()` gains `@`-modifier support | Locale-aware code has a supported API again; not a string-model change | [S2](SOURCES.md#s2) |
| 2026-10-25 | 3.15.2 | Security release: distrust compromised eMudhra intermediate CA keys (`CVE-2026-115557`), reject link destinations in `tarfile.tar_filter` (`CVE-2026-114583`), reject negative cookie versions (`gh-160300`) | Upgrade from 3.15.0/3.15.1 for the CA and archive fixes | [S1](SOURCES.md#s1) |

No new `str` methods or changed string semantics were found in the reviewed What's New and release material. The string-relevant change in this window is **where the default encoding comes from**, not what a `str` is.

## Why it matters

**Default file I/O changed on the platform where it used to be most surprising.** Before 3.15, `open("notes.txt")` on Windows used the ANSI code page (here cp1252), so a UTF-8 file containing `é` could fail or turn into mojibake. On 3.15.2 the same call uses UTF-8. The reverse is now the risk: a file actually written in cp1252 and read without `encoding` will raise `UnicodeDecodeError` or decode to the wrong characters. [S2](SOURCES.md#s2), [S3](SOURCES.md#s3)

**The change reaches stdout and pipes, not just files.** `sys.stdout.encoding` was `cp1252` on 3.14.3 and `utf-8` on 3.15.2. A log shipper or test that assumed one byte for `é` now receives two. The bytes are valid UTF-8, but any consumer decoding with a legacy codec sees `cafÃ©`. [S3](SOURCES.md#s3)

**The old and new behavior are both reachable, but the switch has a sharp edge.** `encoding="locale"` asks for the real locale codec regardless of UTF-8 mode, and `locale.getencoding()` still reports `cp1252` here even though `locale.getpreferredencoding(False)` reports `utf-8`. For subprocess trees, `-X utf8=0` is process-local: a plain child under 3.15 starts in UTF-8 again. `PYTHONUTF8=0` in the environment is what propagates. [S2](SOURCES.md#s2), [S3](SOURCES.md#s3), and measured.

**3.15.2 is not just a feature release.** The expedited CA-key distrust and archive-filter fixes are operational security reasons to prefer 3.15.2 over earlier 3.15 patches. [S1](SOURCES.md#s1)

## Breaking changes and migrations

| Change | Who breaks | Smallest safe migration | Source |
|---|---|---|---|
| `open()` without `encoding` now uses UTF-8 | Code reading/writing cp1252, Latin-1, or other locale files without an explicit codec | Pass the file's real codec; use `encoding="locale"` only when the file really is locale-encoded | [S2](SOURCES.md#s2), [S3](SOURCES.md#s3) |
| stdio and pipes now default to UTF-8 | Log shippers, byte-count assertions, tests expecting locale bytes | Decode UTF-8 end to end; update byte expectations; pass `encoding` at subprocess boundaries | [S3](SOURCES.md#s3) |
| `locale.getpreferredencoding(False)` returns UTF-8 under UTF-8 mode | Code using it to discover the locale codec | Use `locale.getencoding()`, which ignores UTF-8 mode | [S3](SOURCES.md#s3) |
| `-X utf8=0` only affects the current process | Parent processes pinning legacy output while spawning workers | Set `PYTHONUTF8=0` in the environment for the whole process tree | measured; [S2](SOURCES.md#s2) |
| Explicit `encoding="utf-8"` behavior | No change | Keep explicit codecs at every boundary | [S2](SOURCES.md#s2) |

Audit recipe recommended by the 3.15 notes: run with `-X warn_default_encoding` and treat `EncodingWarning` as an error to find calls that rely on the default. [S2](SOURCES.md#s2)

## Security and deprecations

- **3.15.2 (2026-10-25)** is an expedited security release. It blocks the compromised eMudhra intermediate CA keys (`CVE-2026-115557`), rejects links that replace the destination in `tarfile.tar_filter` (`CVE-2026-114583`), and rejects cookies with a negative version (`gh-160300`). [S1](SOURCES.md#s1)
- No string-specific security advisory was found in the sources reviewed.
- Python 3.15 is the current feature series; no end-of-life date for 3.15 was verified in these sources. The 3.15 release schedule is PEP 790 (linked from the docs), not reviewed here. [S2](SOURCES.md#s2)

## What did *not* change

- **`str` remains a sequence of Unicode code points.** `len()` still counts code points, not grapheme clusters; slicing can still split a cluster. The pack's level 2 and level 3 lessons remain correct. [S2](SOURCES.md#s2)
- **Explicit encoding and error policies are unchanged.** `encode("utf-8")`, `decode("utf-8")`, `errors="replace"`, and `errors="backslashreplace"` behave as before. [S2](SOURCES.md#s2)
- **Source files are still UTF-8 by default.** The change is about runtime text I/O defaults, not the encoding of Python source. [S3](SOURCES.md#s3)
- **`encoding="locale"` still means the locale codec**, even under UTF-8 mode; this was fixed in 3.11 and is the escape hatch now. [S2](SOURCES.md#s2), [S3](SOURCES.md#s3)
- **The pack's scripts are compatible.** All 23 passed on 3.15.2 and 3.14.3; ASCII-safe output remains valid on both.

## What to watch

- Future 3.15 maintenance releases (the series is still receiving bug and security fixes). No announced-but-unshipped string feature was verified.
- **3.15.1 was not separately reviewed**, so do not infer its exact contents from this briefing; 3.15.2 is later and is the version to target. [S1](SOURCES.md#s1)
- The pack's Windows advice should become version-conditional rather than being deleted: 3.11–3.14 still default to the legacy code page, and 3.15 can be put back into that mode.

## Provenance

All measurements were taken on 2026-12-08 with CPython **3.14.3** (installed) and CPython **3.15.2** (portable Windows embeddable build, `tags/v3.15.2:5e58eaa`, 2026-10-25). Full outputs and commands are in [SCENARIOS.md](SCENARIOS.md#verification-log); the pack comparison is in [COMPARISON.md](COMPARISON.md).
