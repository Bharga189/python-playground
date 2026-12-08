"""Example 04: Using Lock for mutual exclusion

This example demonstrates how to use a Lock to protect shared data from
race conditions when multiple threads access it concurrently.
"""

import threading
import time


shared_counter = 0
lock = threading.Lock()


def increment_counter():
    """Increment the shared counter with a lock."""
    global shared_counter
    for _ in range(100000):
        # Acquire the lock before accessing shared data
        with lock:
            shared_counter += 1


if __name__ == "__main__":
    # Create multiple threads that increment the counter
    threads = []
    for _ in range(4):
        t = threading.Thread(target=increment_counter)
        threads.append(t)
        t.start()

    # Wait for all threads to finish
    for t in threads:
        t.join()

    print(f"Expected counter value: 400000")
    print(f"Actual counter value: {shared_counter}")
    print(f"Counter is correct: {shared_counter == 400000}")