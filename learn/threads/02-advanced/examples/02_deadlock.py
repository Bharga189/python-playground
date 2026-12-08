"""Example 02: Deadlock demonstration and avoidance

This example demonstrates a classic deadlock scenario with two locks
and how to avoid it using timeouts.
"""

import threading
import time


def worker1(lock1, lock2):
    """Thread that acquires lock1 then lock2 - potential deadlock scenario."""
    print("Thread-1: acquiring lock1")
    with lock1:
        print("Thread-1: holding lock1, waiting for lock2")
        # This will cause deadlock if Thread-2 holds lock2 and waits for lock1
        with lock2:
            print("Thread-1: acquired both locks")


def worker2(lock2, lock1):
    """Thread that acquires lock2 then lock1 - the classic deadlock."""
    print("Thread-2: acquiring lock2")
    with lock2:
        print("Thread-2: holding lock2, waiting for lock1")
        # This will cause deadlock if Thread-1 holds lock1 and waits for lock2
        with lock1:
            print("Thread-2: acquired both locks")


if __name__ == "__main__":
    lock_a = threading.Lock()
    lock_b = threading.Lock()

    t1 = threading.Thread(target=worker1, args=(lock_a, lock_b))
    t2 = threading.Thread(target=worker2, args=(lock_b, lock_a))

    t1.start()
    t2.start()

    t1.join(timeout=5)  # Timeout to prevent hanging indefinitely
    t2.join(timeout=5)

    print("Main thread: done (or timed out)")