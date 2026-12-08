import asyncio
import time


async def job(name: str, delay: float, fail: bool = False) -> str:
    await asyncio.sleep(delay)
    if fail:
        raise ValueError(f"{name} failed")
    return name


async def main() -> None:
    start = time.perf_counter()
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(job("a", 0.05))
            tg.create_task(job("b", 0.1, fail=True))
            # c is cancelled when b fails, so its 3 s sleep never completes.
            tg.create_task(job("c", 3))
    except* ValueError as group:
        print("errors:", group.exceptions)

    elapsed = time.perf_counter() - start
    print(f"elapsed={elapsed:.2f}s")
    assert elapsed < 1.0


if __name__ == "__main__":
    asyncio.run(main())
