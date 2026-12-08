"""async def with yield produces an async generator, consumed with async for."""

import asyncio


async def ticker(count: int):
    try:
        for value in range(count):
            await asyncio.sleep(0)
            yield value
    finally:
        print("ticker closed")


async def echo():
    received = None
    while True:
        received = yield received
        if received == "stop":
            return


async def main() -> None:
    values = [value async for value in ticker(3)]
    print("async for:", values)

    agen = ticker(2)
    print("anext:", await anext(agen))
    print("anext:", await anext(agen))
    try:
        await anext(agen)
    except StopAsyncIteration:
        print("StopAsyncIteration after the last value")

    # An async generator is not awaitable and does not implement __iter__.
    print("has __aiter__:", hasattr(ticker(1), "__aiter__"))
    print("has __iter__:", hasattr(ticker(1), "__iter__"))

    e = echo()
    print("primed:", await anext(e))
    print("asend hi:", await e.asend("hi"))
    try:
        await e.asend("stop")
    except StopAsyncIteration:
        print("asend stop finished the generator")

    closed = ticker(10)
    print("first:", await anext(closed))
    await closed.aclose()

    # Async comprehensions consume async iterables directly.
    doubled = [value * 2 async for value in ticker(3)]
    print("async comprehension:", doubled)


asyncio.run(main())
