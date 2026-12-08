# asyncio runbook

Symptom → check → fix, for a service running on asyncio.

## First response toolkit

```bash
# Development: enables asyncio debug mode and warnings
PYTHONASYNCIODEBUG=1 python -X dev app.py
```

```python
import asyncio

loop = asyncio.get_running_loop()
loop.set_debug(True)
loop.slow_callback_duration = 0.05        # log callbacks slower than 50 ms

for task in asyncio.all_tasks():
    print(task.get_name(), task.done())
    task.print_stack()                    # where each task is suspended
```

`py-spy dump --pid <pid>` samples outside the process; if most samples sit in a synchronous library call, the loop is blocked. Keep event-loop lag, active task count, queue depth, timeout rate, and retry rate as metrics.

## Symptoms

### Requests are slow, CPU is low, and unrelated endpoints slow down together

**Cause:** a blocking call on the event loop (`time.sleep`, `requests`, a heavy parse, a blocking DB driver).

**Check:** debug mode logs "Executing <...> took N seconds"; `py-spy` shows a sync stack.

**Fix:** use an async library, or `await asyncio.to_thread(blocking_fn, ...)`; move CPU-heavy work to a process pool. Never leave the blocking call inline.

### Memory grows steadily under load

**Cause:** unbounded `asyncio.Queue`, fire-and-forget tasks, or accumulating results.

**Check:** log `queue.qsize()`, `len(asyncio.all_tasks())`, and retain a weak set of task names. A rising task count with flat throughput is a leak.

**Fix:** set `maxsize` and await `put`; use a semaphore to cap tasks; `await` or explicitly track every `create_task`; bound result lists.

### `Task exception was never retrieved`

**Cause:** a task was created and never awaited, or its result was discarded.

**Check:** search for bare `asyncio.create_task(...)` without a reference.

**Fix:** keep the reference and await it, or attach a done callback that logs `task.exception()`. Prefer `TaskGroup`, which propagates child failures.

### The process will not exit on shutdown

**Cause:** a shielded or orphaned task still running, a non-daemon executor thread, an unclosed async generator, or code that swallows `CancelledError`.

**Check:** on shutdown, print pending tasks and their stacks; grep for `except CancelledError` without a re-raise.

**Fix:** cancel workers, `await asyncio.gather(*tasks, return_exceptions=True)` with a deadline, and re-raise `CancelledError` after cleanup. `asyncio.run` closes async generators at loop shutdown; do not capture the loop and reuse it.

### Timeouts fire in bursts / retries amplify an outage

**Cause:** synchronized retries without jitter, retrying non-idempotent writes, or no circuit breaker.

**Check:** retry and timeout counters by key; look for correlated spikes.

**Fix:** exponential backoff **plus jitter**, a total deadline per request, idempotency keys, and a circuit breaker after consecutive failures.

### CPU pegged at 100% with no throughput

**Cause:** a busy loop without `await` (`while True:` polling a flag) or a retry loop with no sleep.

**Check:** stack samples in the same tight loop; loop lag rises while throughput falls.

**Fix:** use an `asyncio.Event` instead of polling, add `await asyncio.sleep()`/backoff, and move CPU work off the loop.

### Connections hang only on name resolution

**Cause:** `socket.getaddrinfo` / blocking DNS on the loop.

**Check:** thread stacks show the resolver; async debug logs a slow callback around `getaddrinfo`.

**Fix:** use an async resolver or `await asyncio.to_thread(socket.getaddrinfo, host, port)`; cache results with a TTL.

### Shutdown is instant but work is lost

**Cause:** cancel-on-signal without draining.

**Check:** compare processed counts before and after deploy; inspect abandoned-job logs.

**Fix:** stop accepting new work, signal workers, wait for the current job (bounded by a deadline), then cancel. Persist queued work durably.

### SIGTERM does nothing on Windows

**Cause:** `loop.add_signal_handler` is unsupported on the Proactor event loop (the Windows default).

**Check:** confirm the platform and loop implementation (`type(loop).__name__`).

**Fix:** handle `KeyboardInterrupt` around `asyncio.run`, or run under WSL/Linux for production. On Windows, use `signal.signal` with a thread-safe flag only as a fallback.

## Shutdown checklist

1. Stop accepting new work.
2. Signal or cancel workers with a deadline.
3. `await asyncio.gather(*tasks, return_exceptions=True)`.
4. Close pools, flush metrics and logs, release locks.
5. Verify no pending tasks remain; exit non-zero if the deadline was exceeded.
