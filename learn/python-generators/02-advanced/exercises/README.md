# Advanced exercises

Write each answer in a new file and run it before reading `../solutions/`.

## 1. Running average coroutine

Write `averages()` as a generator that starts with `total = 0`, then repeatedly yields the running mean of values sent to it. Prime it with `next()`, send `2, 4, 6`, and assert the three results are `2.0`, `3.0`, `4.0`. Show that `send()` before priming raises `TypeError`. Close the coroutine and assert a `finally` block runs.

**You should learn:** `send()` makes a yield an expression; priming is the first `next()`; cleanup must be exception-safe.

## 2. Chunked iteration with early cleanup

Write `chunked(iterable, size)` yielding lists of at most `size` items, including a shorter final chunk. Assert `list(chunked(range(5), 2)) == [[0, 1], [2, 3], [4]]`. Then make a version with a `finally` that sets a flag, create it, take one chunk, `close()` it, and assert the flag is set and no further chunks arrive.

**You should learn:** generators are lazy consumers; closing one runs `finally` and is what `break` indirectly triggers via garbage collection.

## 3. Capture a delegated return value

Write `inner()` that yields `1`, `2` and returns `"done"`. Write `outer()` that uses `yield from inner()`, stores the return value, and yields `"after"`. Assert `list(outer()) == [1, 2, "after"]` and that the captured value is `"done"` (record it in a list or attribute). Then add a `proxy()` that catches a `ValueError` thrown into it while delegating and yields `"handled"`.

**You should learn:** `yield from` forwards `send`/`throw`/`close` and evaluates to the sub-generator's return value.

## 4. Group and rank with itertools

Given rows `(region, product, amount)`, write `top_per_region(rows)` that skips non-positive amounts, sorts by region, uses `itertools.groupby`, and yields `(region, best_row)` for each region. Assert results for a mixed dataset, including a region whose only rows are non-positive (it must not appear). Explain in a comment why the input must be sorted before `groupby`.

**You should learn:** `groupby` groups adjacent keys only; sorting is part of using it correctly.

## Check yourself

- [ ] Exercise 1 returns exact means and proves priming and cleanup.
- [ ] Exercise 2 handles the final partial chunk and closes cleanly.
- [ ] Exercise 3 captures `"done"` and handles a thrown exception.
- [ ] Exercise 4 sorts before grouping and skips empty regions.
