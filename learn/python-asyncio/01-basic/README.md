# Level 1 — asyncio basics

**Goal:** understand what a coroutine is, how `await` suspends it, and how to run several I/O operations at once.

**Prerequisites:** Python 3.11+, functions, exceptions.

Run each example from this folder:

```bash
python examples/01_hello_coroutine.py
```

## The mental model

`asyncio` runs an **event loop** in one thread. An `async def` function is a **coroutine function**; calling it returns a coroutine object that does nothing until it is awaited or scheduled. `await` means "run this until it needs to wait, then give control back to the loop." While one coroutine waits on I/O, the loop runs others.

That is **concurrency**, not parallelism: only one piece of Python code runs at a time, but many operations can be in flight. See [`../diagrams/await-flow.html`](../diagrams/await-flow.html) for an animated view.

## 1. Coroutines and `asyncio.run`

[`examples/01_hello_coroutine.py`](examples/01_hello_coroutine.py)

- `async def` declares a coroutine; `await` is only legal inside one.
- `asyncio.run(main())` creates the loop, runs `main` to completion, and closes the loop. It is the entry point for an application; do not manage loops by hand.
- Calling `fetch_status("db")` without `await` creates a coroutine object and prints a "never awaited" warning when it is garbage collected.

## 2. Sequential vs. concurrent I/O

[`examples/02_concurrent_gather.py`](examples/02_concurrent_gather.py)

Three 0.4 s operations:

- awaited one at a time → ~1.2 s;
- passed to `asyncio.gather` → ~0.4 s.

`gather` schedules all awaitables and returns results **in input order**. This only works because `asyncio.sleep` yields; a blocking `time.sleep` would serialize everything and freeze the loop.

## 3. Tasks

[`examples/03_tasks.py`](examples/03_tasks.py)

`asyncio.create_task(coro)` schedules a coroutine to run soon and returns a `Task`. Key facts:

- Creating a task does **not** run it immediately; it runs when you next await.
- Keep a reference to every task. A task with no references can be garbage collected mid-flight.
- `await task` waits for it and returns its result; `gather` waits for several.
- `task.get_name()` helps in logs and tracebacks.

## 4. Timeouts

[`examples/04_timeout_wait_for.py`](examples/04_timeout_wait_for.py)

`asyncio.wait_for(awaitable, timeout=...)` cancels the awaitable when time runs out and raises `TimeoutError` (the built-in, since 3.11). Cancellation is cooperative: the inner coroutine's `finally` block still runs. The output shows `slow_job: cleanup ran` before the timeout message.

## 5. Async iteration

[`examples/05_async_generator.py`](examples/05_async_generator.py)

An `async def` with `yield` is an **async generator**. Consume it with `async for`, or pull one item with `await anext(stream)`. Async generators are the natural shape for paginated responses and event streams.

## 6. Queues and backpressure

[`examples/06_queue_producer_consumer.py`](examples/06_queue_producer_consumer.py)

`asyncio.Queue` is the async version of `queue.Queue`. With `maxsize=2`, `await queue.put(...)` blocks when the queue is full, slowing the producer to the consumer's pace. This is **backpressure**, and it is the difference between a streaming service that survives load and one that exhausts memory. A `None` sentinel tells the consumer to stop.

## Exercises

Open [`exercises/README.md`](exercises/README.md) and solve all four. Check yourself against [`solutions/`](solutions/) only after trying.

## Self-check

- [ ] I can explain the difference between a coroutine object and a running task.
- [ ] I can make three 0.4 s I/O calls finish in roughly 0.4 s.
- [ ] I can add a timeout and explain where the cleanup code runs.
- [ ] I can explain why `time.sleep()` inside a coroutine is a bug.
- [ ] I can build a producer/consumer pair with a bounded queue.

When all boxes are checked, move to [`../02-advanced/README.md`](../02-advanced/README.md).
