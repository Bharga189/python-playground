import asyncio
import time


def parse() -> str:
    time.sleep(0.2)
    return "parsed"


async def bad() -> str:
    return parse()                      # blocks the event loop


async def fixed() -> str:
    return await asyncio.to_thread(parse)   # runs in a worker thread


async def probe(stop: asyncio.Event) -> float:
    worst = 0.0
    while not stop.is_set():
        before = time.perf_counter()
        await asyncio.sleep(0.02)
        worst = max(worst, time.perf_counter() - before - 0.02)
    return worst


async def measure(run) -> float:
    stop = asyncio.Event()
    monitor = asyncio.create_task(probe(stop))
    await asyncio.sleep(0.05)           # let the probe settle
    print("result:", await run())
    await asyncio.sleep(0.05)           # let the probe observe the stall
    stop.set()
    return await monitor


async def main() -> None:
    direct = await measure(bad)
    threaded = await measure(fixed)
    print(f"direct lag:    {direct:.3f}s")
    print(f"to_thread lag: {threaded:.3f}s")
    assert direct > 0.1
    assert threaded < 0.08


if __name__ == "__main__":
    asyncio.run(main())
