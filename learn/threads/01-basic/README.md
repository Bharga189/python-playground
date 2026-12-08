# Basic Level: Python Threading Fundamentals

## What You'll Learn

- Core threading concepts and the mental model
- How to create and start threads
- Thread synchronization primitives
- Basic patterns: joining threads, daemon threads

## Setup

No external dependencies needed — `threading` is part of Python's standard library.

## Core Vocabulary

- **Thread**: A lightweight unit of execution within a process
- **GIL**: Global Interpreter Lock — limits true parallelism for CPU-bound work
- **Daemon thread**: A thread that runs in the background and doesn't prevent shutdown
- **Join**: Waiting for a thread to finish execution

## Examples (7 numbered examples, each teaching one concept)

1. `01_creating_and_starting.py` — Basic thread creation and start
2. `02_joining_threads.py` — Waiting for threads to complete
3. `03_daemon_threads.py` — Daemon vs non-daemon thread behavior
4. `04_lock_basic.py` — Using Lock for mutual exclusion
5. `05_event_basic.py` — Using Event for simple synchronization
6. `06_thread_local.py` — Using local state per thread
7. `07_simple_counter.py` — Counter with race condition demonstration

Each example is a standalone Python file runnable with `python <filename>.py`.

## Exercises (3–5 exercises with solutions)

1. Create a thread that prints numbers 1-5, then have the main thread print "done" after joining
2. Modify the daemon thread example to ensure the daemon thread completes before program exit
3. Use a Lock to protect a shared list append operation across 10 threads

### Solutions

See `solutions/` directory for full solutions with explanations.

### Diagrams

Thread lifecycle diagram: `diagrams/thread_lifecycle.html`

## Self-Check Checklist

- [ ] I can explain what a thread is and how it differs from a process
- [ ] I can create and start a basic Thread
- [ ] I can use `join()` to wait for a thread to finish
- [ ] I understand the difference between daemon and non-daemon threads
- [ ] I can use `Lock` to prevent race conditions on shared data
- [ ] I can use `Event` to signal between threads