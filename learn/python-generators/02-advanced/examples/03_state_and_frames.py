"""A generator is a suspended frame you can inspect (but should not mutate)."""

import inspect


def countdown(start: int):
    remaining = start
    while remaining > 0:
        received = yield remaining
        if received is not None:
            remaining = received
        else:
            remaining -= 1


gen = countdown(3)
print("type:", type(gen).__name__)
print("initial state:", inspect.getgeneratorstate(gen))
print("frame exists:", gen.gi_frame is not None)
print("running:", gen.gi_running)

print("first:", next(gen))
print("suspended state:", inspect.getgeneratorstate(gen))
print("suspended locals:", gen.gi_frame.f_locals)

# send() changes the local that the suspended yield receives into.
print("jump to 1:", gen.send(1))
print("locals now:", gen.gi_frame.f_locals)

print("finish:", list(gen))
print("final state:", inspect.getgeneratorstate(gen))
print("frame released:", gen.gi_frame is None)

print("code name:", gen.gi_code.co_name)
print("code first line:", gen.gi_code.co_firstlineno)

# A brand-new generator has not allocated an executing frame yet.
def one_shot():
    yield 1


new = one_shot()
print("new state:", inspect.getgeneratorstate(new))
new.close()
print("after close:", inspect.getgeneratorstate(new), new.gi_frame is None)
