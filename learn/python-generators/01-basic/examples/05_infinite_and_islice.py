"""Generators can be infinite; the consumer decides when to stop."""

from itertools import count, cycle, islice


def naturals():
    value = 0
    while True:
        yield value
        value += 1


def take(n: int, iterable) -> list:
    return list(islice(iterable, n))


print("take 5:", take(5, naturals()))
print("take 3 squares:", take(3, (n * n for n in naturals())))

# islice consumes exactly n items; the rest of the iterator is still usable.
counter = count(start=10)
print("first:", next(counter))
print("next three:", take(3, counter))
print("continues at:", next(counter))

# zip stops at the shortest input, which bounds an infinite generator.
print("zip with a string:", list(zip(naturals(), "abc")))

# Filtering an infinite source stays lazy.
evens = (n for n in count() if n % 2 == 0)
print("first five evens:", take(5, evens))

# cycle repeats a finite input forever; bound it with islice.
pattern = cycle(["on", "off"])
print("pattern:", take(5, pattern))

# A for loop over an infinite generator never ends without break/return.
for value in naturals():
    if value >= 3:
        print("stopped at:", value)
        break

print("done: no unbounded collection was built")
