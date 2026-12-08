"""Solution 01: GIL measurement

Measure the GIL release pattern from example 01 and compare single vs
multi-threaded speedup for CPU-bound work. What do you observe?
"""

import threading
import time


def cpu_bound_work(loops):
    """CPU-bound work that holds the GIL for the duration."""
    x = 0
    for i in range(loops):
        x += i
    return x


if __name__ == "__main__":
    # Measure time for CPU-bound work with 1 thread
    start = time.time()
    t1 = threading.Thread(target=cpu_bound_work, args=(100_000_000,))
    t1.start()
    t1.join()
    single_thread_time = time.time() - start
    print(f"Single thread CPU-bound: {single_thread_time:.2f}s")

    # Measure time for CPU-bound work with 2 threads
    start = time.time()
    t1 = threading.Thread(target=cpu_bound_work, args=(100_000_000,))
    t2 = threading.Thread(target=cpu_bound_work, args=(100_000_000,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    multi_thread_time = time.time() - start
    print(f"Two threads CPU-bound: {multi_thread_time:.2f}s")

    # Observe: multi-threaded is not significantly faster due to GIL
    print(f"\nRatio (single/multi): {single_thread_time / multi_thread_time:.2f}x")
    print("Observation: Due to the GIL, CPU-bound threads don't truly parallelize;"
    " the 2-thread version takes roughly the same time as 1 thread.")