"""Example 03: Compare eager vs lazy import startup times

This example compares the startup time of eager imports (at top level)
vs lazy imports (inside functions).
"""

import time


def run_with_eager_imports():
    """Run with imports at top level."""
    import json
    import os
    import collections
    import math
    
    # Simulate some work
    time.sleep(0.01)
    return len(json.dumps([1, 2, 3])), os.getcwd(), max(collections.Counter([1, 2, 3]).keys()), math.pi


def run_with_lazy_imports():
    """Run with imports inside functions (lazy)."""
    # No imports at top level
    time.sleep(0.01)
    
    # Import only what we need when we need it
    import json
    import os
    import collections
    import math
    
    # Simulate some work
    time.sleep(0.01)
    return len(json.dumps([1, 2, 3])), os.getcwd(), max(collections.Counter([1, 2, 3]).keys()), math.pi


if __name__ == "__main__":
    # Measure eager import startup + work
    start = time.time()
    result_eager = run_with_eager_imports()
    eager_total = time.time() - start
    
    # Measure lazy import startup + work
    start = time.time()
    result_lazy = run_with_lazy_imports()
    lazy_total = time.time() - start
    
    print("=== Eager vs Lazy Import Startup Comparison ===")
    print(f"Eager: {eager_total:.4f}s (imports + work)")
    print(f"Lazy:  {lazy_total:.4f}s (imports + work)")
    print(f"Difference: {eager_total - lazy_total:.4f}s")
    
    # Check results match
    print(f"\nResults match: {result_eager == result_lazy}")
    if result_eager == result_lazy:
        print(f"  Result: {result_eager}")