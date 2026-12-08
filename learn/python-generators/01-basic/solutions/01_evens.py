"""Solution: a generator function that starts on the first next()."""

def evens(limit: int):
    print("  body started")
    value = 0
    while value < limit:
        yield value
        value += 2
    print("  body finished")


print("created without running the body")
numbers = evens(10)
print("first:", next(numbers))
print("rest:", list(numbers))
assert list(evens(10)) == [0, 2, 4, 6, 8]
print("assertions passed")
