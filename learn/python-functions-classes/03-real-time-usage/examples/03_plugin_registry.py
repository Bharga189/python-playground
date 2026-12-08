"""A registry maps event types to handler lists; a bus dispatches with isolation."""

from collections import Counter

HANDLERS: dict[str, list] = {}


def handles(event_type: str):
    """Register the decorated function for event_type; several handlers may run."""
    def register(fn):
        HANDLERS.setdefault(event_type, []).append(fn)
        return fn

    return register


class Inventory:
    def __init__(self) -> None:
        self.reserved = Counter()

    def reserve(self, event: dict) -> None:
        for sku, quantity in event["items"].items():
            self.reserved[sku] += quantity


inventory = Inventory()


@handles("order.created")
def reserve_stock(event: dict) -> None:
    inventory.reserve(event)


@handles("order.created")
def send_receipt(event: dict) -> None:
    if event.get("total", 0) < 0:
        raise ValueError("negative total")
    print(f"  receipt sent for {event['id']}: {event['total']:.2f}")


@handles("user.registered")
def welcome(event: dict) -> None:
    print(f"  welcome email for {event['email']}")


class EventBus:
    def __init__(self) -> None:
        self.processed = Counter()
        self.failed = Counter()
        self.errors: list[str] = []

    def dispatch(self, event: dict) -> bool:
        event_type = event.get("type", "")
        handlers = HANDLERS.get(event_type, [])
        if not handlers:
            self.failed["unknown"] += 1
            self.errors.append(f"no handler for {event_type!r}")
            return False
        failures_before = self.failed[event_type]
        for handler in handlers:
            try:
                handler(event)
            except Exception as exc:  # one bad handler must not stop the event
                self.failed[event_type] += 1
                self.errors.append(
                    f"{event_type}/{getattr(handler, '__name__', type(handler).__name__)}: "
                    f"{type(exc).__name__}: {exc}"
                )
        succeeded = self.failed[event_type] == failures_before
        if succeeded:
            self.processed[event_type] += 1
        return succeeded


bus = EventBus()
events = [
    {"type": "order.created", "id": 1, "items": {"coffee": 2}, "total": 7.0},
    {"type": "user.registered", "email": "ada@example.com"},
    {"type": "order.created", "id": 2, "items": {"mug": 1}, "total": -1.0},
    {"type": "order.created", "id": 3, "items": {"tea": 1}, "total": 2.0},
    {"type": "invoice.void", "id": 4},
]

for event in events:
    ok = bus.dispatch(event)
    print(f"dispatch {event['type']:<16} -> {ok}")

print("processed:", dict(bus.processed))
print("failed:", dict(bus.failed))
print("inventory reserved:", dict(inventory.reserved))
print("errors:")
for error in bus.errors:
    print(" ", error)

# Both order.created handlers ran even when one failed: reserve_stock booked
# the mug before send_receipt rejected the negative total.

# Handlers are plain callables, so a bound method can be registered too.
HANDLERS.setdefault("inventory.audit", []).append(inventory.reserve)
print("bound method dispatch:", bus.dispatch({"type": "inventory.audit", "items": {"tea": 5}}))
print("inventory after audit:", dict(inventory.reserved))

print("registered handlers:", {name: len(fns) for name, fns in HANDLERS.items()})
