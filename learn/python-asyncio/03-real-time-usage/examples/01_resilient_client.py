"""Production-shaped async client: timeouts, retries, jitter, bounded concurrency."""

import asyncio
import logging
import random
import time
from dataclasses import dataclass

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)-7s %(name)s %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("client")

MAX_CONCURRENCY = 4
REQUEST_TIMEOUT = 0.25
MAX_ATTEMPTS = 3
BACKOFF_BASE = 0.05

attempts_by_key: dict[str, int] = {}


@dataclass
class Response:
    key: str
    value: str
    attempts: int


class UpstreamError(Exception):
    """Transient failure from the simulated upstream."""


async def upstream_call(key: str) -> str:
    attempt = attempts_by_key.get(key, 0) + 1
    attempts_by_key[key] = attempt

    await asyncio.sleep(0.03)                 # simulated network latency
    if attempt < 3:
        raise UpstreamError(f"transient failure on attempt {attempt}")
    if key == "slow":                         # always exceeds the timeout
        await asyncio.sleep(REQUEST_TIMEOUT + 0.1)
    return f"value-for-{key}"


async def fetch_with_retry(key: str, semaphore: asyncio.Semaphore) -> Response:
    backoff = BACKOFF_BASE
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            async with semaphore:             # hold a slot only during the call
                async with asyncio.timeout(REQUEST_TIMEOUT):
                    value = await upstream_call(key)
            log.info("ok key=%s attempt=%d", key, attempt)
            return Response(key, value, attempt)
        except (TimeoutError, UpstreamError) as exc:
            log.warning("retry key=%s attempt=%d error=%s", key, attempt, exc)
            if attempt == MAX_ATTEMPTS:
                raise
            await asyncio.sleep(backoff + random.uniform(0, 0.02))
            backoff *= 2
    raise AssertionError("unreachable")


async def main() -> None:
    keys = [f"key-{i}" for i in range(8)] + ["slow"]
    semaphore = asyncio.Semaphore(MAX_CONCURRENCY)

    start = time.perf_counter()
    results = await asyncio.gather(
        *(fetch_with_retry(key, semaphore) for key in keys),
        return_exceptions=True,
    )
    elapsed = time.perf_counter() - start

    ok = [result for result in results if isinstance(result, Response)]
    failed = [result for result in results if isinstance(result, BaseException)]
    retried = [result for result in ok if result.attempts > 1]

    log.info(
        "done ok=%d failed=%d retried=%d elapsed=%.2fs",
        len(ok), len(failed), len(retried), elapsed,
    )
    for exc in failed:
        log.error("gave up: %r", exc)

    assert len(ok) == 8, "expected every normal key to succeed"
    assert len(failed) == 1, "the slow key should exhaust its timeout"


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        log.info("shutdown requested")
