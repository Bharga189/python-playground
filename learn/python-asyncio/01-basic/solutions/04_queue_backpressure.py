import asyncio
import time

start = 0.0


def now() -> str:
    return f"{time.perf_counter() - start:.2f}s"


async def producer(queue: asyncio.Queue) -> None:
    for item in range(5):
        await queue.put(item)
        print(f"put {item}  at {now()}")
    await queue.put(None)


async def consumer(queue: asyncio.Queue) -> None:
    while True:
        item = await queue.get()
        if item is None:
            return
        await asyncio.sleep(0.1)
        print(f"got {item}  at {now()}")


async def main() -> None:
    global start
    start = time.perf_counter()
    queue: asyncio.Queue = asyncio.Queue(maxsize=1)
    await asyncio.gather(producer(queue), consumer(queue))


if __name__ == "__main__":
    asyncio.run(main())
