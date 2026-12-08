"""Exercise 01: GIL measurement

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
    # TODO: Measure time for CPU-bound work with 1 thread
    # TODO: Measure time for CPU-bound work with 2 threads
    # TODO: Compare results and explain observations regarding the GIL
    pass