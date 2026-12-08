"""A suspended generator can receive values, exceptions, and a close request."""

def accumulator():
    total = 0
    print("  started")
    try:
        while True:
            value = yield total
            if value is None:
                continue
            print("  received", value)
            total += value
    except GeneratorExit:
        print("  close requested")
        raise
    finally:
        print("  cleanup runs on close or error")


acc = accumulator()
print("primed:", next(acc))

# send() resumes and makes its argument the value of the suspended yield.
print("after 5:", acc.send(5))
print("after 2:", acc.send(2))

# close() raises GeneratorExit inside the generator at the yield point.
acc.close()

# Sending before priming is an error: there is no yield to receive it.
fresh = accumulator()
try:
    fresh.send(1)
except TypeError as exc:
    print("send before next:", exc)
finally:
    fresh.close()


def handler():
    try:
        while True:
            yield "waiting"
    except ValueError as exc:
        print("  handler caught:", exc)
        yield "recovered"
        return


source = handler()
print("handler primed:", next(source))
print("throw result:", source.throw(ValueError("bad input")))
print("handler exhausted:", list(source))

# An exception thrown into a generator without a matching handler propagates.
plain = handler()
next(plain)
try:
    plain.throw(KeyError("missing"))
except KeyError as exc:
    print("unhandled throw propagated:", exc)
