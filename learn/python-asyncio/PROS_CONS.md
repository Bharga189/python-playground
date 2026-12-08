# asyncio — Pros and Cons

## The topic itself

| Advantage | Why it matters | Cost / caveat |
|---|---|---|
| One thread handles thousands of concurrent I/O operations | Memory per task is far lower than per thread; ideal for network servers and clients | One blocking call stalls **every** task on that loop |
| Concurrency is explicit at `await` points | You can read a coroutine and see where it yields | Any synchronous library call is a hidden hazard |
| First-class cancellation and timeouts | `Task.cancel()`, `asyncio.timeout()`, `wait_for()` are built in | Cancellation is cooperative: code must handle `CancelledError` and clean up |
| Structured concurrency with `TaskGroup` (3.11+) | Child failures cancel siblings and surface as an `ExceptionGroup` | Requires 3.11+; older code uses `gather`, which has weaker guarantees |
| Standard library, no runtime dependency | Available everywhere Python runs; no event-loop package to install | Ecosystem is split between sync and async libraries |
| Composes with async iterators and context managers | Natural fit for streaming, pagination, connection pools | You often need async versions of familiar tools (queues, locks, files via threads) |
| Backpressure is easy to add | Bounded `asyncio.Queue` and semaphores naturally slow producers | Unbounded queues or fire-and-forget tasks silently consume memory |

## asyncio vs. the alternatives

| Criterion | `asyncio` | Threads (`ThreadPoolExecutor`) | Multiprocessing | Sync code |
|---|---|---|---|---|
| Best for | High-fanout network I/O | Blocking I/O with sync libraries | CPU-bound work | Simple scripts, small request counts |
| Concurrency model | Cooperative, single thread | Preemptive, OS threads | Separate processes | None |
| Memory per unit | Very low (a task is an object) | ~8 MB stack per thread (varies) | High (separate interpreter) | N/A |
| CPU parallelism | No (GIL + one thread) | No for pure Python | Yes | No |
| Blocking calls | Must be moved off the loop (`to_thread`) | Fine | Fine | Fine |
| Cancellation | Built in, cooperative | Awkward (`Future.cancel` only before start) | Process termination | N/A |
| Debugging | Harder: task leaks, swallowed exceptions, loop lag | Familiar stack traces | Harder: IPC, pickling | Easiest |
| Ecosystem | Async libraries required | Any sync library | Any library | Any library |

## asyncio vs. Trio / AnyIO

`Trio` pioneered structured concurrency and cancellation scopes; `AnyIO` provides a Trio-like API that runs on both Trio and asyncio. Both offer stricter cancellation and task-group semantics than bare `asyncio`, at the cost of an extra dependency and a smaller ecosystem. Choose them when correctness of cancellation and structured lifetimes is a priority; choose stdlib `asyncio` when you want no dependencies and the widest library support.

## When to use asyncio

Use it when **all** of these hold:

- The workload is dominated by waiting on I/O (HTTP, databases, sockets, subprocesses, streaming).
- You need many operations in flight at once (tens to tens of thousands).
- The libraries you depend on are async, or the blocking parts can be isolated with `asyncio.to_thread`.
- You can afford to make the call chain `async` ("async all the way").

## When not to use it

- **CPU-bound work** (parsing, image processing, number crunching): use multiprocessing or native extensions; async adds overhead and no parallelism.
- **A handful of sequential requests** in a script: plain synchronous code is simpler and often faster.
- **A sync-only dependency you cannot isolate**: threads or processes will be less painful.
- **Teams unfamiliar with cancellation semantics** on a latency-critical service: the failure modes (stuck tasks, swallowed errors) are subtle; budget for training and observability.

## Concrete costs

- **Learning curve:** moderate. `await`, task lifetimes, and cancellation take practice; most bugs appear in production, not in examples.
- **Refactoring reach:** making one function `async` usually forces its callers to become `async` too. Estimate the blast radius before starting.
- **Performance:** context switches are cheap but not free; millions of tiny tasks can cost more than a thread pool. Measure.
- **Operations:** you need loop-lag and task-count metrics; a blocked loop looks like a hung service, not a slow one.
- **Lock-in:** stdlib APIs are stable, but framework choices (aiohttp vs httpx, FastAPI vs Flask) decide how much of your code is async.

## Version notes that change the tradeoffs

- Python 3.11 added `TaskGroup`, `asyncio.timeout`, and made `asyncio.TimeoutError` an alias of the built-in `TimeoutError`.
- Python 3.10 removed the `loop=` parameter from synchronization primitives; primitives now bind to the running loop lazily.
- Python 3.9 added `asyncio.to_thread`, which made isolating blocking calls practical.
- Python 3.7 added `asyncio.run`, the correct way to start a program; do not manage loops by hand in application code.
