"""Solution: groupby after filtering and sorting."""

from itertools import groupby

ROWS = [
    ("east", "widget", 10),
    ("west", "gadget", 4),
    ("east", "widget", 3),
    ("north", "widget", 0),
    ("west", "gadget", 12),
    ("east", "gadget", 7),
    ("south", "gadget", -2),
]


def top_per_region(rows):
    positive = [row for row in rows if row[2] > 0]
    # groupby only groups adjacent equal keys, so sorting by region is required.
    for region, group in groupby(sorted(positive, key=lambda row: row[0]),
                                 key=lambda row: row[0]):
        yield region, max(group, key=lambda row: row[2])


result = list(top_per_region(ROWS))
print("top per region:", result)
assert dict(result) == {
    "east": ("east", "widget", 10),
    "west": ("west", "gadget", 12),
}
assert "north" not in dict(result)
assert "south" not in dict(result)
print("assertions passed")
