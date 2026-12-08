"""Solution 02: Daemon thread

Modify the daemon thread example to ensure the daemon thread completes before program exit.
"""

import threading
import time


def worker():
    print("Worker started")
    time.sleep(3)
    print("Worker finished")


if __name__ == "__main__":
    # Use a non-daemon thread and join to ensure completion
    t = threading.Thread(target=worker)
    t.start()
    t.join()
    print("Main thread: worker completed")