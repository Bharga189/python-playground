# Advanced exercises

Write each answer in a new file and run it before reading `../solutions/`.

## 1. Validated property with a factory

Write `Distance` storing meters. A `meters` property rejects negative values. Add a read-only `kilometers` property and a `from_km` classmethod. Assert that `Distance.from_km(1.5).meters` is `1500.0` and that assigning `kilometers` raises `AttributeError`.

**You should learn:** setters centralize validation; classmethods are alternative constructors; properties without setters are read-only.

## 2. Cooperative multiple inheritance

Write `A.__init__(self, **kwargs)` that appends `"A"` to `self.order`, plus `B(A)` and `C(A)` that do the same with their own letters, and `D(B, C)` that calls `super().__init__()`. Each initializer must pass `**kwargs` upward. Assert `D().order == ["B", "C", "A"]`, print `D.__mro__`, and explain why `A` runs once.

**You should learn:** `super()` follows the MRO; cooperative initializers pass leftover keywords along.

## 3. Frozen dataclass value

Write `@dataclass(frozen=True, slots=True) class Job` with `name: str`, `payload: dict = field(default_factory=dict)`, and `attempts: int = 0`. `__post_init__` rejects an empty name. Build one, use `replace` to raise attempts, and assert assignment raises `FrozenInstanceError`. State in a comment which field is still mutable and why.

**You should learn:** generated equality and immutability; `frozen` is shallow.

## 4. Decorator that counts calls

Write `count_calls(fn)` returning a wrapper with a `calls` attribute, preserving `__name__` and `__doc__` with `functools.wraps`. Decorate a function and a method in a class. Call each twice and assert both counts are `2`, and that the method still receives `self`.

**You should learn:** closures store per-decoration state; `wraps` preserves metadata; descriptors make decorators work on methods.

## Check yourself

- [ ] Exercise 1 validates on construction and assignment.
- [ ] Exercise 2 prints the linearized MRO and the expected order.
- [ ] Exercise 3 raises at construction and on assignment, and names the mutable field.
- [ ] Exercise 4 reports two calls each and preserves the documented names.
