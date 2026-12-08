# Python functions, methods, and classes — Pros and Cons

## The toolkit

| Advantage | Why it matters | Cost / caveat |
|---|---|---|
| Functions are the smallest reusable unit | A pure function is easy to test, move, and reason about; no `self`, no hidden state | Passing many related values around invites long parameter lists |
| Methods bind behavior to state | `cart.total()` reads naturally and cannot forget which cart it operates on | Methods encourage larger objects; shared mutable state becomes a concurrency risk |
| Classes express invariants | `__init__`/`__post_init__` reject invalid objects, so downstream code cannot receive a half-valid value | Validation must be repeated on mutation and bypassed by `object.__new__`, `copy`, or deserialization |
| Composition | Assemble small objects; replace dependencies at runtime; test with doubles | Indirection can hide the real call path from newcomers |
| Inheritance and `super()` | Reuses behavior and supports frameworks that call hooks | Diamonds, implicit coupling, and fragile base classes; the MRO surprises people |
| Properties | Attribute syntax with validation or computation; no getter/setter boilerplate at call sites | Hidden work on attribute access; recursion if backing field is misnamed |
| Dataclasses | Generate `__init__`, `__repr__`, `__eq__` from fields; `frozen`/`slots` add safety and memory wins | `frozen` is shallow; generated code hides ordering/default rules that surprise readers |
| Decorators | Cross-cutting behavior (retry, timing, caching) applied without touching each function | Debugging is harder; forget `functools.wraps` and tools report the wrapper |
| Data-model methods | Objects work with `len()`, `for`, `in`, `==`, `hash()`, `with` naturally | Easy to define inconsistent `__eq__`/`__hash__` or surprising truthiness |
| Bound methods are callables | Pass `obj.method` as a callback and `self` arrives automatically | Holding bound methods keeps the instance alive; storing `Class.method` loses `self` |

## Ways to model one thing

| Criterion | Plain functions | Plain class | `@dataclass` | `NamedTuple` | Third-party model (Pydantic/attrs) |
|---|---|---|---|---|---|
| Best for | Stateless transforms, policies | Identity + behavior, lifecycle | Records of fields with light behavior | Small immutable tuples | Parsing/validating external data |
| Boilerplate | None | `__init__`, `__repr__`, `__eq__` hand-written | Generated | Generated (tuple) | Generated + schema |
| Mutable | N/A | Yes | Yes unless `frozen=True` | No | Configurable |
| Validation hook | Caller must validate | `__init__` | `__post_init__` | `__new__` override (awkward) | Declarative validators |
| Equality | N/A | Identity unless implemented | Field-based | Tuple-based | Field-based |
| Hashable | N/A | Only if defined | If frozen and fields hashable | Yes, if fields are | Configurable |
| Memory per instance | None | Object + `__dict__` | Object + `__dict__` | Tuple-sized | Larger (metadata) |
| Learning cost | Low | Medium | Medium | Low | Higher |
| When to avoid | Behavior needs state | One-off data record | Lifecycle/invariants beyond fields | Behavior or defaults needed | Dependency constraints, cold start |

## Inheritance vs. composition vs. functions

| Approach | Use when | Avoid when |
|---|---|---|
| Plain function | The operation depends only on its arguments | You keep passing the same 5 objects through every call |
| Composition | An object **has** collaborators and you want to replace them | The wrapper adds no behavior and only forwards calls |
| Inheritance | The subtype genuinely **is** a specialization, and the base was designed for it | You want code reuse only; the base calls methods you did not intend to override |
| Mixins | Independent, orthogonal behavior with cooperative `super()` | Order matters in a way callers cannot see |
| `Protocol`/duck typing | You depend on behavior, not a class | You need `isinstance` checks or runtime registration |

## When to use classes

- State and behavior change together and must stay consistent (an `Order`, a connection, a cache).
- You need identity, lifecycle, or resources released in `__exit__`.
- Multiple implementations share an interface and are selected at runtime.
- A value object with validation and meaningful equality (`Money`, `Endpoint`, `Job`).

## When not to use classes

- A single stateless transformation: write a function.
- A namespace for constants: use a module.
- A bag of fields with no behavior: a dataclass or `NamedTuple`, not a hand-written class.
- Inheritance purely to reuse helpers: extract functions or compose instead.
- Deep hierarchies that mirror nouns in a spec: they age badly; prefer composition and small protocols.
- Per-request objects built only to call one method: a function with parameters is cheaper and simpler.

## Concrete costs

- **Learning curve:** `self`, binding, MRO, descriptors, and `__eq__`/`__hash__` take time to internalize. Most production bugs in this pack's runbook come from those four areas.
- **Boilerplate:** hand-written `__init__`/`__repr__`/`__eq__` is error-prone; dataclasses help, but generated behavior still needs review.
- **Performance:** a bound method call costs a few extra nanoseconds versus a function call (measured in level 2); instance `__dict__` costs hundreds of bytes per object versus `__slots__`. Neither matters next to I/O, but both matter in tight loops over millions of small objects.
- **Coupling:** mutable objects shared across threads or requests need locking or copies. Classes with many methods and attributes become hard to test; keep them small.
- **Hidden behavior:** properties can run I/O or raise, decorators can retry or cache, `__getattr__` can fabricate attributes. Document them; avoid surprising side effects on attribute access.
- **Serialization:** classes with invariants need explicit deserialization paths that re-validate; `pickle` and `copy` bypass `__init__` in ways that can create invalid objects.
- **Framework dependence:** inheritance-based frameworks require calling `super()` correctly; missing it silently skips initialization (see the runbook).

## Version notes

- Python 3.10 added `dataclass(slots=True)` and the `X | Y` union syntax used in annotations.
- `dataclass(frozen=True, slots=True)` together works from 3.10.
- `functools.cache` (3.9+) and `functools.wraps` are standard-library tools used in level 2.
- Positional-only parameters (`/`) exist from 3.8; keyword-only (`*`) from 3.0.
- `abc.ABC` and `@abstractmethod` enforce completeness at instantiation; they do not check signatures.
