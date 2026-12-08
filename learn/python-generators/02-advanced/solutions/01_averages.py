"""Solution: running average driven by send()."""

def averages():
    total = 0.0
    count = 0
    try:
        while True:
            value = yield None if count == 0 else total / count
            total += value
            count += 1
    finally:
        print("averages closed; final count:", count)


gen = averages()
print("primed:", next(gen))
print("mean:", gen.send(2))
print("mean:", gen.send(4))
print("mean:", gen.send(6))

assert next(averages()) is None
check = averages()
next(check)
assert check.send(2) == 2.0
assert check.send(4) == 3.0
assert check.send(6) == 4.0
check.close()

raw = averages()
try:
    raw.send(1)
except TypeError as exc:
    print("send before priming:", exc)
finally:
    raw.close()
