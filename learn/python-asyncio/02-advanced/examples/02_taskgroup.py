"""One failing child cancels its siblings; the group raises an ExceptionGroup."""

import asyncio


async def job(name: str, delay: float, fail: bool = False) -> str:
    print(f"{name}: start")
    try:
        await asyncio.sleep(delay)
        if fail:
            raise RuntimeError(f"{name} failed")
        print(f"{name}: done")
        return name
    except asyncio.CancelledError:
        print(f"{name}: cancelled")
        raise
    finally:
        print(f"{name}: cleanup")


async def main() -> None:
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(job("a", 0.1))
            tg.create_task(job("b", 0.2, fail=True))
            tg.create_task(job("c", 5))
    except* RuntimeError as group:
        for exc in group.exceptions:
            print("caught:", exc)

    print("after the group")


if __name__ == "__main__":
    asyncio.run(main())
