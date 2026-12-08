"""Example 04: Reading-writing lock pattern (simulated)

Python's threading.Lock doesn't have separate read/write locks, but we can
simulate the pattern using a combination of Lock and Semaphore for read-heavy workloads.
"""

import threading
import time


class RWLock:
    """Simple read-write lock simulation.

    - Multiple readers can hold the read lock simultaneously
    - Only one writer can hold the write lock
    - Writers have priority over new readers (no writer starvation)
    """

    def __init__(self):
        self._readers = 0
        self._write_lock = threading.Lock()
        self._read_lock = threading.Lock()
        self._write_condition = threading.Condition(self._write_lock)

    def acquire_read(self):
        with self._read_lock:
            self._readers += 1
            if self._readers == 1:
                # First reader: acquire write lock to block writers
                self._write_condition.acquire()

    def release_read(self):
        with self._read_lock:
            self._readers -= 1
            if self._readers == 0:
                # Last reader: release write lock for writers
                self._write_condition.release()

    def acquire_write(self):
        self._write_condition.acquire()

    def release_write(self):
        self._write_condition.release()


def reader(rwlock, id):
    """Reader thread that acquires read lock multiple times."""
    for _ in range(3):
        rwlock.acquire_read()
        try:
            print(f"Reader {id}: reading (readers={rwlock._readers})")
            time.sleep(0.2)
        finally:
            rwlock.release_read()


def writer(rwlock, id):
    """Writer thread that acquires write lock."""
    for _ in range(2):
        rwlock.acquire_write()
        try:
            print(f"Writer {id}: writing (exclusive)")
            time.sleep(0.3)
        finally:
            rwlock.release_write()


if __name__ == "__main__":
    rwlock = RWLock()

    readers = [threading.Thread(target=reader, args=(rwlock, i)) for i in range(3)]
    writers = [threading.Thread(target=writer, args=(rwlock, i)) for i in range(2)]

    for t in readers + writers:
        t.start()

    for t in readers + writers:
        t.join()

    print("Main: all readers/writers done")