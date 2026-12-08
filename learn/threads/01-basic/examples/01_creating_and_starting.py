"""Example 01: Creating and starting a thread

This example demonstrates the most basic way to create and start a thread
using Python's threading module.
"""

import threading
import time


def worker():
    """Function that runs in a new thread."""
    print("Worker thread started")
    time.sleep(1)
    print("Worker thread finished")


if __name__ == "__main__":
    # Create a thread targeting the worker function
    t = threading.Thread(target=worker)

    # Start the thread
    t.start()

    # Main thread continues immediately
    print("Main thread continues while worker runs")

    # Wait for the worker to finish
    t.join()
    print("Main thread finished waiting for worker")