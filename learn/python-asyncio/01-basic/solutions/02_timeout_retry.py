import asyncio

attempts = 0


async def fetch() -> str:
    global attempts
    attempts += 1
    if attempts == 1:
        await asyncio.sleep(1)     # first attempt is deliberately too slow
    return "payload"


async def fetch_with_retry() -> str:
    try:
        return await asyncio.wait_for(fetch(), timeout=0.1)
    except TimeoutError:
        print("first attempt timed out; retrying")
        return await asyncio.wait_for(fetch(), timeout=0.1)


async def main() -> None:
    print(await fetch_with_retry())
    print("attempts:", attempts)
    assert attempts == 2


if __name__ == "__main__":
    asyncio.run(main())
