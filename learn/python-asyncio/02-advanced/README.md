# Level 2 — asyncio in depth

**Goal:** control how much work runs at once, keep failures contained, and stop blocking the loop.

**Prerequisites:** all of level 1.

Run from this folder:

```bash
python examples/01_semaphore_bounded.py
```

## 1. Bounded concurrency with a semaphore

[`examples/01_semaphore_bounded.py`](examples/01_semaphore_bounded.py)

`gather` on 10 coroutines starts all 10. That is fine for simulated sleeps and dangerous for real sockets: file descriptors, connections, and remote rate limits are finite. `asyncio.Semaphore(3)` lets at most three holders through; the rest wait. The example tracks the maximum number of active calls and measures elapsed time: ten 0.2 s calls, three at a time, take about 0.8 s (four waves).

Use a semaphore around the **unit of work that consumes the scarce resource** (one request, one connection), not around retry backoff sleeps, or you will hold a slot while doing nothing.

## 2. Structured concurrency with `TaskGroup`

[`examples/02_taskgroup.py`](examples/02_taskgroup.py)

`asyncio.TaskGroup` (Python 3.11+) makes child lifetimes explicit:

- The `async with` block does not exit until every child finishes or is cancelled.
- If one child raises, the group cancels the remaining children and raises an `ExceptionGroup`.
- You handle it with `except*`. Individual failures are in `group.exceptions`.

This is safer than fire-and-forget `create_task`, which can leak work and swallow errors. In the example, task `c` sleeps for 5 s but the group exits after ~0.2 s because `b` failed; `c` reports that it was cancelled.

## 3. The blocking-call trap

[`examples/03_blocking_trap.py`](examples/03_blocking_trap.py)

A synchronous call such as `time.sleep()`, `requests.get()`, or a heavy JSON parse freezes the entire event loop — every task, including timers and health checks. The example measures loop lag:

- with `time.sleep(0.5)` inside the coroutine, worst lag is roughly 0.45 s;
- with `await asyncio.to_thread(time.sleep, 0.5)`, lag stays near zero.

`asyncio.to_thread` (3.9+) runs the call in the default executor. Use it for unavoidable blocking libraries. For CPU-heavy work, prefer processes; a thread still contends for the GIL.

## 4. Async context managers

[`examples/04_async_context_manager.py`](examples/04_async_context_manager.py)

Resources that need async setup and teardown (connections, sessions, locks) use `async with`. Implement `__aenter__`/`__aexit__` on a class, or wrap an async generator with `@contextlib.asynccontextmanager`. Returning `False` from `__aexit__` lets exceptions propagate; the example shows cleanup still running when the body raises.

## 5. Cancellation and shielding

[`examples/05_cancellation_shield.py`](examples/05_cancellation_shield.py)

Cancellation is cooperative: `task.cancel()` raises `CancelledError` at the next `await`, and `finally` blocks run. Do not swallow `CancelledError`; re-raise it after cleanup.

`asyncio.shield(inner)` protects `inner` from the caller's cancellation. The example times out the caller after 0.1 s while a 0.4 s save continues in the background, then awaits the same task and gets `"saved"`. Shield is for critical sections you must not interrupt (committing a transaction, finishing a write), not for ignoring cancellation generally.

## Version fallbacks (Python 3.10 and older)

- No `TaskGroup`: use `gather(..., return_exceptions=True)` plus explicit cancellation of remaining tasks; you lose automatic sibling cancellation.
- No `asyncio.timeout`: use `wait_for` (available since 3.4).
- No `except*`: inspect `gather` results individually instead of an `ExceptionGroup`.
- Since 3.10, primitives such as `Semaphore` no longer take `loop=` and bind lazily to the running loop.

## Exercises

See [`exercises/README.md`](exercises/README.md), then compare with [`solutions/`](solutions/).

## Self-check

- [ ] I can bound 20 requests to 4 in flight and prove the limit held.
- [ ] I can explain what happens to siblings when one `TaskGroup` child fails.
- [ ] I can detect a blocked event loop and move the blocking call to a thread.
- [ ] I can state when `shield` is appropriate and when it hides bugs.
- [ ] I know what changes on Python 3.10.

Move on to [`../03-real-time-usage/README.md`](../03-real-time-usage/README.md).
