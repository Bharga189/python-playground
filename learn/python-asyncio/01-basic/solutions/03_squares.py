import asyncio


async def squares(n: int):
    for i in range(1, n + 1):
        await asyncio.sleep(0.05)
        yield i * i


async def main() -> None:
    collected = [value async for value in squares(5)]
    print(collected)
    assert collected == [1, 4, 9, 16, 25]

    stream = squares(3)
    print(await anext(stream))   # 1
    print(await anext(stream))   # 4


if __name__ == "__main__":
    asyncio.run(main())
