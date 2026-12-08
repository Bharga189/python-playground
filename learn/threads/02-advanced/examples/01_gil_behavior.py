"""Example 01: GIL behavior - which operations release the GIL

This example demonstrates which operations release the GIL and which don't,
helping understand when threading actually provides parallelism.
"""

import threading
import time
import _thread


def cpu_bound_work(loops):
    """CPU-bound work that holds the GIL for the duration."""
    x = 0
    for i in range(loops):
        x += i
    return x


def io_bound_work(duration):
    """I/O-bound work that releases the GIL during sleep."""
    time.sleep(duration)


if __name__ == "__main__":
    # CPU-bound: threads won't truly parallelize due to GIL
    print("=== CPU-bound work ===")
    start = time.time()
    t1 = threading.Thread(target=cpu_bound_work, args=(100_000_000,))
    t2 = threading.Thread(target=cpu_bound_work, args=(100_000_000,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    cpu_time = time.time() - start
    print(f"CPU-bound with 2 threads: {cpu_time:.2f}s")

    # I/O-bound: threads can run concurrently
    print("\n=== I/O-bound work ===")
    start = time.time()
    t1 = threading.Thread(target=io_bound_work, args=(1,))
    t2 = threading.Thread(target=io_bound_work, args=(1,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    io_time = time.time() - start
    print(f"I/O-bound with 2 threads: {io_time:.2f}s (should be ~1s, not ~2s)")