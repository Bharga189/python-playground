# Level 3 — production usage

**Goal:** combine functions and classes the way a small service does: validate at the boundary, keep domain objects consistent, retry transient failures, isolate plugins, and leave a trail for operators.

**Prerequisites:** levels 1 and 2.

The examples use the standard library only and run offline. Run from this folder:

```bash
python examples/01_order_pricing.py
```

## What production adds

| Concern | Pattern used here | Why it matters |
|---|---|---|
| Money | `Decimal` parsed once at the boundary; `ROUND_HALF_UP` | Floats cannot represent cents exactly |
| Input validation | `__post_init__` on value objects | Invalid data cannot become a half-built object |
| Pricing variation | Functions returning discount functions, composed with `stack` | New rules do not require editing `Order` |
| Transient failures | `@retry` decorator with bounded attempts and exponential delay | Recovery stays consistent across every call site |
| Permanent failures | Non-`TransientError` exceptions escape immediately | Retrying a validation error wastes quota and hides the bug |
| Plugin dispatch | Decorator registry + bus with per-handler `try/except` | One broken handler must not drop the event |
| Partial effects | Per-handler results and counters | A failure after a side effect must be visible |
| Observability | Structured log lines and `Counter` metrics | Silent failure looks like zero traffic |
| Metadata | `functools.wraps` on every wrapper | Logs and traces report the real function name |

## 1. Pricing: values, strategies, entity

[`examples/01_order_pricing.py`](examples/01_order_pricing.py)

- `LineItem` is a frozen slots dataclass. `__post_init__` rejects non-positive quantity and negative price, so a line that exists is valid.
- `percentage_discount` and `flat_discount` are **functions that return functions**. `stack` composes them in order. `Order` receives a callable, not a class hierarchy.
- `Decimal` is parsed once in `parse_item`; arithmetic stays decimal and rounds to cents explicitly.
- The receipt prints exact strings; no conversion at print time changes the total.

Try changing the order of `stack(percentage_discount(...), flat_discount(...))` and see the total move: order matters, which is why the composition point is explicit.

## 2. Retry and logging

[`examples/02_retry_and_logging.py`](examples/02_retry_and_logging.py)

The decorator wraps a method without losing `self`:

1. Attempt the call.
2. On `TransientError`, log a warning, sleep `base_delay * 2 ** (attempt - 1)`, and retry.
3. On the last attempt, log an error and re-raise the original exception.
4. Any other exception propagates on the first call.

The example uses 10–20 ms delays so it runs fast. Production delays are typically 100 ms–10 s with jitter; add a cap, and never retry non-idempotent writes without an idempotency key.

## 3. Plugin registry and event bus

[`examples/03_plugin_registry.py`](examples/03_plugin_registry.py)

- `@handles("order.created")` appends the function to a list; multiple handlers can subscribe to the same event.
- `EventBus.dispatch` runs every handler, catches per handler, and records `processed`/`failed` counts plus readable errors.
- A bound method (`inventory.reserve`) can be registered because handlers are plain callables.
- Partial effects are real: in the example, stock is reserved before the failing receipt handler rejects the event. The metrics show one failure while the inventory changed — correct visibility, not a rollback.

Production additions this example deliberately leaves out: persistence, async dispatch, ordering guarantees, dead-letter queues, and schema validation. Those belong in the event infrastructure, not in the dispatch loop.

## Exercises

Extend `03_plugin_registry.py`:

1. Add a `@handles("order.created")` handler that records the order id in a set and raises on a duplicate id.
2. Add a `handlers_for(event_type)` function returning a tuple copy of the list, so callers cannot mutate the registry.
3. Assert that the duplicate-id event increments `failed["order.created"]` but still lets the other handlers run.

## Production checklist

1. Validate at the boundary (`parse_item`) and again in `__init__`/`__post_init__`; never trust a partially built object.
2. Keep money and other exact quantities out of `float`.
3. Put cross-cutting behavior (retry, timing, logging) in decorators, not in every method.
4. Bound every loop: retry attempts, event handlers, batch sizes.
5. Catch only what you can handle; re-raise the rest with the original traceback.
6. Preserve function metadata with `functools.wraps` so logs, metrics, and traces name the real callable.
7. Emit counters for success, failure, and unknown events; log the exception type and message.
8. Document whether an event handler is idempotent and whether partial effects are possible.

## Runbook

See [`runbook.md`](runbook.md) for symptoms and fixes covering missing `self`, init failures, property recursion, descriptor binding, mutable defaults, frozen dataclasses, retry storms, and silent plugin errors.

## Self-check

- [ ] I can defend putting validation in `__post_init__` rather than in every caller.
- [ ] I can explain why retrying a `ValueError` is wrong.
- [ ] I can make a decorator work on both functions and methods.
- [ ] I can explain how a partial effect can survive a failed dispatch.
- [ ] I can name the metrics I would alert on for the event bus.
- [ ] I can describe why money is parsed once and kept as `Decimal`.

Return to the [`../README.md`](../README.md) for the full map.
