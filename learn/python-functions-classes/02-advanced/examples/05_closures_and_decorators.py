"""Closures capture names; decorators wrap callables with more behavior."""

import functools
import time


def make_counter(start: int = 0):
    count = start

    def step(amount: int = 1) -> int:
        nonlocal count
        count += amount
        return count

    return step


page_views = make_counter()
errors = make_counter(100)
print("views:", page_views(), page_views(4))
print("errors:", errors())
print("counters are independent:", page_views(), errors())

print("captured cell:", page_views.__closure__[0].cell_contents)


def timed(fn):
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        started = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            elapsed = (time.perf_counter() - started) * 1000
            print(f"  {fn.__name__} took {elapsed:.3f} ms")

    return wrapper


@timed
def parse(lines: list[str]) -> int:
    """Count non-empty lines."""
    return sum(1 for line in lines if line.strip())


print("parsed:", parse(["a", "", "b"]))
print("metadata preserved:", parse.__name__, "|", parse.__doc__)


class Cart:
    def __init__(self, prices: list[float]) -> None:
        self.prices = list(prices)

    @timed
    def total(self) -> float:
        return sum(self.prices)


# The descriptor protocol binds wrapper to the instance, so self still arrives.
print("cart total:", Cart([1.5, 2.5]).total())
print("method metadata:", Cart.total.__name__)

# Wrap by hand to see what the decorator did.
manual = timed(lambda value: value * 2)
print("manual wrapper:", manual(21))
