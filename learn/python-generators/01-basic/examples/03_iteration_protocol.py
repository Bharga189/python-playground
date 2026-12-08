"""Both custom iterators and generators implement iter() and next()."""

import itertools


class Countdown:
    def __init__(self, start: int) -> None:
        self.current = start

    def __iter__(self):
        return self

    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


print("custom iterator:", list(Countdown(3)))

# A for loop is a next() loop with StopIteration handled for you.
manual = Countdown(2)
print("iter(manual) is manual:", iter(manual) is manual)
while True:
    try:
        print("manual next:", next(manual))
    except StopIteration:
        print("loop finished")
        break


def countdown_generator(start: int):
    while start > 0:
        yield start
        start -= 1


gen = countdown_generator(3)
print("generator type:", type(gen).__name__)
print("iter(gen) is gen:", iter(gen) is gen)
print("list(gen):", list(gen))

# Generator-based iterators are shorter, but the protocol is the same.
print("islice on an iterator:", list(itertools.islice(countdown_generator(5), 2)))

# Iterators are consumed by zip/for once; a list can be reused.
pairs = list(zip(["a", "b"], countdown_generator(2)))
print("zip result:", pairs)
print("zip again with the same generator:", list(zip(["a", "b"], gen)))
