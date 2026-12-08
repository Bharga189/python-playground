# Python text runbook

Symptom → check → fix, for services that ingest or serve text.

## First response toolkit

```python
print(repr(value))            # quotes and escapes; shows the real content
print(ascii(value))           # escapes all non-ASCII; portable output
print(len(value))             # code points
print(len(value.encode("utf-8")))   # bytes
print([hex(ord(ch)) for ch in value])
```

```python
import unicodedata
unicodedata.name(ch)          # code point name
unicodedata.normalize("NFC", value)
```

On Windows, `sys.stdout.encoding` may be `cp1252` even though source files are UTF-8. Run with `python -X utf8` or set `PYTHONUTF8=1` / `PYTHONIOENCODING=utf-8` when diagnosing. Prefer `ascii()` in logs so terminal encoding cannot cause a second failure.

## Symptoms

### Text looks like `cafÃ©` or `â€™`

**Cause:** UTF-8 bytes were decoded as Latin-1/Windows-1252 (mojibake).

**Check:** reproduce the chain. `"café".encode("utf-8").decode("latin-1")` yields the garbled form. Confirm where the first wrong decode happens: file read, HTTP header, database driver, subprocess.

**Fix:** decode with the codec actually used at that boundary. If content was double-encoded, reverse the chain only when it round-trips: `text.encode("latin-1").decode("utf-8")`. Fix the boundary, not every call site.

### `UnicodeDecodeError: invalid continuation byte`

**Cause:** the bytes are not valid in the chosen codec (wrong codec, truncated stream, or binary data).

**Check:** print `exc.start`, `exc.end`, and the nearby bytes in hex. Confirm the producer's encoding. Do not decode arbitrary binary as UTF-8.

**Fix:** use the correct codec. For diagnostics, `errors="replace"` or `backslashreplace`; for stored data, fail and quarantine the record. Never silently drop bytes you must preserve.

### Two identical-looking strings are not equal

**Cause:** different normalization forms (NFC vs NFD) or invisible characters (zero-width joiners, BOM, non-breaking spaces).

**Check:** compare `repr`, `len`, and `[hex(ord(ch)) for ch in value]`.

**Fix:** normalize both sides to NFC at the boundary before comparing. Strip a BOM with `utf-8-sig` when reading. Treat zero-width characters deliberately.

### Search misses `Straße` when the query is `STRASSE`

**Cause:** `lower()` instead of `casefold()`, or normalization applied after comparison.

**Check:** print the search key for both values.

**Fix:** build keys as `normalize("NFC", text).casefold()`, collapse whitespace, and store the key. If the product wants accent-insensitive search, decompose with NFKD and drop combining marks — as an explicit choice.

### Character limits or cursor positions are wrong for emoji

**Cause:** `len()` counts code points; emoji families and flags are multiple code points (and multiple bytes). Slicing can split a cluster.

**Check:** `len(value)` vs the rendered glyph count; inspect code points.

**Fix:** enforce limits in UTF-8 bytes for storage and count UI length in grapheme clusters. Never slice a user-visible string at an arbitrary index without checking. See [`examples/04_emoji_truncation.py`](examples/04_emoji_truncation.py) for `truncate_display` and `truncate_utf8`; for full UAX #29 conformance use `regex`'s `\X` or an ICU binding.

### Memory grows while processing a large file

**Cause:** `read()` of the whole file, `readlines()`, or accumulating every parsed record.

**Check:** profile peak RSS against file size; look for full-file reads.

**Fix:** iterate the file object or stream line by line; batch writes; keep only aggregates. For giant single lines, cap line length and reject or chunk.

### CPU saturates or a worker hangs on a regex

**Cause:** catastrophic backtracking from nested quantifiers on untrusted input.

**Check:** reproduce with a short adversarial input; inspect the pattern for `(a+)+`, `(.*)*`, or overlapping alternatives.

**Fix:** bound input length, simplify/anchors, use `re.fullmatch`, split the parse into steps, or Python 3.11+ atomic groups/possessive quantifiers. Put a timeout at the worker/task level; `re` itself has none.

### Text is correct in tests but garbled in production logs

**Cause:** the logging/console layer encoded with a legacy code page, or the log shipper assumed ASCII.

**Check:** `sys.stdout.encoding`, container locale, and the shipper's decoder.

**Fix:** emit UTF-8 end to end; use `ascii()` or `backslashreplace` for diagnostic logs; configure the shipper explicitly.

### Line counts or fields are off

**Cause:** `split("\n")` leaves `\r` on Windows input, or `splitlines()` splits on more boundaries than expected (including Unicode separators).

**Check:** inspect the line endings with `repr`.

**Fix:** use `open(..., newline="")` plus `splitlines()` when you control the format, or the `csv` module for delimited data. Do not mix `split("\n")` and universal-newline reads.

### Sorting looks wrong for accented names

**Cause:** Python compares by code point, which is not locale collation.

**Check:** compare the expected locale order with `sorted(values)`.

**Fix:** use `locale.strxfrm` with an explicit locale, or an ICU-backed collation for multilingual data. Store the original; sort on the collation key.

## Production checklist

1. One explicit encoding at every boundary; no platform defaults.
2. One error policy per use case, documented.
3. NFC normalization and `casefold` when building search keys.
4. Length caps in code points and UTF-8 bytes.
5. Tests with accented names, combining marks, emoji, invalid bytes, mixed line endings, and adversarial regex input.
6. Counters for parsed, skipped, and replaced characters; alert on changes.
7. Logs emitted as ASCII-safe representations when the terminal encoding is unknown.
