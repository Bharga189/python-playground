# Advanced exercises

## 1. Decode what you can

Given `raw = b"na\xefve caf\xe9"` (Latin-1 bytes, not valid UTF-8):

- decode as UTF-8 with `errors="replace"` and count U+FFFD replacement characters;
- decode as Latin-1 and show the readable result with `ascii()`.

Assert that the replacement count is 2 and that the Latin-1 result equals `"na\u00efve caf\u00e9"`. In a comment, say which result you would store and which you would only log.

**You should learn:** the same bytes mean different text under different codecs; error policy is a product decision.

## 2. Unicode-aware search key

Write `search_key(text)` that applies NFC and `casefold()`. Assert:

- `search_key("Stra\u00dfe") == search_key("STRASSE") == "strasse"`;
- `search_key("Cafe\u0301") == search_key("CAF\u00c9") == "caf\u00e9"`.

Then print a boolean for each pair. Do not use `lower()`.

**You should learn:** normalize before folding; `casefold` handles `ß` and other expansions.

## 3. Slugify a title

Write `slugify(text)` that:

1. normalizes with `NFKD`,
2. removes combining marks (`unicodedata.combining`),
3. casefolds,
4. replaces non-alphanumeric characters with `-`,
5. collapses repeated hyphens and strips the ends.

Assert the outputs for:

- `"Cr\u00e8me Br\u00fbl\u00e9e \u2014 2026"` → `"creme-brulee-2026"`;
- `"\u00dcber Caf\u00e9"` → `"uber-cafe"`;
- `"  Already--slugged  "` → `"already-slugged"`.

**You should learn:** compatibility decomposition separates letters from accents; the rest is delimiter hygiene.

## Check yourself

- [ ] Exercise 1 reports 2 replacements and a readable Latin-1 value.
- [ ] Exercise 2 returns `True` for both pairs.
- [ ] Exercise 3 produces exactly the three expected slugs.
