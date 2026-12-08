# Level 2 — generator protocol, delegation, and cost

**Goal:** drive generators both ways (`send`/`throw`/`close`), delegate with `yield from`, inspect their state, combine them with `itertools`, and measure memory and time honestly.

**Prerequisites:** all of level 1.

Run from this folder:

```bash
python examples/01_send_throw_close.py
```

## 1. `send`, `throw`, `close`

[`examples/01_send_throw_close.py`](examples/01_send_throw_close.py)

A suspended `yield` is an expression. `gen.send(value)` resumes the generator and makes `value` the result of that `yield`. `next(gen)` is `gen.send(None)`.

- A generator must be primed with `next()` before sending a non-`None` value; otherwise `TypeError`.
- `gen.throw(exc)` raises the exception at the suspension point. A matching `except` can recover; otherwise it propagates to the caller.
- `gen.close()` raises `GeneratorExit` inside; `finally` blocks run, and a generator that yields after `GeneratorExit` gets a `RuntimeError`.
- Always clean up in `finally`, not only on the normal path.

## 2. `yield from` as a proxy

[`examples/02_yield_from_delegation.py`](examples/02_yield_from_delegation.py)

`yield from sub` forwards `send`, `throw`, and `close` to the sub-generator, yields everything it yields, and evaluates to its return value. Exceptions thrown into the proxy reach the sub-generator; if the proxy wraps the delegation in `try/except`, it can intercept them. Closing the proxy closes the sub-generator. This is why `yield from` is more than a loop.

## 3. State and frames

[`examples/03_state_and_frames.py`](examples/03_state_and_frames.py)

`inspect.getgeneratorstate()` reports `GEN_CREATED`, `GEN_RUNNING`, `GEN_SUSPENDED`, or `GEN_CLOSED`. While suspended, `gi_frame` exposes `f_locals`; after exhaustion or `close()`, the frame is released (`gi_frame is None`) and the state is `GEN_CLOSED`. Reading locals is useful for debugging; mutating them is unsupported and fragile.

## 4. Memory and time

[`examples/04_memory_and_time.py`](examples/04_memory_and_time.py)

With `tracemalloc`, the example compares building a 500,000-item list with streaming the same values through a generator:

- Peak memory for the list is the size of all items; for the generator it is a frame, so the measured peak is near zero at this resolution.
- Time to first item is nearly instant for the generator and proportional to `N` for the list.
- **Total** time is not automatically better: the printed ratio is a measurement on this machine, and a list can win when values are consumed once by a C-level loop. Generators win on memory and time-to-first, not on raw throughput.

`sys.getsizeof` on a generator does not include the objects it yields; only `tracemalloc` sees the full picture.

## 5. `itertools` building blocks

[`examples/05_itertools_pipelines.py`](examples/05_itertools_pipelines.py)

| Helper | Behavior | Trap |
|---|---|---|
| `islice(iterable, n)` | Lazily take a prefix | Consumes exactly `n`; the rest stays for a later consumer |
| `chain(a, b)` | Concatenate sources lazily | Both sources must remain valid while consumed |
| `groupby(rows, key)` | Group **adjacent** equal keys | Sort by the key first |
| `tee(iterable, n)` | Split one stream | Buffers everything one side consumed ahead of the other |
| `count`/`cycle` | Infinite sources | Always bound with `islice`, `zip`, or `break` |

## 6. Async generators

[`examples/06_async_generators.py`](examples/06_async_generators.py)

`async def` containing `yield` creates an **async generator**, consumed with `async for`, `anext()`, and `asend()`. It is not awaitable and does not implement `__iter__`. `aclose()` runs its `finally`, and async comprehensions (`[x async for x in agen]`) work directly. Sync generators cannot `await`; async generators can, which is why they fit streaming I/O.

## Exercises

See [`exercises/README.md`](exercises/README.md); worked answers are in [`solutions/`](solutions/).

## Self-check

- [ ] I can explain why a generator must be primed before `send()`.
- [ ] I can describe what `close()` raises inside the generator and where cleanup must go.
- [ ] I can state everything `yield from` forwards.
- [ ] I can name the four generator states and when the frame is released.
- [ ] I can explain why generators are not automatically faster.
- [ ] I can use `groupby` correctly and explain its sorting requirement.
- [ ] I can write and close an async generator.

Move on to [`../03-real-time-usage/README.md`](../03-real-time-usage/README.md).
