"""In a pull pipeline the consumer sets the pace; the producer cannot run ahead."""

import time
import tracemalloc
from itertools import islice

produced = 0


def produce(count: int):
    global produced
    for index in range(count):
        produced += 1
        yield {"id": index, "payload": "x" * 1024}


def batches(rows, size: int):
    iterator = iter(rows)
    while True:
        batch = list(islice(iterator, size))
        if not batch:
            return
        yield batch


def consume(source, size: int):
    for batch in batches(source, size):
        time.sleep(0.001)  # slow downstream sink
        yield len(batch)


N = 20_000
SIZE = 1_000

stream = consume(produce(N), SIZE)
print("produced before the first pull:", produced)
print("first batch size:", next(stream))
print("produced after one batch:", produced)

tracemalloc.start()
remaining = sum(stream)
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print("items in later batches:", remaining)
print(f"pipeline peak memory: {peak / 1024:.1f} KB")

# The materialized alternative holds every payload at once.
tracemalloc.start()
rows = list(produce(N))
_, list_peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"list peak memory: {list_peak / (1024 * 1024):.1f} MB")

# Backpressure means the source advances only when the consumer asks:
# one batch (SIZE items) is in flight, not the whole input.
# Both runs above consumed N items each.
assert produced == 2 * N
print("bounded in-flight work:", SIZE, "items")
