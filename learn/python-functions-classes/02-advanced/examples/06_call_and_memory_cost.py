"""Measure call overhead and instance memory instead of guessing."""

import sys
import timeit


def add(a: int, b: int) -> int:
    return a + b


class Calculator:
    def add(self, a: int, b: int) -> int:
        return a + b


calculator = Calculator()


def ns_per_call(stmt, number: int = 200_000) -> float:
    best = min(timeit.repeat(stmt, number=number, repeat=5))
    return best / number * 1_000_000_000


function_ns = ns_per_call(lambda: add(1, 2))
method_ns = ns_per_call(lambda: calculator.add(1, 2))
print(f"function call: {function_ns:.1f} ns")
print(f"bound method call: {method_ns:.1f} ns")
print(f"ratio: {method_ns / function_ns:.2f}x")

# Numbers are machine-specific. The useful conclusion is the order of
# magnitude: both are tens of nanoseconds, far below I/O or database cost.


class WithDict:
    def __init__(self) -> None:
        self.x = 1
        self.y = 2


class WithSlots:
    __slots__ = ("x", "y")

    def __init__(self) -> None:
        self.x = 1
        self.y = 2


plain = WithDict()
slotted = WithSlots()
plain_bytes = sys.getsizeof(plain) + sys.getsizeof(plain.__dict__)
slotted_bytes = sys.getsizeof(slotted)
print("has __dict__:", hasattr(plain, "__dict__"), hasattr(slotted, "__dict__"))
print("instance bytes (dict included):", plain_bytes)
print("instance bytes (slots):", slotted_bytes)
print("saved bytes per instance:", plain_bytes - slotted_bytes)

# __slots__ also rejects new attributes, which turns typos into errors.
try:
    slotted.z = 3
except AttributeError as exc:
    print("slots reject new attribute:", exc)
