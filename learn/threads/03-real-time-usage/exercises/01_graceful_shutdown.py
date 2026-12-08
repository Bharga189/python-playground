"""Exercise 01: Graceful shutdown with Event

Implement a graceful shutdown pattern using threading.Event. Create 3 worker
threads that check the event before each iteration, and a monitor thread that
sets the event after 2 seconds.
"""

import threading
import time


if __name__ == "__main__":
    # TODO: Create shutdown_event = threading.Event()
    # TODO: Create 3 worker threads that check shutdown_event.is_set() before each iteration
    # TODO: Create a monitor thread that sets shutdown_event after 2 seconds
    # TODO: Join all worker threads
    pass