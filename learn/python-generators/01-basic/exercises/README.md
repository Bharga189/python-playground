# Basic exercises

Write each answer in a new file and run it. Do not open `../solutions/` until your version runs.

## 1. Even numbers generator

Write `evens(limit)` as a generator that yields even numbers from `0` up to but not including `limit`. Assert `list(evens(10)) == [0, 2, 4, 6, 8]`, drive an instance once with `next()`, and prove that calling the function does not run its body before the first `next()`.

**You should learn:** a generator function's body starts on the first `next()`, not at the call.

## 2. Parse records lazily

Write `records(lines)` that turns lines such as `"Ada,36"` into `{"name": "Ada", "age": 36}`. Skip blank lines, comments starting with `#`, and lines without exactly one comma or with a non-integer age. Use a generator so a caller can stop after the first valid record without parsing the rest. Assert the full result for a mixed input.

**You should learn:** filtering and parsing fit naturally in a generator; invalid input is skipped without materializing a list.

## 3. Take without itertools

Implement `take(n, iterable)` using `next()` and a loop (no `itertools.islice`). It must stop at `n` items or when the iterable is exhausted, whichever comes first. Test it with `iter([1, 2])` (`n=5`), an empty iterator, and an infinite generator of naturals. Assert the remaining infinite iterator still yields the next value after a `take(3, ...)`.

**You should learn:** `for`/`next` plus `StopIteration` is the whole iterator protocol; taking a prefix does not consume more than it returns.

## 4. Flatten nested lists

Write `flatten(nested)` using `yield from` for nested lists at any depth. Assert `list(flatten([1, [2, [3, [4]]], 5])) == [1, 2, 3, 4, 5]`. Then write `flatten_iter` using an explicit stack instead of recursion and assert both produce the same list. State which version you would use for very deep input and why.

**You should learn:** delegation with `yield from`; recursion depth is a real limit for deeply nested data.

## Check yourself

- [ ] Exercise 1 yields the right numbers and demonstrates laziness.
- [ ] Exercise 2 skips every malformed line and never builds a full list.
- [ ] Exercise 3 handles short and infinite inputs and stops at `n`.
- [ ] Exercise 4 returns identical results and names the recursion-depth tradeoff.
