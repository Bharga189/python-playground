import asyncio
import time

active = 0
peak = 0


async def work(item: int, semaphore: asyncio.Semaphore) -> int:
    global active, peak
    async with semaphore:
        active += 1
        peak = max(peak, active)
        try:
            await asyncio.sleep(0.1)
            return item
        finally:
            active -= 1


async def main() -> None:
    semaphore = asyncio.Semaphore(4)
    start = time.perf_counter()
    results = await asyncio.gather(*(work(i, semaphore) for i in range(20)))
    elapsed = time.perf_counter() - start

    print(f"results={len(results)} peak={peak} elapsed={elapsed:.2f}s")
    assert peak == 4
    assert elapsed < 1.0


if __name__ == "__main__":
    asyncio.run(main())
