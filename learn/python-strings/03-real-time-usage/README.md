# Level 3 — real-time and production usage

**Goal:** handle text at a service boundary: decode untrusted bytes, tolerate malformed lines, build stable search keys, and process a stream without unbounded memory.

**Prerequisites:** levels 1 and 2.

The examples simulate a log-ingest and search-indexing path with the standard library. Run from this folder:

```bash
python examples/01_log_ingest.py
```

## What production adds

| Concern | Pattern used here | Why it matters |
|---|---|---|
| Unknown byte encoding | Decode at the boundary with an explicit codec and `errors` policy | One bad byte must not kill the pipeline |
| Terminal control codes | Strip ANSI escapes before parsing | Log parsers otherwise fail on colored output |
| Malformed records | Skip and count, never crash the stream | Partial data is normal; visibility is not optional |
| Unicode equivalence | NFC + `casefold` + whitespace collapse for keys | `Straße` and `STRASSE` must match |
| Display limits | Count grapheme clusters for the UI, bytes for storage | `len()` and naive slicing split emoji |
| Memory | Iterate line by line; no `read()` of the whole source | Throughput must not scale with file size |
| Performance | Measure lines/second; precompile patterns | Text work is CPU work; numbers beat intuition |
| Observability | Counts for parsed, skipped, matched | A silent parser failure looks like zero traffic |

## 1. Streaming log ingestion

[`examples/01_log_ingest.py`](examples/01_log_ingest.py)

Bytes are wrapped with `encoding="utf-8", errors="replace"`, then each line is cleaned of ANSI codes and matched against a strict `level message` pattern. It produces:

- counts per level,
- the parsed messages,
- a skipped-line count for malformed records.

The example ends with `INFO`, `WARNING`, `ERROR` counts and one skipped line. Note that `replace` is appropriate for diagnostics: a corrupted message becomes visible as U+FFFD, but it is not suitable for data you must round-trip.

## 2. Stable search keys

[`examples/02_search_keys.py`](examples/02_search_keys.py)

`search_key` applies NFC, `casefold()`, and whitespace collapse. It makes `Straße` match `STRASSE` and composed `Café` match decomposed `Cafe\u0301`. Store the key next to the original record; never overwrite the display text with the key.

What this key deliberately does **not** do:

- strip accents (`café` ≠ `cafe`) — that changes meaning; add it only if your product wants accent-insensitive search;
- apply NFKC compatibility folding — `①` and `1` stay distinct unless you choose otherwise;
- handle locale-specific casing — Python uses Unicode-default rules, not Turkish or Azeri rules.

## 3. Measured throughput

[`examples/03_throughput.py`](examples/03_throughput.py)

A generator produces 100,000 log lines; the processor matches `user=<digits>` line by line. It prints elapsed time, lines per second, and asserts every line matched. Memory is bounded by one line because the source is a generator, not a materialized list.

Do not copy the printed rate into a capacity plan. Measure on your hardware, with realistic line lengths and a realistic source. Use the example as a harness, not a benchmark result.

## 4. Emoji-safe truncation

[`examples/04_emoji_truncation.py`](examples/04_emoji_truncation.py)

A preview or title field needs a limit in **user-perceived characters**, while the database needs a limit in **UTF-8 bytes**. Both fail if you slice at an arbitrary index.

- `truncate_display(text, limit)` splits into grapheme clusters, keeps the first `limit`, drops trailing whitespace, and appends `…`. At `limit=1` the whole family emoji survives; `text[:1]` keeps only the man and drops the rest of the ZWJ sequence.
- `truncate_utf8(text, max_bytes)` reserves the ellipsis bytes, then adds whole clusters while they fit. A cluster that would cross the budget is dropped, never cut.
- Both return a prefix of the source clusters plus one ellipsis, so the result always renders cleanly. `ends_mid_cluster` is a diagnostic for a slice ending on a joiner, variation selector, or skin-tone modifier.

The segmenter is copied from level 2 (same common-case UAX #29 subset). In a real service, share one implementation and use `regex`'s `\X` or ICU if you need full conformance. Count the display limit per grapheme; reserve bytes separately for storage.

## Production checklist

1. Decode **once**, at the boundary, with an explicit encoding.
2. Choose an error policy per use: `strict` for stored data, `replace` or `backslashreplace` for logs.
3. Normalize (NFC) and casefold once, when building keys.
4. Count display length in **grapheme clusters** and storage length in **UTF-8 bytes** before truncating.
5. Bound every input: maximum line length, maximum field length, maximum regex input.
6. Test with non-ASCII names, combining marks, emoji, invalid bytes, and mixed line endings.
7. Log `repr`/`ascii` for diagnostics so terminal encoding cannot hide the bug.

## Exercise

Extend `01_log_ingest.py` to extract `key=value` fields from each message with `partition` or a compiled regex, count messages per `user`, and reject fields whose key is empty. Add one more malformed line and assert the skipped count.

## Runbook

See [`runbook.md`](runbook.md) for mojibake, decode errors, normalization mismatches, grapheme truncation, memory growth, and regex hangs.

## Self-check

- [ ] I can decode a byte stream with a deliberate error policy.
- [ ] I can explain why the search key is stored beside, not instead of, the original.
- [ ] I can process a generator line by line without materializing it.
- [ ] I can name three checks to run before truncating user text.
- [ ] I can truncate a preview without splitting an emoji and still respect a byte budget.
- [ ] I know what U+FFFD means and when it is acceptable.

Return to the [`../README.md`](../README.md) for the full map.
