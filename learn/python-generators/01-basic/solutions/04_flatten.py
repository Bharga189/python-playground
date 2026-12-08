"""Solution: recursive flatten with yield from, plus an iterative version."""

def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item


def flatten_iter(nested):
    stack = list(reversed(nested))
    while stack:
        item = stack.pop()
        if isinstance(item, list):
            stack.extend(reversed(item))
        else:
            yield item


data = [1, [2, [3, [4]]], 5]
expected = [1, 2, 3, 4, 5]
print("recursive:", list(flatten(data)))
print("iterative:", list(flatten_iter(data)))
assert list(flatten(data)) == expected
assert list(flatten_iter(data)) == expected

# The iterative version does not grow the Python call stack with depth.
deep = 5
nested = []
cursor = nested
for _ in range(deep):
    child = []
    cursor.append(child)
    cursor = child
cursor.append("bottom")
print("deep result:", list(flatten_iter(nested)))
assert list(flatten_iter(nested)) == ["bottom"]

# Recursion at 1000+ levels hits the interpreter recursion limit.
print("use flatten_iter for input depth that can exceed Python's recursion limit")
