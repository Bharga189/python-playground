"""Example 02: Basic thread metrics and monitoring

This example demonstrates how to collect and report basic metrics from
a threaded application, including success/failure counts and thread health.
"""

import threading
import time
import random


# Metrics state
metrics = {
    "total_tasks": 0,
    "completed_tasks": 0,
    "failed_tasks": 0,
    "errors": [],
}
metrics_lock = threading.Lock()


def worker(task_id, will_fail=False):
    """Worker that processes a task and reports metrics."""
    try:
        # Simulate work
        time.sleep(random.uniform(0.1, 0.5))

        if will_fail:
            raise ValueError(f"Task {task_id} failed!")

        with metrics_lock:
            metrics["completed_tasks"] += 1
    except Exception as e:
        with metrics_lock:
            metrics["failed_tasks"] += 1
            metrics["errors"].append((task_id, str(e)))


if __name__ == "__main__":
    num_tasks = 20

    # Launch worker threads
    threads = []
    for i in range(num_tasks):
        will_fail = random.random() < 0.15  # 15% chance of failure
        t = threading.Thread(target=worker, args=(i, will_fail))
        threads.append(t)
        t.start()

    # Wait for all threads to complete
    for t in threads:
        t.join()

    # Report metrics
    with metrics_lock:
        total = metrics["total_tasks"]
        completed = metrics["completed_tasks"]
        failed = metrics["failed_tasks"]
        error_count = len(metrics["errors"])

    print(f"=== Thread Metrics Report ===")
    print(f"Total tasks: {total}")
    print(f"Completed: {completed}")
    print(f"Failed: {failed}")
    print(f"Error details: {error_count} errors")
    if metrics["errors"]:
        print("Sample errors:")
        for task_id, error in metrics["errors"][:3]:
            print(f"  Task {task_id}: {error}")