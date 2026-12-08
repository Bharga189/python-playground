"""Example 06: Measuring import overhead

This example demonstrates how to measure the overhead of imports
and identify which modules take the most time to import.
"""

import time


def measure_import_time(module_name, number=1):
    """Measure the import time of a module."""
    start = time.time()
    for _ in range(number):
        __import__(module_name)
    end = time.time()
    return (end - start) / number * 1000  # Convert to milliseconds


if __name__ == "__main__":
    # Measure import times for common modules
    modules_to_test = ["os", "json", "collections", "datetime", "random", "pathlib"]
    
    print("Import overhead measurements (average time in milliseconds):")
    print("-" * 60)
    
    for module in modules_to_test:
        try:
            avg_time = measure_import_time(module, number=3)
            print(f"{module:15s}: {avg_time:8.2f} ms")
        except Exception as e:
            print(f"{module:15s}: ERROR - {e}")
    
    print("-" * 60)
    print("(Measurements will vary by system and Python version)")