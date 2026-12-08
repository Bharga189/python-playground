# Learn Python asyncio

A runnable, three-level learning pack for Python's built-in `asyncio` library. Every example runs on the standard library alone — no third-party packages.

Tested on **Python 3.14.3** (Windows). The pack uses features available in **Python 3.11+**: `asyncio.TaskGroup`, `asyncio.timeout`, and `except*` for exception groups. If you are on 3.10 or older, see the version notes in `02-advanced/README.md`.

## How to use this pack

Work in order. Each level has a README that explains the concepts, numbered examples you run yourself, and exercises with full solutions. Read the README, run each example, then solve the exercises before opening the solutions.

| Level | Folder | What it teaches | Time |
|---|---|---|---|
| 1 | [`01-basic/`](01-basic/README.md) | Coroutines, `await`, `asyncio.run`, concurrency with `gather`, tasks, timeouts, async iteration, queues | 2–3 h |
| 2 | [`02-advanced/`](02-advanced/README.md) | Bounded concurrency, structured concurrency, blocking-call traps, async context managers, cancellation and shielding | 3–4 h |
| 3 | [`03-real-time-usage/`](03-real-time-usage/README.md) | A resilient client with retries and timeouts, a streaming pipeline with backpressure, graceful worker shutdown | 2–3 h |

## Prerequisites

- Python 3.11 or newer (`python --version`).
- Comfort with functions, exceptions, and `for` loops. No prior concurrency experience needed.

## Run anything

From the repository root:

```bash
python 01-basic/examples/01_hello_coroutine.py
```

or from inside this folder:

```bash
cd python-asyncio
python 01-basic/examples/01_hello_coroutine.py
```

Examples use no relative file paths, so either working directory is fine.

## Map of the pack

```
python-asyncio/
├── README.md                     ← you are here
├── PROS_CONS.md                  ← strengths, costs, alternatives
├── 01-basic/
│   ├── README.md
│   ├── examples/                 ← 6 numbered runnable scripts
│   ├── exercises/README.md
│   └── solutions/                ← 4 worked solutions
├── 02-advanced/
│   ├── README.md
│   ├── examples/                 ← 5 numbered runnable scripts
│   ├── exercises/README.md
│   └── solutions/                ← 3 worked solutions
├── 03-real-time-usage/
│   ├── README.md
│   ├── examples/                 ← 3 production-flavored scripts
│   └── runbook.md                ← symptoms → checks → fixes
└── diagrams/
    ├── await-flow.mmd            ← Mermaid source
    └── await-flow.html           ← self-contained animated flow
```

## Diagrams

- [`diagrams/await-flow.html`](diagrams/await-flow.html) — open in a browser: an animated view of a coroutine suspending on I/O and being resumed by the event loop. Has a pause button and honors reduced-motion settings.
- [`diagrams/await-flow.mmd`](diagrams/await-flow.mmd) — the same flow as Mermaid source for READMEs and slides.

## What this pack does not cover

- `asyncio` internals as a contributor (custom event loop implementations).
- Third-party frameworks (aiohttp, FastAPI, uvloop, AnyIO). The concepts transfer, but their APIs do not.
- CPU-bound parallelism. `asyncio` is the wrong tool; the pack explains why and points to alternatives.

## Self-check before moving on

- [ ] I can explain why `asyncio.gather` finishes three 0.4 s sleeps in about 0.4 s, not 1.2 s.
- [ ] I can explain why `time.sleep()` inside a coroutine is a bug.
- [ ] I can cancel a task and say what happens to its `finally` block.
- [ ] I can name when *not* to use `asyncio`.
