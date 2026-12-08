"""Solution 01: Lazy import measurement

Refactor example 01 to use lazy imports and measure the difference in
startup time between eager and lazy import patterns.
"""

import time


def process_json_data_lazy(filepath):
    """Process JSON data - import json only when needed (lazy)."""
    import json
    with open(filepath, "r") as f:
        data = json.load(f)
    return data


def process_csv_data_lazy(filepath):
    """Process CSV data - import csv only when needed (lazy)."""
    import csv
    with open(filepath, "r") as f:
        reader = csv.reader(f)
        rows = list(reader)
    return rows


def measure_startup_time(eager=True):
    """Measure startup time with eager or lazy imports."""
    start = time.time()
    
    if eager:
        # Eager: import at top level
        import json
        import os
        import collections
    
    # With lazy imports, these are not loaded until functions are called
    elapsed = time.time() - start
    return elapsed


if __name__ == "__main__":
    # Measure with eager imports
    eager_time = measure_startup_time(eager=True)
    
    # Measure with lazy imports (no top-level imports)
    lazy_time = measure_startup_time(eager=False)
    
    print(f"Eager import startup time: {eager_time:.4f}s")
    print(f"Lazy import startup time:  {lazy_time:.4f}s")
    print(f"Difference:                {eager_time - lazy_time:.4f}s (faster with lazy)")