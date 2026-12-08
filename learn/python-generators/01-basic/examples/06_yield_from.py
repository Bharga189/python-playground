"""yield from delegates iteration to another generator."""

def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item


print("flatten:", list(flatten([1, [2, [3, 4]], 5])))

# yield from also forwards the sub-generator's return value.
def inner():
    yield "a"
    yield "b"
    return "inner finished"


def outer():
    result = yield from inner()
    print("  delegated generator returned:", result)
    yield "c"


print("outer:", list(outer()))

# Delegation avoids a manual for-loop around each source.
def countdown(start: int):
    while start > 0:
        yield start
        start -= 1


def combined(*generators):
    for generator in generators:
        yield from generator


print("combined:", list(combined(countdown(3), flatten([["x"], "y"]))))

# The delegated generator is still lazy: values arrive as they are yielded.
def traced(name, values):
    for value in values:
        print(f"  {name} yields {value}")
        yield value


pipeline = combined(traced("first", [1, 2]), traced("second", [3]))
print("delegated lazily:")
print("got:", next(pipeline))
print("got:", next(pipeline))
print("rest:", list(pipeline))
