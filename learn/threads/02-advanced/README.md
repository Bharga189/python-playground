# Advanced Level: Python Threading Internals and Patterns

## What You'll Learn

- How the Global Interpreter Lock (GIL) actually works
- Performance characteristics and measurement
- Edge cases, failure modes, and debugging techniques
- Advanced patterns: thread pools, synchronization primitives

## Internals and Performance

- GIL behavior: which operations release it, and which don't
- Measuring thread overhead and scalability
- CPU-bound vs I/O-bound thread performance

## Edge Cases and Debugging

- Race conditions and deadlock detection
- Thread starvation and livelock
- Debugging concurrent code with logging and tracebacks

## Examples (4-6 examples covering patterns, concurrency, and non-obvious behavior)

1. `01_gil_behavior.py` — Which operations release the GIL
2. `02_deadlock.py` — Demonstrating and avoiding deadlocks
3. `03_thread_pool.py` — Using ThreadPoolExecutor for managed threads
4. `04_rw_lock.py` — Reading-writing lock pattern (simulated)
5. `05_thread_local_adv.py` — Advanced thread-local storage patterns
6. `06_producer_consumer.py` — Bounded producer-consumer queue

Each example is a standalone Python file runnable with `python <filename>.py`.

## Exercises (3-5 exercises with solutions)

1. Measure the GIL release pattern in example 01 and compare single vs multi-threaded speedup
2. Modify the deadlock example to use a timeout with `threading.Lock.acquire(timeout=...)`
3. Implement a bounded producer-consumer queue using a simple list and Lock + Event

## Self-Check Checklist

- [ ] I can explain what the GIL is and how it affects threading
- [ ] I can identify common deadlock patterns
- [ ] I can use `ThreadPoolExecutor` for managed thread pools
- [ ] I understand thread-local storage and when to use it
- [ ] I can implement basic producer-consumer patterns