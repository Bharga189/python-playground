"""A bounded queue forces the fast producer to wait for the slow consumer."""

import asyncio


async def producer(queue: asyncio.Queue) -> None:
    for item in range(4):
        await asyncio.sleep(0.05)
        await queue.put(item)          # blocks while the queue is full
        print(f"put {item:<2} queue={queue.qsize()}")
    await queue.put(None)              # sentinel: no more items


async def consumer(queue: asyncio.Queue) -> None:
    while True:
        item = await queue.get()
        if item is None:
            return
        await asyncio.sleep(0.15)      # consumer is slower than producer
        print(f"got {item:<2} queue={queue.qsize()}")


async def main() -> None:
    queue: asyncio.Queue = asyncio.Queue(maxsize=2)
    await asyncio.gather(producer(queue), consumer(queue))
    print("producer and consumer finished")


if __name__ == "__main__":
    asyncio.run(main())
