"""Solution 01: Basic concepts

Create a thread that prints numbers 1-5, then have the main thread print
"done" after joining.
"""

import threading
import time


def print_numbers():
    for i in range(1, 6):
        print(i)
        time.sleep(0.2)


if __name__ == "__main__":
    t = threading.Thread(target=print_numbers)
    t.start()
    t.join()
    print("done")