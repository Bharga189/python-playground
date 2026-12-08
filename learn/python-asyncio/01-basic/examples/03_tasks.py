"""create_task schedules work; it starts at the next await, not immediately."""

import asyncio


async def work(n: int) -> int:
    print(f"task {n}: start")
    await asyncio.sleep(0.3)
    print(f"task {n}: end")
    return n * 10


async def main() -> None:
    t1 = asyncio.create_task(work(1), name="worker-1")
    t2 = asyncio.create_task(work(2), name="worker-2")

    print(f"done immediately after create_task? {t1.done()}")
    await asyncio.sleep(0)            # yield once so both tasks can start
    print(f"done after one yield? {t1.done()}")
    print(f"task names: {t1.get_name()}, {t2.get_name()}")

    results = await asyncio.gather(t1, t2)
    print("results:", results)


if __name__ == "__main__":
    asyncio.run(main())
