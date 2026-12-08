# Python 3.15 — `learn/python-strings` existing vs latest

- **Baseline read:** [`learn/python-strings`](../../../learn/python-strings/README.md), 35 files, README says tested on **Python 3.14.3** (Windows) and targets **3.11+**.
- **Compared against:** CPython **3.15.2** (2026-10-25), with PEP 686 UTF-8 defaults.
- **Runtime check:** the full pack — 23 example and solution scripts — passed **23/23 on 3.14.3** and **23/23 on 3.15.2**.
- **Verdict:** **needs minor updates** — no code breaks, but the default-encoding guidance is now version-conditional and one 3.15 behavior is unmentioned.

## Claim-by-claim

| # | Existing claim (file:line) | Status | Latest fact | Evidence | Action |
|---|---|---|---|---|---|
| 1 | "Tested on Python 3.14.3 (Windows). The pack targets Python 3.11+." ([`README.md:5`](../../../learn/python-strings/README.md)) | current | Still true; 3.15.2 is within 3.11+, and all scripts also pass there. The 3.15 default is not recorded. | measured | keep; add 3.15.2 to the tested line |
| 2 | ASCII-safe output is used "so they work in Windows terminals with a legacy code page." ([`README.md:7`](../../../learn/python-strings/README.md)) | outdated | 3.15 defaults stdio to UTF-8 (measured `sys.stdout.encoding` = `utf-8`); a legacy code page now applies to 3.11–3.14 or 3.15 with UTF-8 mode disabled. ASCII-safe output is still portable. | [S2](SOURCES.md#s2), [S3](SOURCES.md#s3), measured | update rationale, keep the practice |
| 3 | "Python 3.11 or newer." ([`README.md:21`](../../../learn/python-strings/README.md)) | current | Correct, but 3.11–3.14 and 3.15 do not share the same default encoding. | measured | keep; add a version-behavior note |
| 4 | "Python's default source encoding is UTF-8; on Windows, the console/pipe encoding may still be a legacy code page unless UTF-8 mode is enabled." ([`PROS_CONS.md:63`](../../../learn/python-strings/PROS_CONS.md)) | outdated | In 3.15 UTF-8 mode is enabled by default, so console/pipe default to UTF-8; the legacy caveat is now the opt-out case, not the default. Source encoding statement remains true. | [S2](SOURCES.md#s2), [S3](SOURCES.md#s3), measured | update the second half |
| 5 | "On Windows, `sys.stdout.encoding` may be `cp1252` ... Run with `python -X utf8` or set `PYTHONUTF8=1` / `PYTHONIOENCODING=utf-8` when diagnosing." ([`runbook.md:21`](../../../learn/python-strings/03-real-time-usage/runbook.md)) | outdated | On 3.15.2, `sys.stdout.encoding` is `utf-8` by default. `-X utf8` is unnecessary unless UTF-8 mode was disabled; `-X utf8=0` is the reverse switch. `-X` does not reach child processes, `PYTHONUTF8` does. | [S2](SOURCES.md#s2), measured | update with a 3.15 branch |
| 6 | "Check `sys.stdout.encoding`, container locale, and the shipper's decoder." ([`runbook.md:85`](../../../learn/python-strings/03-real-time-usage/runbook.md)) | current | Still the right diagnostic; on 3.15 expect `utf-8` unless the deployment opted out. | measured | keep |
| 7 | "Emit UTF-8 end to end; use `ascii()` or `backslashreplace` for diagnostic logs; configure the shipper explicitly." ([`runbook.md:87`](../../../learn/python-strings/03-real-time-usage/runbook.md)) | current | Still correct — and now matches the 3.15 default rather than fighting it. | [S2](SOURCES.md#s2) | keep |
| 8 | "`text.encode("utf-8")` and `data.decode("utf-8")` are explicit at I/O boundaries." ([`02-advanced/README.md:37`](../../../learn/python-strings/02-advanced/README.md)) | current | Explicit codecs behave identically on 3.14.3 and 3.15.2; this is the recommended migration. | [S2](SOURCES.md#s2), measured | keep; emphasize more |
| 9 | The pack says nothing about Python 3.15's PEP 686 default-encoding change. | missing | 3.15 makes UTF-8 the default for files, stdio, and pipes; `encoding="locale"` and `PYTHONUTF8=0` preserve the old behavior. | [S2](SOURCES.md#s2), [S3](SOURCES.md#s3) | add a short version section and link an example |

Status values: `current`, `outdated`, `wrong`, `missing`, `removed`.

**Totals:** 5 current, 3 outdated, 1 missing, 0 wrong.

## What still holds

- **ASCII-safe example output.** It remains the safest cross-version choice, even though 3.15 no longer needs it for its own default. The pack's 23 scripts passed unchanged on both runtimes.
- **Explicit UTF-8 at I/O boundaries.** This is exactly the migration the 3.15 docs recommend; the pack already teaches it in [`02-advanced/README.md:37`](../../../learn/python-strings/02-advanced/README.md).
- **The Unicode model and grapheme material.** Code points, normalization, `casefold()`, `len()` vs grapheme clusters, and emoji truncation are untouched by PEP 686.
- **UTF-8 source files.** The change concerns runtime text I/O, not source encoding.
- **The runbook's end-to-end UTF-8 advice and diagnostic checks** remain correct; only the "may be cp1252" premise needs a version condition.

## Patch plan

1. **Add 3.15.2 to the tested line and state the delta.** In `README.md:5`, record that 3.15.2 also passes and that 3.15 defaults text I/O to UTF-8 (PEP 686). Risk: low.
2. **Reword the ASCII-safe rationale.** In `README.md:7`, say the examples stay ASCII-safe for 3.11–3.14 and for 3.15 with UTF-8 mode disabled, not because 3.15 terminals are legacy. Risk: low.
3. **Make the version notes conditional.** In `PROS_CONS.md:63`, replace "may still be a legacy code page unless UTF-8 mode is enabled" with "3.15 enables UTF-8 mode by default; 3.11–3.14 and `PYTHONUTF8=0` use the locale code page." Mention `locale.getencoding()`. Risk: low.
4. **Split the runbook diagnostic.** In `03-real-time-usage/runbook.md:21`, document 3.15+ (`utf-8` default), 3.11–3.14 (`cp1252` possible), the reverse switch `-X utf8=0`, why `PYTHONUTF8=0` is needed for child processes, and `encoding="locale"` for a single legacy file. Risk: medium — this is the section operators will follow during an incident.
5. **Add one short advanced subsection or sidebar** on default text encoding, linking [`examples/01_utf8_default.py`](examples/01_utf8_default.py) and [`examples/03_audit_implicit_io.py`](examples/03_audit_implicit_io.py). Risk: medium — new prose must not imply that `str` semantics changed.
6. **Re-run the suite on both runtimes** after the documentation patch; no code change is currently required. Risk: low.

## Not applied

The pack was **not modified**. This comparison and its patch plan are read-only; applying any step is a separate request.
