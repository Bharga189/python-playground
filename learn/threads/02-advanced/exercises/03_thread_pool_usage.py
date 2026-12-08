"""Exercise 03: ThreadPoolExecutor usage

Use ThreadPoolExecutor to run 5 concurrent tasks with a maximum of 2 workers.
Capture and print each result as it completes.
"""

import concurrent.futures
import time


def worker(duration, identifier):
    """Simulate work."""
    time.sleep(duration)
    return f"task-{identifier}-done"


if __name__ == "__main__":
    # TODO: Create a ThreadPoolExecutor with max_workers=2
    # TODO: Submit 5 tasks and print results as they complete
    # TODO: Use as_completed or wait for all
    pass