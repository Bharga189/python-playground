"""Measure event-loop lag: a blocking call freezes everything on the loop."""

import asyncio
import time


async def ticker(stop: asyncio.Event) -> float:
    worst = 0.0
    while not stop.is_set():
        before = time.perf_counter()
        await asyncio.sleep(0.05)
        lag = time.perf_counter() - before - 0.05
        worst = max(worst, lag)
    return worst


async def measure(blocking: bool) -> float:
    stop = asyncio.Event()
    monitor = asyncio.create_task(ticker(stop))
    await asyncio.sleep(0.12)          # healthy warm-up cycles

    if blocking:
        time.sleep(0.5)                # BUG: freezes the event loop
    else:
        await asyncio.to_thread(time.sleep, 0.5)   # fix: runs in a worker thread

    await asyncio.sleep(0.12)          # let the ticker observe the delay
    stop.set()
    return await monitor


async def main() -> None:
    blocked = await measure(blocking=True)
    offloaded = await measure(blocking=False)

    print(f"worst loop lag with time.sleep: {blocked:.2f}s")
    print(f"worst loop lag with to_thread:  {offloaded:.2f}s")
    assert blocked > 0.3
    assert offloaded < 0.1


if __name__ == "__main__":
    asyncio.run(main())
