"""Solution 02: Avoid deadlock with lock ordering

Modify the deadlock example (example 02) to use a consistent lock ordering
to prevent deadlocks. Use the same two locks but always acquire them in the
same order.
"""

import threading
import time


def worker_safe(lock1, lock2):
    """Thread that acquires lock1 then lock2 - consistent ordering."""
    print("Thread: acquiring lock1")
    with lock1:
        print("Thread: holding lock1, waiting for lock2")
        with lock2:
            print("Thread: acquired both locks")


if __name__ == "__main__":
    lock_a = threading.Lock()
    lock_b = threading.Lock()

    # Both threads now acquire locks in the same order: lock_a then lock_b
    t1 = threading.Thread(target=worker_safe, args=(lock_a, lock_b))
    t2 = threading.Thread(target=worker_safe, args=(lock_a, lock_b))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Main thread: done (no deadlock)")