"""Example 03: Graceful shutdown with Event signals

This example demonstrates how to gracefully shut down threads using
threading.Event as a cancellation signal. All workers check the event
periodically and exit cleanly when it's set.
"""

import threading
import time


# Event to signal all threads to shut down
shutdown_event = threading.Event()


def worker(name, iterations=5):
    """Worker that checks shutdown_event before each iteration."""
    for i in range(iterations):
        # Check if shutdown has been requested
        if shutdown_event.is_set():
            print(f"Worker {name}: shutdown requested, exiting")
            return

        print(f"Worker {name}: iteration {i + 1}")
        time.sleep(0.5)  # Simulate work

    print(f"Worker {name}: completed normal iterations")


def monitor():
    """Monitor that sets shutdown after a delay."""
    time.sleep(1.5)
    print("Monitor: setting shutdown event")
    shutdown_event.set()


if __name__ == "__main__":
    # Start worker threads
    workers = []
    for i in range(3):
        w = threading.Thread(target=worker, args=(f"-{i}",))
        workers.append(w)
        w.start()

    # Start monitor thread
    monitor = threading.Thread(target=monitor)
    monitor.start()

    # Wait for all workers to finish
    for w in workers:
        w.join()

    print("Main: all workers terminated gracefully")