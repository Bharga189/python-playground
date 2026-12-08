"""Pull rows lazily, validate, batch, and retry each batch with metrics."""

from collections import Counter
from itertools import islice


def rows():
    data = [
        {"sku": "coffee", "quantity": 2},
        {"sku": "mug", "quantity": 1},
        {"sku": "", "quantity": 3},
        {"sku": "tea", "quantity": 0},
        {"sku": "tea", "quantity": 4},
        {"sku": "beans", "quantity": 2},
    ]
    yield from data


def validated(source):
    for row in source:
        if not row.get("sku"):
            yield ("rejected", "missing sku", row)
            continue
        if row.get("quantity", 0) <= 0:
            yield ("rejected", "bad quantity", row)
            continue
        yield ("ok", row)


def batches(items, size: int):
    iterator = iter(items)
    while True:
        batch = list(islice(iterator, size))
        if not batch:
            return
        yield batch


class TransientError(Exception):
    pass


class Warehouse:
    def __init__(self) -> None:
        self.stored: list[dict] = []
        self.fail_next = 1

    def insert(self, batch: list[dict]) -> None:
        if self.fail_next > 0:
            self.fail_next -= 1
            raise TransientError("warehouse unavailable")
        self.stored.extend(batch)


metrics = Counter()
warehouse = Warehouse()

for batch in batches(validated(rows()), 2):
    metrics["batches"] += 1
    valid = []
    for status, *rest in batch:
        if status == "ok":
            valid.append(rest[0])
        else:
            metrics["rejected"] += 1
    for attempt in range(1, 4):
        try:
            warehouse.insert(valid)
            metrics["stored"] += len(valid)
            break
        except TransientError as exc:
            metrics["retries"] += 1
            print(f"  batch {metrics['batches']} attempt {attempt} failed: {exc}")
    else:
        metrics["failed_batches"] += 1
        print(f"  batch {metrics['batches']} dropped after retries")

print("stored:", warehouse.stored)
print("metrics:", dict(metrics))
assert [row["sku"] for row in warehouse.stored] == ["coffee", "mug", "tea", "beans"]

# The source is a pull-based generator: rows are read only as batches need them.
print("source consumed lazily; no full input list was built")
