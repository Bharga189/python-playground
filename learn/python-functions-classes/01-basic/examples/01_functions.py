"""A function is a named, reusable block of code that receives arguments."""

def greet(name: str) -> str:
    """Return a greeting for name."""
    return f"Hello, {name}!"


print(greet("Ada"))
print(greet(name="Grace"))

# A function is an object: it has a type, a name, and a docstring.
print("type:", type(greet).__name__)
print("name:", greet.__name__)
print("doc:", greet.__doc__)

# No return statement means the value None.
def log(message: str) -> None:
    print("log:", message)


returned = log("checkpoint")
print("log returned:", returned)

# Multiple values come back as one tuple, which callers can unpack.
def stats(values: list[int]) -> tuple[int, int]:
    return min(values), max(values)


low, high = stats([3, 1, 4, 1, 5])
print("stats:", low, high)

# Functions are first-class values: assign, pass, and store them.
def apply(fn, value: int) -> int:
    return fn(value)


def double(value: int) -> int:
    return value * 2


print("passed function:", apply(double, 21))
operations = {"double": double, "negate": lambda value: -value}
print("dispatch:", operations["negate"](7))
