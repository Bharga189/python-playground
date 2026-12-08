import asyncio
import time


async def add(a: int, b: int, delay: float) -> int:
    await asyncio.sleep(delay)
    return a + b


async def main() -> None:
    start = time.perf_counter()
    results = await asyncio.gather(add(1, 2, 0.2), add(3, 4, 0.2))
    elapsed = time.perf_counter() - start
    print(results, f"{elapsed:.2f}s")
    assert results == [3, 7]
    assert elapsed < 0.35, "calls did not run concurrently"


if __name__ == "__main__":
    asyncio.run(main())
