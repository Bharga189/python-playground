"""A generator function returns a generator object that yields values lazily."""

def countdown(n: int):
    print("  body starts")
    while n > 0:
        print(f"  about to yield {n}")
        yield n
        n -= 1
    print("  body ends")


print("calling the function does not run the body")
numbers = countdown(2)
print("type:", type(numbers).__name__)
print("has __iter__:", hasattr(numbers, "__iter__"))
print("has __next__:", hasattr(numbers, "__next__"))

print("first next:")
print("  got:", next(numbers))
print("second next:")
print("  got:", next(numbers))

print("third next:")
try:
    next(numbers)
except StopIteration as exc:
    print("  StopIteration, value:", exc.value)

# The generator is exhausted: further calls keep raising StopIteration.
try:
    next(numbers)
except StopIteration:
    print("still exhausted")

# A regular function with return gives the value immediately.
def countdown_list(n: int) -> list[int]:
    return list(range(n, 0, -1))


print("list version:", countdown_list(3))
print("generator version:", list(countdown(3)))
