# Basic exercises

Write each answer in a new file and run it. Do not open `../solutions/` until your version runs.

## 1. Clean user input

Write `clean(text)` that strips the ends, collapses every run of whitespace to one space, and lowercases the result. For `"  Mixed   CASE  text "` it must return `"mixed case text"`. Test three inputs, including one with tabs and newlines.

**You should learn:** `split()` without arguments is a whitespace normalizer; `join` rebuilds the string.

## 2. Parse key/value lines

Write `parse_pairs(lines)` that turns lines such as `"name=Ada"` into a dict. Use `partition("=")`; skip lines with no `=`, an empty key, or an empty value. For `["name=Ada", "bad line", "=empty", "lang=Python", "note= hello "]` it must return `{"name": "Ada", "lang": "Python", "note": "hello"}`.

**You should learn:** `partition` always returns three parts, which is safer than indexing a `split`.

## 3. Aligned receipt

Given `items = [("coffee", 3.5), ("sandwich", 7.25), ("tea", 2.0)]`, print an `item`/`price` table with left-aligned names, right-aligned prices to two decimals, and a total row. Assert the total is `12.75`.

**You should learn:** width and precision format specs compose (`<`, `>`, `.2f`).

## 4. Palindrome check

Write `is_palindrome(text)` that ignores case, spaces, and punctuation by keeping only alphanumeric characters and using `casefold()`. It must return `True` for `"A man, a plan, a canal: Panama"` and `"racecar"`, and `False` for `"hello"`.

**You should learn:** normalize first, compare second; `casefold()` is the comparison-friendly lowercase.

## Check yourself

- [ ] Exercise 1 returns `"mixed case text"` for the sample.
- [ ] Exercise 2 skips exactly the malformed and empty pairs.
- [ ] Exercise 3 aligns both columns and totals `12.75`.
- [ ] Exercise 4 returns the expected booleans.
