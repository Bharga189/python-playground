"""A live event stream where a bounded queue applies backpressure."""

import asyncio
import logging

logging.basicConfig(level=logging.INFO, format="%(message)s")
log = logging.getLogger("stream")

EVENTS = 12
PRODUCE_INTERVAL = 0.05
CONSUME_TIME = 0.12
QUEUE_SIZE = 4


async def event_source():
    for seq in range(EVENTS):
        await asyncio.sleep(PRODUCE_INTERVAL)
        yield {"seq": seq, "value": seq * seq}


async def producer(queue: asyncio.Queue) -> None:
    async for event in event_source():
        await queue.put(event)            # blocks while the queue is full
        log.info("produced seq=%-2d queue=%d", event["seq"], queue.qsize())
    await queue.put(None)                 # sentinel: stream finished


async def consumer(queue: asyncio.Queue, handled: list[int]) -> None:
    while True:
        event = await queue.get()
        if event is None:
            queue.task_done()
            return
        await asyncio.sleep(CONSUME_TIME)  # slow downstream work
        handled.append(event["seq"])
        queue.task_done()
        log.info("consumed seq=%-2d queue=%d", event["seq"], queue.qsize())


async def main() -> None:
    queue: asyncio.Queue = asyncio.Queue(maxsize=QUEUE_SIZE)
    handled: list[int] = []

    await asyncio.gather(
        producer(queue),
        consumer(queue, handled),
    )
    await queue.join()

    log.info("stream closed handled=%d", len(handled))
    assert len(handled) == EVENTS


if __name__ == "__main__":
    asyncio.run(main())
