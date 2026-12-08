# Runbook — functions, methods, and classes in production

Each entry is **symptom → check → fix**. Commands assume you are in `03-real-time-usage/`.

## `TypeError: forgot_argument() missing 1 required positional argument: 'self'`

**Check:** the method was looked up on the class and called without an instance:

```python
Cart.total()          # missing self
Cart.total(cart)      # correct explicit form
```

**Fix:** call it on an instance (`cart.total()`), or store the bound method (`handler = cart.total`) instead of the function. If the attribute is a callback in a registry, register `instance.method`, not `Class.method`.

## `TypeError: __init__() got an unexpected keyword argument`

**Check:** a subclass initializer does not forward `**kwargs` to `super().__init__`, so a keyword intended for another class in the MRO reaches the wrong one.

**Fix:** in cooperative hierarchies, every initializer accepts `**kwargs`, consumes only its own names, and ends with `super().__init__(**kwargs)`. Print `[c.__name__ for c in type(obj).__mro__]` to confirm the order.

## `RecursionError` in a property setter

**Check:** the setter assigns to the same public name:

```python
@celsius.setter
def celsius(self, value):
    self.celsius = value   # calls the setter again
```

**Fix:** store behind a private name (`self._celsius = value`) and read that in the getter.

## `AttributeError: can't set attribute` on every assignment

**Check:** a `property` has a getter but no setter, or a dataclass is `frozen=True`.

**Fix:** add a setter if mutation is intended; otherwise construct a new value (`dataclasses.replace`) and publish that. Frozen is shallow — nested dicts and lists remain mutable, so freeze those too (`MappingProxyType`, tuples) if callers must not change them.

## One caller's list keeps growing across requests

**Check:** a mutable default (`def f(bucket=[])`) or a class attribute that holds a list/dict shared by all instances.

**Fix:** use `None` plus a fresh object for defaults; assign mutable state in `__init__` (`self.items = []`), never at class level. Reproduce with two calls and compare identity.

## `TypeError: unhashable type` after adding `__eq__`

**Check:** defining `__eq__` without `__hash__` sets `__hash__ = None`.

**Fix:** define `__hash__` from the same immutable fields used by `__eq__`, or keep the object out of sets and dict keys.

## Retry loop hammers a failing service

**Check:** retries include non-transient exceptions, have no attempt cap, or use a fixed delay with no jitter.

**Fix:** retry only explicitly transient errors, cap attempts, add exponential backoff with jitter, and emit a metric per attempt. Never retry a non-idempotent write without an idempotency key.

## Event handler fails silently

**Check:** `dispatch` catches broad `Exception` and does not record the handler name or error; counters show failures but no detail.

**Fix:** log the event type, handler `__name__`, exception type, and message; keep `functools.wraps` on decorated handlers so names are real. Return a per-event result and assert it in tests.

## Handler registered twice, or not at all

**Check:** import order. Decorator registries run at import time; a module that is never imported never registers, and a reloaded module may register twice.

**Fix:** import handler modules explicitly in the application entry point, make registration idempotent (reject duplicates by `(event_type, handler)`), and assert the expected registry size at startup.

## Numeric totals differ by a cent between runs

**Check:** `float` arithmetic, or rounding only at print time.

**Fix:** parse to `Decimal` at the boundary, quantize to the currency's minor unit with an explicit rounding mode, and keep the decimal value in the object. Do not mix `float` and `Decimal`.

## Logs show `wrapper` instead of the real function

**Check:** the decorator does not use `functools.wraps`, or it rebuilds the signature.

**Fix:** apply `@functools.wraps(fn)` and expose `__wrapped__` (automatic). If introspection still looks wrong, verify with `inspect.signature(fn)`.

## Slow endpoints after adding validation

**Check:** validation work per call (parsing, regex, deep copies) and whether it runs inside a loop.

**Fix:** measure with `timeit` before changing design. Parse once at the boundary, validate invariants in `__init__`, and cache config objects rather than rebuilding them per request. Bound input sizes; validation must not become an unbounded parser.
