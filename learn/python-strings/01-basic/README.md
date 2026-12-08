# Level 1 — Python string basics

**Goal:** manipulate text confidently with indexing, slicing, search, transforms, split/join, and formatting.

**Prerequisites:** Python 3.11+, functions, loops, exceptions.

Run from this folder:

```bash
python examples/01_literals_and_indexing.py
```

## The mental model

A Python `str` is an **immutable sequence of Unicode code points**. There is no separate character type: `text[0]` is a one-code-point string. `len(text)` counts code points, which is not always the number of glyphs a user sees and is almost never the number of bytes (level 2 covers that).

Immutability makes strings safe to share and hash. Every "modifying" method returns a **new** string; `text.upper()` does not change `text`.

## 1. Literals, indexing, slicing

[`examples/01_literals_and_indexing.py`](examples/01_literals_and_indexing.py)

- Single, double, triple, and raw literals; `r"\n"` keeps the backslash.
- Positive and negative indexes; `text[-1]` is the last code point.
- Slicing: `text[:6]`, `text[7:]`, and `text[::-1]`; a slice is a new string.
- Assignment (`text[0] = "J"`) raises `TypeError`.

## 2. Search and test

[`examples/02_search_and_test.py`](examples/02_search_and_test.py)

`in`, `startswith`, `endswith`, `count`, `find`, and `index`. Key differences:

- `find()` returns `-1` when absent; `index()` raises `ValueError`.
- `startswith`/`endswith` accept tuples of prefixes/suffixes.
- `removeprefix`/`removesuffix` (3.9+) remove **one** exact prefix/suffix, unlike `strip`, which removes a set of characters from both ends.

## 3. Transforms

[`examples/03_transform.py`](examples/03_transform.py)

`strip`, `lower`, `upper`, `title`, and `replace`. `strip("x")` removes every `x` at both ends, not the substring `"xx"`. `replace(old, new, count)` limits replacements. These are cleanup tools, not Unicode-aware case rules — level 2 explains `casefold`.

## 4. Split and join

[`examples/04_split_and_join.py`](examples/04_split_and_join.py)

- `split(",")` splits on a delimiter; `split()` with no argument splits on runs of whitespace and drops empty fields.
- `maxsplit=1` limits the number of splits.
- `partition("=")` always returns `(before, separator, after)`, which is convenient for `key=value` lines.
- `splitlines()` handles `\n`, `\r\n`, and other line boundaries.
- `" ".join(parts)` is the efficient way to build a string from pieces.

## 5. Formatting

[`examples/05_formatting.py`](examples/05_formatting.py)

f-strings are the default. Format specs cover alignment (`>8`, `<8`, `^8`), precision (`.3f`), percentages (`.1%`), and thousands separators (`,`). `{name=}` prints the expression and its value. `str.format` and `%` still appear in older code; read them, prefer f-strings for new code.

## 6. Iteration and building

[`examples/06_iterate_and_build.py`](examples/06_iterate_and_build.py)

Iterating yields one-code-point strings. `ord`/`chr` convert between a code point and its integer value. Build output with `join`, not repeated `+=`; level 2 measures the difference. `ascii(text)` shows non-ASCII characters as escapes and keeps output portable.

## Exercises

See [`exercises/README.md`](exercises/README.md); solutions are in [`solutions/`](solutions/).

## Self-check

- [ ] I can slice a string without off-by-one errors.
- [ ] I can explain why `strip("x")` and `removeprefix("xx")` differ.
- [ ] I can parse `key=value` with `partition`.
- [ ] I can format money, percentages, and aligned columns with f-strings.
- [ ] I can explain why `text[0] = "J"` fails.

Move on to [`../02-advanced/README.md`](../02-advanced/README.md).
