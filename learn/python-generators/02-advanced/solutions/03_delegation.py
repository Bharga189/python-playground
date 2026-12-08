"""Solution: capture a delegated return value and handle a thrown error."""

def inner():
    yield 1
    yield 2
    return "done"


captured = []


def outer():
    result = yield from inner()
    captured.append(result)
    yield "after"


print("outer:", list(outer()))
print("captured:", captured)
assert captured == ["done"]


def guarded():
    try:
        yield from inner()
    except ValueError as exc:
        print("caught:", exc)
        yield "handled"


proxy = guarded()
print("primed:", next(proxy))
print("throw result:", proxy.throw(ValueError("bad")))
print("rest:", list(proxy))

# A return value is also available via StopIteration when driving manually.
manual = inner()
while True:
    try:
        print("value:", next(manual))
    except StopIteration as stop:
        print("StopIteration value:", stop.value)
        break
