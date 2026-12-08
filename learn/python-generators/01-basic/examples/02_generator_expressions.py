"""A generator expression builds an iterator without materializing a list."""

import sys


def noisy_square(value: int) -> int:
    print("  computing", value)
    return value * value


squares_list = [noisy_square(n) for n in range(3)]
print("list:", squares_list)

print("generator expression created; nothing computed yet")
squares_gen = (noisy_square(n) for n in range(3))
print("type:", type(squares_gen).__name__)

print("first item:", next(squares_gen))
print("second item:", next(squares_gen))
print("remaining:", list(squares_gen))

# Generators are one-shot: consuming them twice does not restart them.
print("after exhaustion:", list(squares_gen))

# Types differ; both are iterable, only the list supports len and indexing.
print("list has len:", hasattr(squares_list, "__len__"))
print("generator has len:", hasattr(squares_gen, "__len__"))
print("shallow sizes:", sys.getsizeof(squares_list), sys.getsizeof(squares_gen))

# Built-ins consume generators directly and can stop early.
values = (n for n in range(10) if n % 2 == 0)
print("sum:", sum(values))

pairs = ((n, n * n) for n in range(5))
print("all positive:", all(value > 0 for _, value in pairs))

# any() stops at the first match, so later computations never run.
print("any zero:", any(noisy_square(n) == 0 for n in range(3)))
