# Runbook — generators in production

Each entry is **symptom → check → fix**. Commands assume you are in `03-real-time-usage/`.

## Generator returns nothing the second time

**Symptom:** the first pass processes data, the second sees `[]` with no error.

**Check:** generators are one-shot. `list(gen)` exhausts it; reusing the same object yields nothing. `iter(gen) is gen`.

**Fix:** call the generator function again for a fresh stream, or materialize deliberately (`list`) when the data must be replayed. If two consumers need the same stream, use `itertools.tee` and understand that it buffers the lagging side.

## `TypeError: can't send non-None value to a just-started generator`

**Check:** `send(value)` was called before the first `next()`.

**Fix:** prime with `next(gen)` (or `gen.send(None)`) before sending real values. Wrap the generator in a small class or helper that primes on construction, and close it in `finally`.

## `AttributeError: 'str' object has no attribute 'decode'`

**Check:** the stage that decodes bytes runs twice, or a text source is passed to a byte-decoding stage.

**Fix:** decode exactly once at the boundary. Keep byte sources (`BytesIO`, sockets, binary files) separate from text sources, or normalize at the start of the pipeline and document the contract.

## Memory grows even though the pipeline uses generators

**Check:** somewhere a stage calls `list(...)` or `sorted(...)` on the whole stream, `tee` buffers, `groupby` is being accumulated, or a batch size is unbounded.

**Fix:** an individual `list()` is fine for one batch; it is a leak for the whole input. Set a batch size, avoid `sorted` unless the input is bounded, and measure peak with `tracemalloc` before and after the change.

## The process never finishes and RAM climbs

**Check:** `list()`/`sum()`/`for` over an infinite generator, or a `while True` producer with no consumer-side bound.

**Fix:** bound at the consumer with `islice(gen, n)`, a counter plus `break`, or `zip` with a finite source. Never collect an unbounded generator.

## `finally` cleanup did not run

**Check:** the generator was abandoned without being closed, or the process exited abruptly. CPython closes unreferenced generators promptly, but other implementations and reference cycles can delay it.

**Fix:** use `contextlib.closing(gen)` or an explicit `try/finally: gen.close()`. For resources inside the generator, put acquisition and release in the generator's own `try/finally`. Note that `break` only closes the generator when the iterator object is released.

## `RuntimeError: generator ignored GeneratorExit`

**Check:** a `finally` block yields after `close()`.

**Fix:** do not yield during cleanup. Perform only cleanup in `finally`; if you need to signal completion, return or mutate external state.

## `ValueError: I/O operation on closed file` while streaming

**Check:** the generator was created in a `with open(...)` block that exited before consumption, or `close()` was called and the consumer continued.

**Fix:** keep the file open for the lifetime of the generator: open and consume inside the same `with`, or let the generator own the file and close it in `finally`.

## `groupby` totals are wrong or duplicated

**Check:** input is not sorted by the group key. `groupby` groups only adjacent equal keys.

**Fix:** `sorted(rows, key=...)` before `groupby`, or use a dict accumulator when sorting is too expensive. Consume each group before advancing the outer iterator.

## Async generator: `TypeError: 'async_generator' object is not iterable` / not awaitable

**Check:** `for`/`next()`/`await gen` was used instead of `async for`/`anext()`.

**Fix:** use `async for`, `await anext(gen)`, `await gen.asend(value)`, and `await gen.aclose()`. Do not await the generator object itself; only async functions and awaitables can be awaited.

## Backpressure disappeared after adding threads

**Check:** a producer thread feeds an unbounded `queue.Queue()`, or a batch is collected before validation.

**Fix:** use `Queue(maxsize=...)` and block the producer when full; treat queue size as a memory budget. Alternatively keep the pull pipeline and parallelize only the sink with a bounded executor.

## Generator exception surfaces far from its source

**Check:** the error is raised on `next()`, not at generator creation, so the consumer's stack trace shows the pull site.

**Fix:** catch exceptions where the stream is consumed and attach the current record or batch id. Use `gen.throw()` only when you intend to inject an error at the suspension point.

## Recursive flatten hits `RecursionError`

**Check:** `yield from flatten(child)` for extremely deep nesting exceeds Python's recursion limit.

**Fix:** use an explicit stack (see basic exercise 4) or process incrementally. Generators remove the need to materialize, not the call-stack depth of recursion.
