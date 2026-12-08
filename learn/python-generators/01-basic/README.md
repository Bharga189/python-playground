# Level 1 — Python generators

**Goal:** write functions that produce values one at a time, compose them, and consume infinite or large sources without building a list.

**Prerequisites:** Python 3.11+, functions, `for` loops, lists, exceptions.

Run from this folder:

```bash
python examples/01_generator_basics.py
```

## The mental model

A **generator function** contains `yield`. Calling it does not run the body; it returns a **generator object** that implements the iterator protocol. Each `next()` resumes the frame at the last `yield` and runs until the next `yield` or `return`.

- Values are produced **lazily**: only as the consumer asks for them.
- The generator is **one-shot**: once exhausted, it stays exhausted.
- Local variables and the instruction pointer are kept in the suspended frame, so state survives between yields without a class.
- A **generator expression** `(expr for x in iterable)` is the compact form.

## 1. Generator basics

[`examples/01_generator_basics.py`](examples/01_generator_basics.py)

`yield` pauses and hands a value to the caller. The body does not start until the first `next()`. After the last value, the next call raises `StopIteration` (its `value` is the function's return value, `None` by default). Compare with a function that builds and returns a list: same values, different timing and memory.

## 2. Generator expressions

[`examples/02_generator_expressions.py`](examples/02_generator_expressions.py)

`(f(x) for x in items)` computes nothing at creation. It has no `len` and no indexing, cannot be iterated twice, and is consumed by `sum`, `all`, `any`, `max`, `list`, and `dict` constructors. `all`/`any` stop early, so an expensive generator can avoid work. A list comprehension is the right choice when you need the values more than once.

## 3. The iteration protocol

[`examples/03_iteration_protocol.py`](examples/03_iteration_protocol.py)

`for` calls `iter(obj)`, then `next()` repeatedly, and stops on `StopIteration`. A custom iterator implements `__iter__` returning `self` and `__next__`. A generator does the same thing with less code. `iter(gen) is gen` is always true. Iterators returned by `zip`, `islice`, and other helpers are consumed; a list can be reused.

## 4. Pipelines

[`examples/04_pipelines.py`](examples/04_pipelines.py)

Stages such as `read → parse → normalize → filter` each yield to the next. Building the pipeline runs nothing; consuming it pulls one item through every stage before the next item starts. This keeps memory proportional to one item (plus stage state), and it lets the consumer stop early. Parsing and validation live in the stage that owns them.

## 5. Infinite generators and bounds

[`examples/05_infinite_and_islice.py`](examples/05_infinite_and_islice.py)

`while True: yield ...` is valid while the consumer bounds it. Use `itertools.islice` to take a prefix, `zip` to stop at the shortest input, and `break`/`return` in a `for` loop. `islice(gen, n)` consumes exactly `n` values, so the following value is still available. Never call `list()` on an unbounded generator.

## 6. `yield from`

[`examples/06_yield_from.py`](examples/06_yield_from.py)

`yield from subgenerator` delegates iteration, including the subgenerator's return value (captured by assignment). It is the clean way to flatten nested structures and to chain multiple sources. Delegation stays lazy: values pass through as they are produced. Level 2 covers the rest of what `yield from` forwards (`send`, `throw`, `close`).

## Exercises

See [`exercises/README.md`](exercises/README.md); worked answers are in [`solutions/`](solutions/).

## Self-check

- [ ] I can explain when a generator's body starts and when `StopIteration` is raised.
- [ ] I can state two things a generator cannot do that a list can.
- [ ] I can build a three-stage lazy pipeline and predict its evaluation order.
- [ ] I can bound an infinite generator without materializing it.
- [ ] I can use `yield from` to flatten nested data.

Move on to [`../02-advanced/README.md`](../02-advanced/README.md).
