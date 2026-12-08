"""Solution 03: Shared counter with Lock

Use a Lock to protect a shared list append operation across 10 threads.
"""

import threading


results = []
lock = threading.Lock()


def append_result(thread_id):
    # Use the lock to protect the append to shared results
    with lock:
        results.append(thread_id)


if __name__ == "__main__":
    # Create 10 threads that each call append_result(i)
    threads = []
    for i in range(10):
        t = threading.Thread(target=append_result, args=(i,))
        threads.append(t)
        t.start()

    # Join all threads
    for t in threads:
        t.join()

    # Verify len(results) == 10
    assert len(results) == 10, f"Expected 10 results, got {len(results)}"
    print(f"Successfully collected {len(results)} results from 10 threads")