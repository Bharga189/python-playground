"""Solution: a decorator with per-decoration state."""

import functools


def count_calls(fn):
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return fn(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


@count_calls
def greet(name: str) -> str:
    """Return a greeting."""
    return f"Hello, {name}"


class Greeter:
    @count_calls
    def greet(self, name: str) -> str:
        return f"{self.__class__.__name__} greets {name}"


print(greet("Ada"))
print(greet("Grace"))
assert greet.calls == 2
assert greet.__name__ == "greet"
assert greet.__doc__ == "Return a greeting."

greeter = Greeter()
print(greeter.greet("Linus"))
print(greeter.greet("Guido"))
assert Greeter.greet.calls == 2
print("names preserved:", Greeter.greet.__name__)
print("method count:", Greeter.greet.calls)
