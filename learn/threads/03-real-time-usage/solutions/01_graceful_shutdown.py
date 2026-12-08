"""Solution 01: Graceful shutdown with Event

Implement a graceful shutdown pattern using threading.Event. Create 3 worker
threads that check the event before each iteration, and a monitor thread that
sets the event after 2 seconds.
"""

import threading
import time


shutdown_event = threading.Event()


def worker(name, iterations=5):
    """Worker that checks shutdown_event.is_set() before each iteration."""
    for i in range(iterations):
        if shutdown_event.is_set():
            print(f"Worker {name}: shutdown requested, exiting")
            return

        print(f"Worker {name}: iteration {i + 1}")
        time.sleep(0.5)

    print(f"Worker {name}: completed normal iterations")


def monitor():
    """Monitor that sets shutdown after a delay."""
    time.sleep(2)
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