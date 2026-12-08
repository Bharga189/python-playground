"""Context managers guarantee setup and teardown, even when the block fails."""

import time
from contextlib import contextmanager


class Timer:
    def __init__(self, label: str) -> None:
        self.label = label

    def __enter__(self):
        self.started = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        self.elapsed = time.perf_counter() - self.started
        status = "ok" if exc_type is None else exc_type.__name__
        print(f"{self.label}: {self.elapsed * 1000:.2f} ms, status={status}")
        return False  # never suppress the exception


with Timer("sum") as timer:
    total = sum(range(100_000))
print("total:", total, "recorded:", timer.elapsed > 0)


class Transaction:
    def __init__(self, store: list[str]) -> None:
        self.store = store
        self.snapshot: list[str] = []

    def __enter__(self):
        self.snapshot = list(self.store)
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        if exc_type is not None:
            self.store[:] = self.snapshot
            print("rolled back:", self.store)
        else:
            print("committed:", self.store)
        return False


store = ["a"]
try:
    with Transaction(store):
        store.append("b")
        raise RuntimeError("write failed")
except RuntimeError as exc:
    print("error escaped:", exc)
print("store after failure:", store)

with Transaction(store):
    store.append("c")
print("store after success:", store)


# contextlib.contextmanager turns a generator into the same protocol.
@contextmanager
def heading(text: str):
    print(f"<h1>{text}</h1>")
    try:
        yield text.upper()
    finally:
        print("</h1>")


with heading("report") as label:
    print("body label:", label)

# __exit__ can suppress by returning True; contextlib.suppress is the built-in.
from contextlib import suppress

with suppress(ZeroDivisionError):
    print(1 / 0)
print("suppression continued after the block")
