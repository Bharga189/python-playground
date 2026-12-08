"""Exercise 01: Lazy import measurement

Refactor example 01 to use lazy imports and measure the difference in
startup time between eager and lazy import patterns.
"""

import time


def measure_startup_time(eager=True):
    """Measure startup time with eager or lazy imports."""
    start = time.time()
    
    if eager:
        # Eager: import at top level
        import json
        import os
        import collections
    # Lazy: imports happen inside functions
    
    end = time.time()
    return end - start


if __name__ == "__main__":
    # TODO: Measure startup time with eager imports
    # TODO: Measure startup time with lazy imports (only call functions that need them)
    # TODO: Compare the two and report the difference
    pass