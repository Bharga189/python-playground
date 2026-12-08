"""Example 04: Error handling and retries in threads

This example demonstrates proper error handling and retry logic within
worker threads, including exponential backoff and error propagation.
"""

import threading
import time
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(threadName)s] %(levelname)s: %(message)s",
)


def worker_with_retries(task_id, max_retries=3):
    """Worker that retries on failure with exponential backoff."""
    for attempt in range(1, max_retries + 1):
        try:
            # Simulate intermittent failure
            if task_id % 5 == 0 and attempt < max_retries:
                raise RuntimeError(f"Transient error on task {task_id}, attempt {attempt}")

            # Simulate work
            time.sleep(0.3)
            logging.info(f"Task {task_id} succeeded on attempt {attempt}")
            return True

        except Exception as e:
            wait_time = 0.5 * (2 ** (attempt - 1))  # Exponential backoff
            logging.warning(
                f"Task {task_id} failed attempt {attempt}: {e}, retrying in {wait_time}s"
            )
            time.sleep(wait_time)

    logging.error(f"Task {task_id} failed after {max_retries} attempts")
    return False


if __name__ == "__main__":
    num_tasks = 7

    threads = []
    for i in range(num_tasks):
        t = threading.Thread(target=worker_with_retries, args=(i,))
        threads.append(t)
        t.start()

    # Wait for all threads to complete
    for t in threads:
        t.join()

    logging.info("All tasks completed")