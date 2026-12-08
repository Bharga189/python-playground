"""Retries belong in a decorator; the client method stays about the request."""

import functools
import logging
import time

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
logger = logging.getLogger("api")


class TransientError(Exception):
    """A failure worth retrying, such as a 503 or a dropped connection."""


def retry(attempts: int = 3, base_delay: float = 0.01):
    if attempts < 1:
        raise ValueError("attempts must be at least 1")

    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            for attempt in range(1, attempts + 1):
                try:
                    return fn(*args, **kwargs)
                except TransientError as exc:
                    if attempt == attempts:
                        logger.error("%s failed after %d attempts: %s", fn.__name__, attempt, exc)
                        raise
                    delay = base_delay * (2 ** (attempt - 1))
                    logger.warning("%s attempt %d failed: %s; retrying in %.3fs",
                                   fn.__name__, attempt, exc, delay)
                    time.sleep(delay)

        return wrapper

    return decorator


class ApiClient:
    def __init__(self, failures_before_success: int = 2) -> None:
        self.failures_left = failures_before_success
        self.calls = 0

    @retry(attempts=3, base_delay=0.01)
    def fetch(self, key: str) -> dict:
        self.calls += 1
        if self.failures_left > 0:
            self.failures_left -= 1
            raise TransientError("upstream 503")
        return {"key": key, "value": 42}


client = ApiClient(failures_before_success=2)
result = client.fetch("answer")
print("result:", result)
print("calls:", client.calls)
assert client.calls == 3

# A permanent failure is not retried; it escapes on the first call.
class BrokenClient:
    @retry(attempts=3)
    def fetch(self, key: str) -> dict:
        raise ValueError(f"invalid key: {key}")


try:
    BrokenClient().fetch("bad key")
except ValueError as exc:
    print("permanent failure:", exc)

# The loop is bounded even when every attempt fails.
class DownClient:
    def __init__(self) -> None:
        self.calls = 0

    @retry(attempts=2, base_delay=0.0)
    def fetch(self) -> None:
        self.calls += 1
        raise TransientError("still down")


down = DownClient()
try:
    down.fetch()
except TransientError as exc:
    print("gave up:", exc, "after", down.calls, "calls")
assert down.calls == 2
