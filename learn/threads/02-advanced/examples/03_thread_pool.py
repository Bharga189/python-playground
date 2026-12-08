"""Example 03: Using ThreadPoolExecutor for managed threads

This example demonstrates the modern approach to thread management using
concurrent.futures.ThreadPoolExecutor.
"""

import concurrent.futures
import time


def worker(duration, identifier):
    """Simulate work with a given duration."""
    print(f"Thread {identifier}: working for {duration}s")
    time.sleep(duration)
    print(f"Thread {identifier}: finished")
    return f"result-{identifier}"


if __name__ == "__main__":
    # Create a thread pool with max 3 workers
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        # Submit 5 tasks to the pool
        futures = []
        for i in range(5):
            future = executor.submit(worker, 1.0, i)
            futures.append(future)

        # Wait for all tasks to complete
        print("Main: submitted 5 tasks to pool of 3 workers")
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            print(f"Main: got result {result}")

    print("Main: all tasks done, executor shut down")