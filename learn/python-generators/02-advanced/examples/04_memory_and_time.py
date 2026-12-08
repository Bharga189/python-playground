"""Measure the tradeoff instead of assuming generators are always faster."""

import time
import tracemalloc

N = 500_000


def squares_list(n: int) -> list[int]:
    return [value * value for value in range(n)]


def squares_gen(n: int):
    for value in range(n):
        yield value * value


def peak_mb(fn) -> tuple[int, float]:
    tracemalloc.start()
    result = fn()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result, peak / (1024 * 1024)


def time_to_first_list(n: int) -> float:
    started = time.perf_counter()
    values = squares_list(n)
    elapsed = time.perf_counter() - started
    del values
    return elapsed


def time_to_first_gen(n: int) -> float:
    started = time.perf_counter()
    gen = squares_gen(n)
    next(gen)
    elapsed = time.perf_counter() - started
    gen.close()
    return elapsed


total, list_peak = peak_mb(lambda: sum(squares_list(N)))
print(f"list sum: {total:,}")
print(f"list peak while building + summing: {list_peak:.3f} MB")

total, gen_peak = peak_mb(lambda: sum(squares_gen(N)))
print(f"generator sum: {total:,}")
print(f"generator peak while summing: {gen_peak * 1024:.1f} KB")

print(f"first item from list: {time_to_first_list(N) * 1000:.2f} ms")
print(f"first item from generator: {time_to_first_gen(N) * 1000:.3f} ms")

# Total time: the generator is not automatically faster.
started = time.perf_counter()
sum(squares_list(N))
list_time = time.perf_counter() - started

started = time.perf_counter()
sum(squares_gen(N))
gen_time = time.perf_counter() - started

print(f"full sum from list: {list_time * 1000:.1f} ms")
print(f"full sum from generator: {gen_time * 1000:.1f} ms")
print(f"generator/list time ratio: {gen_time / list_time:.2f}x")

# Numbers depend on the machine and interpreter. The reliable difference is
# memory: the list stores every value, the generator stores one frame.
