"""Example 02: Joining threads

This example demonstrates how to use `join()` to wait for a thread to finish
before continuing in the main thread.
"""

import threading
import time


def worker(duration):
    """Function that runs in a new thread and sleeps for a given duration."""
    print(f"Worker thread started, sleeping for {duration}s")
    time.sleep(duration)
    print(f"Worker thread finished after {duration}s")


if __name__ == "__main__":
    # Create a thread with a target function and arguments
    t = threading.Thread(target=worker, args=(3,))

    # Start the thread
    t.start()
    print("Main thread: worker has started, doing other work...")

    # Wait for the worker thread to finish before continuing
    t.join()
    print("Main thread: worker has finished, continuing execution")