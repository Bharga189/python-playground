"""Example 05: Using Event for simple synchronization

This example demonstrates how to use threading.Event to signal between threads.
An Event manages an internal flag that can be set and cleared.
"""

import threading
import time


def waiter(event):
    """Wait for the event to be set before proceeding."""
    print("Waiter: waiting for event...")
    event.wait()  # Block until event is set
    print("Waiter: event was set, proceeding!")


def setter(event, delay):
    """Set the event after a delay."""
    time.sleep(delay)
    print("Setter: setting event now")
    event.set()


if __name__ == "__main__":
    event = threading.Event()

    # Create waiter thread
    w = threading.Thread(target=waiter, args=(event,))
    w.start()

    # Create setter thread - will set event after 2 seconds
    s = threading.Thread(target=setter, args=(event, 2))
    s.start()

    # Wait for both threads to finish
    w.join()
    s.join()

    print("Main thread: all done")