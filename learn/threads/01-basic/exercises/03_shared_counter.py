"""Exercise 03: Shared counter with Lock

Use a Lock to protect a shared list append operation across 10 threads.
"""

import threading


results = []
lock = threading.Lock()


def append_result(thread_id):
    # TODO: Use the lock to protect the append to shared results
    pass


if __name__ == "__main__":
    # TODO: Create 10 threads that each call append_result(i)
    # TODO: Join all threads
    # TODO: Verify len(results) == 10
    pass