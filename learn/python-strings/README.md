# Learn Python strings

A runnable, three-level learning pack for Python's `str` type and text handling. Standard library only.

Tested on **Python 3.14.3** (Windows). The pack targets **Python 3.11+**; it also uses `removeprefix`/`removesuffix` (3.9+) and the f-string `=` debug form (3.8+).

The examples print **ASCII-safe output** (`ascii()`, hex code points, UTF-8 hex) so they work in Windows terminals with a legacy code page. The Markdown uses the real characters.

## How to use this pack

Read the level README, run each numbered example, then solve the exercises before opening the solutions.

| Level | Folder | What it teaches | Time |
|---|---|---|---|
| 1 | [`01-basic/`](01-basic/README.md) | Literals, indexing, slicing, search, transforms, split/join, formatting, iteration, immutability | 2–3 h |
| 2 | [`02-advanced/`](02-advanced/README.md) | Unicode code points vs. grapheme clusters, encode/decode, normalization, casefold, performance, regex | 3–4 h |
| 3 | [`03-real-time-usage/`](03-real-time-usage/README.md) | Streaming log ingestion, stable search keys, measured throughput, emoji-safe truncation | 2–3 h |

## Prerequisites

- Python 3.11 or newer (`python --version`).
- Basic functions, loops, and exceptions. No prior Unicode theory needed.

## Run anything

From the repository root:

```bash
python learn/python-strings/01-basic/examples/01_literals_and_indexing.py
```

or from inside this folder:

```bash
cd learn/python-strings
python 01-basic/examples/01_literals_and_indexing.py
```

Examples use no relative paths and no third-party packages.

## Map of the pack

```
python-strings/
├── README.md                     ← you are here
├── PROS_CONS.md                  ← strengths, costs, alternatives
├── 01-basic/
│   ├── README.md
│   ├── examples/                 ← 6 numbered runnable scripts
│   ├── exercises/README.md
│   └── solutions/                ← 4 worked solutions
├── 02-advanced/
│   ├── README.md
│   ├── examples/                 ← 6 numbered runnable scripts
│   ├── exercises/README.md
│   └── solutions/                ← 3 worked solutions
├── 03-real-time-usage/
│   ├── README.md
│   ├── examples/                 ← 4 production-style scripts
│   └── runbook.md                ← symptoms → checks → fixes
└── diagrams/
    ├── encode-decode.mmd         ← Mermaid source
    └── encode-decode.html        ← self-contained animated flow
```

## Diagram

[`diagrams/encode-decode.html`](diagrams/encode-decode.html) animates the one true connection flow in this topic: `str` → `encode` → `bytes` → `decode` → `str`. [`encode-decode.mmd`](diagrams/encode-decode.mmd) is the Mermaid source. The rest of string handling is transformation of values, not a component flow, so no other diagrams are included.

## What this pack does not cover

- Full UAX #29 grapheme segmentation. The advanced level includes a standard-library subset covering combining marks, emoji modifiers, ZWJ sequences, keycaps, flags, and CRLF; Hangul jamo sequences and prepend characters are not merged. Use `regex`'s `\X` or an ICU binding for full conformance.
- Exhaustive regex syntax. The pack covers the parts you need for text cleanup and validation and warns about catastrophic backtracking.
- Third-party text libraries (PyICU, `regex`, `grapheme`).
- Binary protocols. `bytes` and `bytearray` appear only at the encode/decode boundary.

## Self-check before moving on

- [ ] I can explain why `len("é")` can be 1 or 2 depending on normalization.
- [ ] I can convert between `str` and UTF-8 `bytes` and handle a decode error.
- [ ] I can build a large string without quadratic concatenation.
- [ ] I can state why `casefold()` is not the same as `lower()`.
- [ ] I can explain why `len()` is not a grapheme count and truncate text without splitting an emoji.
