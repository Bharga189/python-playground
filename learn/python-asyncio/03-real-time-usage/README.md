# Level 3 — real-time and production usage

**Goal:** apply asyncio the way a service does: bounded load, timeouts, retries, backpressure, observability, and a shutdown path.

**Prerequisites:** levels 1 and 2.

These examples simulate the network with `asyncio.sleep`, so they run on the standard library only. In a real service you would swap the simulated call for `httpx`, `aiohttp`, a database driver, or a socket — the surrounding control flow stays the same.

Run from this folder:

```bash
python examples/01_resilient_client.py
```

## What production adds

| Concern | Pattern used here | Why it matters |
|---|---|---|
| Slow upstream | `asyncio.timeout` per attempt | A hung call must not pin a worker forever |
| Transient failures | Retry with exponential backoff + jitter | Recovers from blips without synchronizing retries into a thundering herd |
| Too much load | `Semaphore` around each attempt | Caps sockets and remote rate-limit pressure |
| Partial failure | `gather(..., return_exceptions=True)` | One bad key does not discard the other results |
| Slow consumers | Bounded `asyncio.Queue` | Applies backpressure instead of growing memory |
| Shutdown | `task.cancel()` + `finally` cleanup | Releases connections and records state |
| Diagnosis | Structured logs + counters | A blocked loop looks like a hung service; metrics tell them apart |

## 1. Resilient client

[`examples/01_resilient_client.py`](examples/01_resilient_client.py)

Nine keys are fetched through a pool of four slots. Each attempt has a 0.25 s timeout; failures are retried up to three times with exponential backoff plus jitter. The simulated upstream fails the first two attempts for every key, and one key (`slow`) always exceeds the timeout, so the run must end with **8 successes and 1 failure** — verified by an assertion.

Things to notice:

- The semaphore is acquired **inside** the retry loop, so a task does not hold a slot while sleeping between attempts.
- `asyncio.timeout` raises the built-in `TimeoutError`; the retry loop catches it alongside the transient error.
- `return_exceptions=True` turns one exhausted key into a value instead of cancelling the whole batch.
- Logs carry the key, attempt number, and a final summary — the minimum for debugging a retry storm.

In a real client, add connection pooling (the HTTP library's), jittered **total** deadlines, idempotency keys for writes, and a circuit breaker. Retrying non-idempotent requests can duplicate side effects.

## 2. Streaming with backpressure

[`examples/02_streaming_backpressure.py`](examples/02_streaming_backpressure.py)

An async generator produces 12 events; a consumer is deliberately slower (0.12 s) than the producer (0.05 s). With `Queue(maxsize=4)`, the producer blocks on `put` and the queue depth stays bounded. Log lines alternate between produced and consumed, and the final count equals 12.

For live systems, this is the shape of a websocket fan-out, an event ingestion pipeline, or a log shipper. Add a drop policy if dropping is acceptable (`put_nowait` + `QueueFull`) and a dead-letter path if it is not.

## 3. Graceful shutdown

[`examples/03_graceful_shutdown.py`](examples/03_graceful_shutdown.py)

Three workers drain a queue of 12 jobs. After 0.5 s the main coroutine cancels them; each worker logs its cancellation and exits through `finally`. Queued jobs remain for the next process (or a durable queue). This is the minimal correct pattern:

1. stop accepting new work,
2. cancel worker tasks (or signal them and wait for the current job),
3. `await asyncio.gather(*workers, return_exceptions=True)`,
4. close pools and flush metrics.

**Signals:** on Unix, use `loop.add_signal_handler(SIGTERM, ...)` to set an `asyncio.Event`. On Windows' default Proactor loop, `add_signal_handler` is not supported; handle `KeyboardInterrupt` around `asyncio.run()` and cancel explicitly, as in the example. Kubernetes and systemd send SIGTERM, so a Unix deployment needs the signal path, not just Ctrl+C.

**Drain vs. cancel:** cancelling drops in-flight work; graceful drain waits for current jobs. Choose per job: payments and writes should drain (with a deadline), cache warmers can be cancelled.

## 4. Observability and the runbook

See [`runbook.md`](runbook.md) for symptoms, checks, and fixes. Minimum metrics for an asyncio service:

- **event-loop lag** (schedule a 0.1 s ticker and record lateness),
- **active task count** (`len(asyncio.all_tasks())`),
- **queue depth and age** of the oldest item,
- **retry rate, timeout rate, and in-flight requests**,
- **shutdown duration** and jobs abandoned.

## Exercise

Add a circuit breaker to example 1: after 3 consecutive failures for the same key, fail fast for 5 s before retrying. Log the open/half-open/closed transitions. This is deliberately left as an exercise; a correct implementation needs a clock you can fake in tests.

## Self-check

- [ ] I can explain why the semaphore is inside the retry loop.
- [ ] I can explain what `return_exceptions=True` changes about failure handling.
- [ ] I can show where a bounded queue applies backpressure.
- [ ] I can name what gets lost on cancel and what a drain would preserve.
- [ ] I know which three metrics would reveal a blocked loop first.

Return to the [`../README.md`](../README.md) for the full map.
