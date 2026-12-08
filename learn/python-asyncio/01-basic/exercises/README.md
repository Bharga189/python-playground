# Basic exercises

Write each answer in a new file and run it. Do not open `../solutions/` until your version runs.

## 1. Concurrent sum

Write `add(a, b, delay)` that sleeps for `delay` and returns `a + b`. Run two calls with `delay=0.2` concurrently and assert that the whole thing takes less than 0.35 s.

**You should learn:** `gather` returns results in input order, and concurrency is bounded by the slowest await.

## 2. Timeout with one retry

Write `fetch()` that sleeps 1 s on its first call and returns `"payload"` on every later call. Wrap it in `fetch_with_retry()` with a 0.1 s timeout per attempt: on `TimeoutError`, print a message and try exactly once more. Print the result and the number of attempts.

**You should learn:** a timed-out coroutine is cancelled, and a retry is just a second call.

## 3. Async square stream

Write an async generator `squares(n)` that yields `1, 4, 9, ...` up to `n`, sleeping 0.05 s between values. Collect all values with `async for`. Then create a second stream and pull the first two values with `anext`.

**You should learn:** async generators are lazy; nothing runs until you iterate.

## 4. Backpressure with a queue of size 1

Write a producer that puts five items into `asyncio.Queue(maxsize=1)` and a consumer that sleeps 0.1 s per item. Print a timestamp (seconds since start) on every `put` and every `get`; end the consumer with a `None` sentinel. Observe that `put` calls are spaced roughly 0.1 s apart.

**You should learn:** `await queue.put()` is where backpressure appears.

## Check yourself

- [ ] Exercise 1 prints `[3, 7]` (or equivalent) and an elapsed time under 0.35 s.
- [ ] Exercise 2 prints `attempts: 2`.
- [ ] Exercise 3 prints `[1, 4, 9, 16, 25]`.
- [ ] Exercise 4 shows `put` timestamps increasing by about 0.1 s.
