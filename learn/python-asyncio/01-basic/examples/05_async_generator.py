"""Async generators produce items lazily and can be consumed one at a time."""

import asyncio


async def countdown(start: int):
    while start > 0:
        await asyncio.sleep(0.1)
        yield start
        start -= 1


async def main() -> None:
    values = []
    async for value in countdown(3):
        print(f"tick {value}")
        values.append(value)
    print("collected:", values)

    stream = countdown(2)
    print("first via anext:", await anext(stream))


if __name__ == "__main__":
    asyncio.run(main())
