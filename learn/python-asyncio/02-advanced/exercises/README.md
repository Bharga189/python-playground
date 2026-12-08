# Advanced exercises

## 1. Prove a concurrency limit

Run 20 calls to `work(i)`, which sleeps 0.1 s, with at most 4 in flight. Track the peak number of active calls and assert it equals 4 (not just "at most"). Ten waves of 0.1 s should finish in about 0.5 s; assert under 1 s.

**You should learn:** a semaphore around the work — not around the whole task — is what bounds resource use.

## 2. Contain a failure

Using `asyncio.TaskGroup`, start:

- `a`: succeeds after 0.05 s;
- `b`: raises `ValueError` after 0.1 s;
- `c`: sleeps 3 s and should never finish.

Catch the `ExceptionGroup` with `except*`, print the contained exceptions, and assert the whole block took under 1 s. Explain in a comment why `c` did not run to completion.

**You should learn:** structured concurrency cancels siblings instead of leaving orphan tasks.

## 3. Unblock the loop

Write `parse()` (a normal function) that calls `time.sleep(0.2)` and returns `"parsed"`. Call it from a coroutine once directly and once with `asyncio.to_thread`. For each run, start a ticker that measures event-loop lag in 0.02 s intervals and assert:

- direct call: lag > 0.1 s;
- `to_thread` call: lag < 0.08 s.

**You should learn:** `to_thread` moves the blocking call off the loop; the coroutine still awaits its result.

## Check yourself

- [ ] Exercise 1 prints `peak=4` and finishes under 1 s.
- [ ] Exercise 2 catches exactly one `ValueError` and finishes in about 0.1 s.
- [ ] Exercise 3 shows a large lag for the direct call and a small one for `to_thread`.
