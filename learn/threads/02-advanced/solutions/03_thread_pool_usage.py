"""Solution 03: ThreadPoolExecutor usage

Use ThreadPoolExecutor to run 5 concurrent tasks with a maximum of 2 workers.
Capture and print each result as it completes.
"""

import concurrent.futures
import time


def worker(duration, identifier):
    """Simulate work."""
    time.sleep(duration)
    return f"task-{identifier}-done"


if __name__ == "__main__":
    # Create a ThreadPoolExecutor with max_workers=2
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
        # Submit 5 tasks
        futures = []
        for i in range(5):
            future = executor.submit(worker, 0.5, i)
            futures.append(future)

        # Print results as they complete
        print("Main: waiting for results...")
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            print(f"Main: got {result}")

    print("Main: all tasks done, executor shut down")