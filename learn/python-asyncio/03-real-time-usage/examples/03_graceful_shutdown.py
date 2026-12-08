"""Cancel a worker pool and let every worker clean up; queued jobs stay queued."""

import asyncio
import logging

logging.basicConfig(level=logging.INFO, format="%(message)s")
log = logging.getLogger("shutdown")

JOBS = 12
WORK_TIME = 0.2
WORKERS = 3


async def worker(name: str, queue: asyncio.Queue, processed: list[int]) -> None:
    try:
        while True:
            job = await queue.get()
            try:
                await asyncio.sleep(WORK_TIME)
                processed.append(job)
                log.info("%s finished job=%d", name, job)
            finally:
                queue.task_done()
    except asyncio.CancelledError:
        log.info("%s: cancelled, cleaning up", name)
        raise
    finally:
        log.info("%s: exited", name)


async def main() -> None:
    queue: asyncio.Queue = asyncio.Queue()
    for job in range(JOBS):
        queue.put_nowait(job)

    processed: list[int] = []
    workers = [
        asyncio.create_task(worker(f"worker-{i}", queue, processed))
        for i in range(WORKERS)
    ]

    await asyncio.sleep(0.5)              # let the pool work for a while
    log.info("shutdown requested")
    for task in workers:
        task.cancel()
    await asyncio.gather(*workers, return_exceptions=True)

    log.info(
        "processed=%d remaining=%d",
        len(processed), queue.qsize(),
    )


if __name__ == "__main__":
    asyncio.run(main())
