"""Example 01: Real-time metrics plotting with matplotlib

This example demonstrates real-time plotting of thread metrics as they change.
Uses matplotlib interactive mode to update a live plot.
"""

import threading
import time
import matplotlib.pyplot as plt
from collections import deque


# Shared state for metrics
metrics = {
    "thread_count": deque(maxlen=50),
    "timestamp": deque(maxlen=50),
}
metrics_lock = threading.Lock()


def monitor_thread_count():
    """Monitor and record thread count at regular intervals."""
    while True:
        with metrics_lock:
            metrics["thread_count"].append(threading.active_count())
            metrics["timestamp"].append(time.time())
        time.sleep(0.5)


def worker():
    """Simulate a worker thread that may create other threads."""
    for _ in range(3):
        time.sleep(1)  # Simulate work
    # Start a sub-thread to demonstrate counting
    t = threading.Thread(target=lambda: time.sleep(2))
    t.start()


if __name__ == "__main__":
    # Start monitoring thread
    monitor = threading.Thread(target=monitor_thread_count, daemon=True)
    monitor.start()

    # Run workers
    for i in range(3):
        threading.Thread(target=worker, daemon=True).start()

    # Allow time for metrics to be collected
    time.sleep(3)

    # Plot the real-time metrics
    with metrics_lock:
        times = list(metrics["timestamp"])
        counts = list(metrics["thread_count"])

    plt.ion()
    fig, ax = plt.subplots()
    ax.plot(times, counts, "b-")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Active Threads")
    ax.set_title("Real-time Thread Metrics")
    ax.grid(True)
    plt.show()