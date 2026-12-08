"""Example 03: Daemon threads

This example demonstrates the difference between daemon and non-daemon threads,
and how Python exits when only daemon threads are running.
"""

import threading
import time


def worker():
    """Function that runs in a thread and does some work."""
    print("Worker thread started")
    time.sleep(3)
    print("Worker thread finished (this won't print if daemon)")


if __name__ == "__main__":
    # Create a daemon thread - will NOT prevent program exit
    t_daemon = threading.Thread(target=worker, daemon=True)
    t_daemon.start()
    print("Main thread: daemon thread started, main thread continues...")

    # Main thread finishes quickly
    print("Main thread finished")
    # The daemon thread will be killed when main exits