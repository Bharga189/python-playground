"""Example 06: Using thread-local state

This example demonstrates threading.local, which provides data that is
unique to each thread. Each thread gets its own copy of the variable.
"""

import threading
import time


def worker_thread(num, local):
    """Run in a thread and use thread-local storage."""
    # Each thread has its own 'counter' attribute
    local.counter = 0
    for _ in range(3):
        local.counter += 1
        print(f"Thread {num}: counter = {local.counter}, sleeping...")
        time.sleep(0.5)


if __name__ == "__main__":
    # Create thread-local storage
    local = threading.local()

    # Create multiple threads sharing the same 'local' object
    threads = []
    for i in range(3):
        t = threading.Thread(target=worker_thread, args=(i, local))
        threads.append(t)
        t.start()

    # Wait for all threads to finish
    for t in threads:
        t.join()

    print("Main thread: all threads finished")