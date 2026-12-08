# Level 2 — descriptors, protocols, inheritance, and cost

**Goal:** know what `self`, `super()`, properties, and data-model methods actually do, and choose between the reusable patterns with evidence rather than habit.

**Prerequisites:** all of level 1 (functions, bound methods, classes, instances, composition).

Run from this folder:

```bash
python examples/01_properties.py
```

## 1. Properties, classmethods, staticmethods

[`examples/01_properties.py`](examples/01_properties.py)

A `property` is a descriptor stored on the class. Attribute access calls its getter; assignment calls its setter, so validation cannot be bypassed once a setter exists. A property with no setter is read-only. `@classmethod` receives the class and is the idiomatic alternative constructor (`from_fahrenheit`); `@staticmethod` receives neither `self` nor `cls` and exists only to namespace a helper.

Beware the infinite recursion of naming the backing field the same as the property; use `self._celsius` for storage.

## 2. Data-model methods

[`examples/02_dunder_protocols.py`](examples/02_dunder_protocols.py)

Special methods are called by syntax and built-ins, not directly:

| Method | Triggered by |
|---|---|
| `__repr__` / `__str__` | `repr()`, debugger, `print()` |
| `__eq__` | `==`, membership tests |
| `__hash__` | `hash()`, `dict` keys, `set` members |
| `__len__` | `len()` |
| `__iter__` | `for`, unpacking, `list()` |
| `__contains__` | `in` |
| `__getitem__` | `obj[index]`, iteration fallback |

Equality and hashing must agree: equal objects need equal hashes. Defining `__eq__` sets `__hash__` to `None` unless you define it. Return `NotImplemented` from comparisons against unrelated types so Python can try the reflected operation.

## 3. Inheritance, `super()`, and the MRO

[`examples/03_inheritance_mro.py`](examples/03_inheritance_mro.py)

`super()` does not mean "the parent"; it means "the next class in this instance's method resolution order". With cooperative initializers — every `__init__` takes `**kwargs`, does its work, then calls `super().__init__(**kwargs)` — a diamond runs each shared initializer exactly once. `D.__mro__` shows the linearization.

- Prefer composition (level 1) unless the relationship is genuinely "is a".
- `isinstance()` accepts subclasses; `type(x) is C` does not. Use the former at boundaries.
- `abc.ABC` plus `@abstractmethod` makes an incomplete class uninstantiable, failing at construction instead of at first use.

## 4. Dataclasses and `__slots__`

[`examples/04_dataclasses.py`](examples/04_dataclasses.py)

`@dataclass` generates `__init__`, `__repr__`, and `__eq__` from annotated fields. Options that matter:

- `field(default_factory=...)` for mutable defaults (`dict`, `list`, `set`).
- `frozen=True` blocks attribute assignment and makes instances hashable (when fields are hashable). It is **shallow**: a `dict` field can still be mutated.
- `slots=True` (3.10+) drops per-instance `__dict__`, saving memory and rejecting undeclared attributes.
- `__post_init__` runs after generated initialization and on `replace()`; it is the validation hook.

## 5. Closures and decorators

[`examples/05_closures_and_decorators.py`](examples/05_closures_and_decorators.py)

A closure captures a variable cell, not a copy; `nonlocal` allows the inner function to rebind it. A decorator is a function that takes a callable and returns a replacement. Put `@functools.wraps(fn)` on the wrapper or you lose `__name__`, `__doc__`, and the signature introspection other tools rely on. Because functions are descriptors, decorating a method still binds `self` correctly.

## 6. Measuring call and memory cost

[`examples/06_call_and_memory_cost.py`](examples/06_call_and_memory_cost.py)

The example uses `timeit.repeat` and `sys.getsizeof`:

- A bound method call is close to a plain function call — the difference is a few nanoseconds, not a reason to avoid methods.
- `__slots__` removes the instance `__dict__`; on CPython the measured per-instance difference is hundreds of bytes for a two-field object.
- `sys.getsizeof` excludes referenced objects (the integer values, nested containers), so treat the byte counts as a lower bound and compare like for like.

Run the numbers on your machine; the printed values are measurements, not constants.

## 7. Context managers

[`examples/07_context_managers.py`](examples/07_context_managers.py)

`with` calls `__enter__` on entry and `__exit__` on exit — including when the block raises:

- `__enter__` may return a value; `with expr as name` binds it.
- `__exit__(self, exc_type, exc, tb)` receives the exception (or three `None`s); returning `False`/`None` propagates it, returning `True` suppresses it.
- A class-based manager (`Timer`, `Transaction`) keeps state on `self`; the rollback example restores a list when the block fails.
- `@contextlib.contextmanager` turns a generator with one `yield` into the same protocol; code after `yield` runs in `finally`-like teardown.
- Use `contextlib.suppress(SpecificError)` instead of writing a suppression manager; never suppress errors you cannot handle.

`with a as x, b as y:` enters left to right and exits right to left, so nesting is explicit in one statement.

## Exercises

See [`exercises/README.md`](exercises/README.md); worked answers are in [`solutions/`](solutions/).

## Self-check

- [ ] I can explain what `super()` resolves to and why the diamond initializer runs once.
- [ ] I can make a validated attribute without breaking `obj.attr` syntax.
- [ ] I can state when `__eq__` requires `__hash__`.
- [ ] I can choose `frozen` vs. `slots` vs. a plain class and defend it.
- [ ] I can write a decorator that preserves metadata and works on methods.
- [ ] I can measure a call-cost claim instead of repeating one.
- [ ] I can write both kinds of context manager and explain when `__exit__` suppresses an error.

Move on to [`../03-real-time-usage/README.md`](../03-real-time-usage/README.md).
