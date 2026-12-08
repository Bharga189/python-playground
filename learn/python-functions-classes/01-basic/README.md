# Level 1 — functions, methods, and classes

**Goal:** define reusable behavior, pass data into it correctly, and group state with the methods that operate on it.

**Prerequisites:** Python 3.11+, variables, lists, `if`, `for`, exceptions.

Run from this folder:

```bash
python examples/01_functions.py
```

## The mental model

- A **function** is a named object that runs a block and returns a value. Parameters are names bound to argument objects when the call starts.
- A **method** is a function stored on a class. Access through an instance returns a **bound method**: the function plus the instance, passed as the first argument, `self`.
- A **class** is a template for **instances**. `__init__` initializes one; attributes hold its state; methods are the operations that keep that state consistent.
- Argument passing is **call by object reference**. Rebinding a parameter inside a function is invisible to the caller; mutating the object is visible.

## 1. Defining and calling functions

[`examples/01_functions.py`](examples/01_functions.py)

`def name(parameters) -> return_type:` creates a function object. A docstring documents it, `return` sends a value back, and falling off the end returns `None`. Functions are first-class: store them in dicts, pass them to other functions, and assign them to names. Multiple returns are one tuple.

## 2. Parameters and call shapes

[`examples/02_parameters.py`](examples/02_parameters.py)

| Syntax | Meaning |
|---|---|
| `def f(a, b)` | positional or keyword |
| `def f(a, /, b)` | `a` is positional-only (3.8+) |
| `def f(*, a)` | `a` is keyword-only |
| `def f(*args)` | extra positionals arrive as a tuple |
| `def f(**kwargs)` | extra keywords arrive as a dict |
| `f(*values, **options)` | unpack a sequence and a mapping at the call site |

Defaults must come after non-default parameters. A default expression is evaluated **once**, at definition time — which is why mutable defaults are dangerous.

## 3. Scope, rebinding, and mutation

[`examples/03_scope_and_mutation.py`](examples/03_scope_and_mutation.py)

Names assigned inside a function are local unless declared `global` or `nonlocal`. Rebinding a parameter (`items = items + ["x"]`) leaves the caller's object untouched; mutating it (`items.append("x")`) does not. Use `None` plus a fresh object inside the function instead of `def f(bucket=[])`.

## 4. Functions vs. methods

[`examples/04_methods_vs_functions.py`](examples/04_methods_vs_functions.py)

`Rectangle.area` is a function; `box.area` is a bound method that already knows `box`. Calling `Rectangle.area(box)` is the same operation written out. `self` is not a keyword — it is just the conventional name for that first parameter.

## 5. Classes and instances

[`examples/05_classes_and_instances.py`](examples/05_classes_and_instances.py)

`__init__` runs after the instance exists and sets attributes on `self`. Instance attributes live in each object; class attributes are shared until an instance assigns the same name (which shadows the class attribute for that instance only). `__repr__` should return an unambiguous, developer-facing string. Validate in `__init__` and in every mutating method so an instance cannot reach an invalid state.

## 6. Composition

[`examples/06_composition.py`](examples/06_composition.py)

A `Car` holds an `Engine` and calls `self.engine.start()`. This is **composition**: small objects with narrow interfaces, assembled and replaced at runtime. The car does not care what the engine is, only that it can `start()`. Level 2 covers inheritance, which is the other way to reuse behavior and often the wrong one.

## Exercises

See [`exercises/README.md`](exercises/README.md); worked answers are in [`solutions/`](solutions/).

## Self-check

- [ ] I can explain the difference between rebinding and mutating a parameter.
- [ ] I can explain why `def f(bucket=[])` leaks state, and fix it.
- [ ] I can name the difference between `Rectangle.area` and `box.area`.
- [ ] I can make `__init__` reject invalid state.
- [ ] I can build a class by composing two smaller objects and explain why that beats copying fields.

Move on to [`../02-advanced/README.md`](../02-advanced/README.md).
