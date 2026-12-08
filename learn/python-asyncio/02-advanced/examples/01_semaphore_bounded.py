"""Limit expensive work to three concurrent calls and prove the limit held."""

import asyncio
import time

active = 0
max_active = 0


async def fetch(item: int, semaphore: asyncio.Semaphore) -> int:
    global active, max_active
    async with semaphore:              # only N holders get past this line
        active += 1
        max_active = max(max_active, active)
        try:
            await asyncio.sleep(0.2)
            return item
        finally:
            active -= 1


async def main() -> None:
    semaphore = asyncio.Semaphore(3)
    start = time.perf_counter()
    results = await asyncio.gather(*(fetch(i, semaphore) for i in range(10)))
    elapsed = time.perf_counter() - start

    print("results:", results)
    print("max in flight:", max_active)
    print(f"elapsed: {elapsed:.2f}s")
    assert max_active <= 3


if __name__ == "__main__":
    asyncio.run(main())
