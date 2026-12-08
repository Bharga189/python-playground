"""Shield keeps a critical task alive when its caller is cancelled or times out."""

import asyncio


async def save_report() -> str:
    print("save: start")
    try:
        await asyncio.sleep(0.4)
        print("save: finished")
        return "saved"
    except asyncio.CancelledError:
        print("save: cancelled")
        raise
    finally:
        print("save: cleanup")


async def main() -> None:
    inner = asyncio.create_task(save_report())

    try:
        await asyncio.wait_for(asyncio.shield(inner), timeout=0.1)
    except TimeoutError:
        print("caller timed out")

    print("inner done right after timeout?", inner.done())
    print("await inner:", await inner)


if __name__ == "__main__":
    asyncio.run(main())
