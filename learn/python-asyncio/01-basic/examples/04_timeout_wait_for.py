"""wait_for cancels the inner coroutine on timeout; finally still runs."""

import asyncio


async def slow_job() -> str:
    try:
        await asyncio.sleep(5)
        return "finished"
    finally:
        print("slow_job: cleanup ran")


async def main() -> None:
    try:
        result = await asyncio.wait_for(slow_job(), timeout=0.2)
    except TimeoutError:
        print("timed out after 0.2s")
    else:
        print("result:", result)


if __name__ == "__main__":
    asyncio.run(main())
