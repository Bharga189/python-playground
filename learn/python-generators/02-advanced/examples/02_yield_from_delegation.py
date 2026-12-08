"""yield from is a transparent proxy for the whole generator protocol."""

def sub():
    received = yield "sub-ready"
    while received != "stop":
        received = yield f"sub-got:{received}"
    return "sub-done"


def proxy():
    result = yield from sub()
    print("  proxy captured:", result)
    yield "proxy-done"


p = proxy()
print("primed:", next(p))
print("send x:", p.send("x"))
print("send stop:", p.send("stop"))
print("rest:", list(p))

# throw() is forwarded to the sub-generator while it is delegating.
def guarded_proxy():
    try:
        yield from sub()
    except ValueError as exc:
        print("  proxy caught:", exc)
        yield "proxy-handled"


g = guarded_proxy()
print("guarded primed:", next(g))
print("guarded throw:", g.throw(ValueError("bad value")))
print("guarded rest:", list(g))

# close() on the proxy closes the sub-generator too.
def traced_sub():
    try:
        while True:
            yield "data"
    finally:
        print("  sub cleaned up")


def traced_proxy():
    yield from traced_sub()


t = traced_proxy()
print("traced primed:", next(t))
t.close()
print("proxy closed; sub ran its finally")
