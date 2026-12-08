"""Measure: join is predictable; naive concatenation can be quadratic."""

import time

N = 50_000


class Buffer:
    def __init__(self) -> None:
        self.text = ""

    def add(self, piece: str) -> None:
        self.text = self.text + piece


def concat_local() -> str:
    out = ""
    for i in range(N):
        out += str(i)
    return out


def concat_attribute() -> str:
    buffer = Buffer()
    for i in range(N):
        buffer.add(str(i))
    return buffer.text


def joined() -> str:
    return "".join(str(i) for i in range(N))


expected = joined()
timings: dict[str, float] = {}
for label, build in (
    ("local +=", concat_local),
    ("attribute +", concat_attribute),
    ("join", joined),
):
    start = time.perf_counter()
    value = build()
    timings[label] = time.perf_counter() - start
    assert value == expected

print(f"items: {N:,}")
for label, seconds in timings.items():
    print(f"{label + ':':<14}{seconds:.4f}s")
print(f"attribute/join: {timings['attribute +'] / timings['join']:.1f}x")
