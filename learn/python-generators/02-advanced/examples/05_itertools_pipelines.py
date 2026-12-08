"""itertools supplies lazy building blocks; generators add domain stages."""

from itertools import chain, groupby, islice, tee

SALES = [
    ("east", "widget", 10),
    ("west", "gadget", 4),
    ("east", "gadget", 7),
    ("west", "widget", 12),
    ("east", "widget", 3),
]


def amounts(rows):
    for region, product, amount in rows:
        if amount <= 0:
            continue
        yield region, product, amount


def totals_by_region(rows):
    # groupby needs the key to be sorted first; it groups adjacent items only.
    for region, group in groupby(sorted(rows, key=lambda row: row[0]), key=lambda row: row[0]):
        yield region, sum(amount for _, _, amount in group)


print("totals:", sorted(totals_by_region(amounts(SALES))))

# chain concatenates sources lazily.
first_half = amounts(SALES[:2])
second_half = amounts(SALES[2:])
print("chain:", list(chain(first_half, second_half)))

# islice takes a prefix without consuming the rest logically.
stream = amounts(SALES)
print("first two:", list(islice(stream, 2)))
print("next:", next(stream))

# tee duplicates one stream but buffers what one side has consumed.
left, right = tee(amounts(SALES))
print("left total:", sum(amount for _, _, amount in left))
print("right first:", next(right))

# Once a group is consumed, it is gone; collect before iterating twice.
grouped = groupby(sorted(SALES, key=lambda row: row[0]), key=lambda row: row[0])
region, group = next(grouped)
print("region:", region)
rows = list(group)
print("group size:", len(rows), "sum:", sum(amount for _, _, amount in rows))

# Early exit closes the source generator; put cleanup in finally.
def guarded(rows):
    try:
        for row in rows:
            yield row
    finally:
        print("source cleaned up")


source = guarded(SALES)
print("peek:", next(source))
source.close()
