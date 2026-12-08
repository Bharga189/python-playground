"""Solution: chunked generator with a shorter final chunk and cleanup."""

def chunked(iterable, size: int):
    if size < 1:
        raise ValueError("size must be positive")
    chunk = []
    try:
        for item in iterable:
            chunk.append(item)
            if len(chunk) == size:
                yield chunk
                chunk = []
        if chunk:
            yield chunk
    finally:
        print("chunked cleanup, pending:", len(chunk))


print("chunks:", list(chunked(range(5), 2)))
assert list(chunked(range(5), 2)) == [[0, 1], [2, 3], [4]]
assert list(chunked([], 3)) == []

closed = False
def tracked():
    global closed
    try:
        yield from chunked(iter(range(10)), 2)
    finally:
        closed = True


stream = tracked()
print("first chunk:", next(stream))
stream.close()
print("closed flag:", closed)
assert closed is True

try:
    list(chunked([1], 0))
except ValueError as exc:
    print("rejected:", exc)
