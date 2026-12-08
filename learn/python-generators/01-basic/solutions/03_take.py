"""Solution: take a prefix using the iterator protocol directly."""

def take(n: int, iterable) -> list:
    iterator = iter(iterable)
    result = []
    for _ in range(n):
        try:
            result.append(next(iterator))
        except StopIteration:
            break
    return result


def naturals():
    value = 0
    while True:
        yield value
        value += 1


print("short:", take(5, iter([1, 2])))
print("empty:", take(3, iter([])))
assert take(5, iter([1, 2])) == [1, 2]
assert take(3, iter([])) == []

stream = naturals()
print("prefix:", take(3, stream))
print("continues at:", next(stream))
assert take(3, naturals()) == [0, 1, 2]
print("assertions passed")
