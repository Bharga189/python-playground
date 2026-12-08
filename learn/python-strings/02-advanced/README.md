# Level 2 — Unicode, encoding, and performance

**Goal:** understand what `len()` really counts, move text across byte boundaries safely, compare text correctly, and avoid the common performance traps.

**Prerequisites:** all of level 1.

Run from this folder:

```bash
python examples/01_unicode_model.py
```

## 1. Code points, normalization, grapheme clusters

[`examples/01_unicode_model.py`](examples/01_unicode_model.py)

A `str` stores Unicode **code points**. The same visible character can have more than one representation:

- `"\u00e9"` — `é` as one code point (NFC);
- `"e\u0301"` — `e` plus a combining acute accent (NFD), two code points.

They compare unequal until you normalize: `unicodedata.normalize("NFC", decomposed)`. `len()` returns code points, not bytes and not user-perceived glyphs. The example's family emoji is 7 code points and 25 UTF-8 bytes but renders as one glyph. `len()` and slicing count code points, so they can split a cluster. Section 6 builds a small segmenter; production UI code should use a grapheme-aware library.

## 2. Encoding and decoding

[`examples/02_encode_decode.py`](examples/02_encode_decode.py)

`str` is text; `bytes` is encoded data. UTF-8 is variable width:

| Character | Code points | UTF-8 bytes |
|---|---|---|
| `a` | 1 | 1 |
| `é` | 1 | 2 |
| `€` | 1 | 3 |
| `😀` | 1 | 4 |

`text.encode("utf-8")` and `data.decode("utf-8")` are explicit at I/O boundaries. Strict decoding raises `UnicodeDecodeError`; `errors="replace"` produces U+FFFD for bad input (fine for logs, not for data you must preserve); `errors="backslashreplace"` keeps a readable escape. The same bytes decoded as Latin-1 may look plausible and be wrong — codec choice is not a guess.

See [`../diagrams/encode-decode.html`](../diagrams/encode-decode.html) for the round-trip flow.

## 3. Casefolding and compatibility normalization

[`examples/03_case_and_normalization.py`](examples/03_case_and_normalization.py)

- `lower()` is for display; `casefold()` is for caseless comparison. `"Straße".casefold() == "strasse"`.
- Python's casing is Unicode-default, not locale-sensitive. Turkish `İ` lowercases to `i` plus a combining dot (two code points).
- `NFKC` folds compatibility characters: `"①"` → `"1"`, `"ﬁ"` → `"fi"`. Use it for identifiers or search keys when that equivalence is intended; never use it to store the original text.
- Normalize **before** comparing. Pick one form (usually NFC) at your boundaries.

A sound search key is often: `NFC` → `casefold` → collapse whitespace. Level 3 builds one.

## 4. Performance

[`examples/04_performance.py`](examples/04_performance.py)

The example measures three builders for 50,000 pieces: a simple local `+=` loop, concatenation through an object attribute, and `"".join(...)`. On CPython the local `+=` loop is optimized and lands close to `join`; the attribute form keeps an extra reference to the string, defeats that optimization, and runs tens of times slower. The optimization is implementation- and context-dependent, so do not rely on it: build with a list/generator and `join` when the number of pieces is not tiny. Other traps:

- Slicing and `replace()` allocate new strings; a loop of slices can copy repeatedly.
- Precompile regexes used in loops.
- Use `str.translate` for large character maps.
- Measure with `time.perf_counter()`; do not infer speed from method names.

## 5. Regex for text work

[`examples/05_regex.py`](examples/05_regex.py)

`re` is appropriate for validation, extraction, and whitespace normalization:

- `re.fullmatch` for whole-string validation (anchors the pattern for you).
- `re.compile` for patterns used repeatedly.
- `re.escape` when interpolating literal user text.
- Named groups make extraction readable.

Avoid nested quantifiers such as `(a+)+` on untrusted input; catastrophic backtracking can hang a worker, and `re` has no timeout. Python 3.11+ supports atomic groups `(?>...)` and possessive quantifiers, but bounding input size and simplifying the pattern are better first steps.

## 6. Grapheme clusters and safe truncation

[`examples/06_graphemes.py`](examples/06_graphemes.py)

A **grapheme cluster** is what a reader perceives as one character. Python has no built-in segmenter, so this example implements the common UAX #29 rules with `unicodedata`:

| Input | Code points | Clusters | Rule |
|---|---|---|---|
| `e` + combining acute | 2 | 1 | combining marks attach to the base |
| family emoji | 7 | 1 | ZWJ joins the sequence |
| flag `🇺🇸` | 2 | 1 | regional-indicator pair |
| `👍🏽` | 2 | 1 | skin-tone modifier is an extension |
| `1️⃣` | 3 | 1 | variation selector + enclosing keycap |
| `a\r\nb` | 4 | 3 | CRLF is one cluster |

Slicing uses code-point indexes, so `family[:4]` ends on a zero-width joiner and produces two clusters instead of one. Never truncate display text with `text[:n]`.

The segmenter is deliberately a teaching subset: Hangul jamo sequences and prepend characters are not merged, and it does not pass the full UAX #29 test file. Level 3 turns the idea into a reusable truncation policy for display limits and UTF-8 budgets.

## Exercises

See [`exercises/README.md`](exercises/README.md), then compare with [`solutions/`](solutions/).

## Self-check

- [ ] I can explain why two visually identical strings can compare unequal.
- [ ] I can list the UTF-8 byte length of `a`, `é`, `€`, and `😀`.
- [ ] I can choose `errors="strict"`, `"replace"`, or `"backslashreplace"` for a given boundary.
- [ ] I can state why `lower()` and `casefold()` are different.
- [ ] I can build a large string in linear time.
- [ ] I can explain what makes a regex vulnerable to catastrophic backtracking.
- [ ] I can list the four emoji rules that make a cluster longer than one code point.
- [ ] I can explain why `text[:n]` is unsafe for user-visible text.

Move on to [`../03-real-time-usage/README.md`](../03-real-time-usage/README.md).
