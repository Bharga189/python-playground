# Learn Python functions, methods, and classes

A runnable, three-level learning pack for grouping behavior in Python: `def`, parameters, scope, methods, `self`, classes, properties, inheritance, data models, and the production patterns built from them. Standard library only.

Tested on **Python 3.14.3** (Windows). The pack targets **Python 3.11+**. It uses `|` type unions (3.10+), `dataclass(slots=True)` (3.10+), and `removeprefix`-era syntax only where noted.

The examples print **ASCII-safe output** so they work in Windows terminals with a legacy code page. The Markdown uses real characters.

## How to use this pack

Read the level README, run each numbered example, then solve the exercises before opening the solutions.

| Level | Folder | What it teaches | Time |
|---|---|---|---|
| 1 | [`01-basic/`](01-basic/README.md) | `def`, parameters, scope and mutation, functions vs. methods, classes and instances, composition | 2–3 h |
| 2 | [`02-advanced/`](02-advanced/README.md) | Properties, classmethods, data-model methods, inheritance and the MRO, dataclasses and slots, closures and decorators, context managers, measured cost | 3–4 h |
| 3 | [`03-real-time-usage/`](03-real-time-usage/README.md) | Pricing with value objects, retry decorators on methods, a plugin registry and event bus, runbook | 2–3 h |

## Prerequisites

- Python 3.11 or newer (`python --version`).
- Variables, lists/dicts, `if`/`for`, and exceptions.
- No prior object-oriented programming required; level 1 defines every term it uses.

## Run anything

From the repository root:

```bash
python learn/python-functions-classes/01-basic/examples/01_functions.py
```

or from inside this folder:

```bash
cd learn/python-functions-classes
python 01-basic/examples/01_functions.py
```

Examples use no relative paths and no third-party packages.

## Map of the pack

```
python-functions-classes/
├── README.md                     ← you are here
├── PROS_CONS.md                  ← strengths, costs, alternatives
├── 01-basic/
│   ├── README.md
│   ├── examples/                 ← 6 numbered runnable scripts
│   ├── exercises/README.md
│   └── solutions/                ← 4 worked solutions
├── 02-advanced/
│   ├── README.md
│   ├── examples/                 ← 7 numbered runnable scripts
│   ├── exercises/README.md
│   └── solutions/                ← 4 worked solutions
├── 03-real-time-usage/
│   ├── README.md
│   ├── examples/                 ← 3 production-style scripts
│   └── runbook.md                ← symptoms → checks → fixes
└── diagrams/
    ├── method-call-flow.mmd      ← Mermaid source
    └── method-call-flow.html     ← self-contained animated flow
```

## Diagram

[`diagrams/method-call-flow.html`](diagrams/method-call-flow.html) animates the one connection this topic is built around: `obj.method(arg)` → attribute lookup (instance, class, MRO) → bound method (`function + self`) → frame → return. [`method-call-flow.mmd`](diagrams/method-call-flow.mmd) is the Mermaid source. Instantiation and inheritance reuse the same lookup-and-frame mechanism, so no second diagram is included.

## What this pack does not cover

- Metaclasses, `__getattr__`/`__getattribute__`, and descriptor authoring beyond the `property`/bound-method behavior shown.
- Async methods and async context managers; see [`../python-asyncio/`](../python-asyncio/).
- Third-party modeling libraries (Pydantic, attrs, SQLAlchemy). The pack compares them conceptually in `PROS_CONS.md` but installs nothing.
- Typing generics, `Protocol`, and `TypedDict` beyond simple annotations.
- Concurrency inside classes; level 3 is single-threaded on purpose.

## Self-check before moving on

- [ ] I can explain rebinding vs. mutating a parameter and why default lists leak.
- [ ] I can predict what `obj.method` returns before calling it.
- [ ] I can write a class whose `__init__` prevents invalid state.
- [ ] I can choose composition, inheritance, or a plain function and defend the choice.
- [ ] I can explain what `super()` does in a multiple-inheritance diamond.
- [ ] I can write a decorator that works on a method and preserves its name.
- [ ] I can explain what `with` calls, and when cleanup is guaranteed.
- [ ] I can state why money uses `Decimal` and why retrying `ValueError` is wrong.
