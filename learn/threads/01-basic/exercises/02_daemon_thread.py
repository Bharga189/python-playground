"""Exercise 02: Daemon thread

Modify the daemon thread example to ensure the daemon thread completes before program exit.
"""

import threading
import time


def worker():
    print("Worker started")
    time.sleep(3)
    print("Worker finished")


if __name__ == "__main__":
    # TODO: Create a non-daemon thread and join it to ensure completion
    # TODO: Alternatively, set daemon=True and wait long enough for it to finish
    pass