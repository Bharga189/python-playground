"""Solution: replace a mutable default with None."""

def collect(value: str, bucket: list[str] | None = None) -> list[str]:
    if bucket is None:
        bucket = []
    bucket.append(value)
    return bucket


first = collect("a")
second = collect("b")
print("first:", first)
print("second:", second)
assert first == ["a"]
assert second == ["b"]
assert first is not second

shared: list[str] = []
print("shared:", collect("c", shared))
assert shared == ["c"]
assert collect("d", shared) is shared
print("caller list reused:", shared)
