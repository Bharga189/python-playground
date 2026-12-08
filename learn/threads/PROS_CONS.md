# Python Threads: Pros & Cons

## The Topic Itself

| Advantage | Why It Matters | Cost / Caveat |
|-----------|----------------|---------------|
| Simple API | `threading.Thread` is built-in, no external dependencies needed | Learning curve for proper synchronization |
| Fine-grained control | Control over thread lifecycle, daemon status, and synchronization | Manual error handling required |
| Works with any Python version | Available since Python 1.5.2 | GIL limits true parallelism for CPU-bound work |
| Integrated with standard library | No need for external packages for basic usage | Complex code can become hard to debug |

## Options Within the Topic

| Approach | Criteria | When to Use | When Not to Use |
|----------|----------|-------------|-----------------|
| `threading` module | Simplicity, no deps | Quick scripts, I/O-bound tasks | CPU-bound parallelism needed |
| `multiprocessing` module | True parallelism, bypasses GIL | CPU-bound work, multiple cores | Higher memory overhead, serialization needed |
| `concurrent.futures.ThreadPoolExecutor` | Managed pools, easier than raw threads | Production workloads, task queues | Very fine-grained task submission |
| `asyncio` with `to_thread` | Cooperative multitasking, low overhead | I/O-bound, structured concurrency | Requires async-compatible code |

## When to Use / When Not to Use

**Use threading when:**
- Performing I/O-bound work (network requests, file operations)
- Need simple synchronization primitives (Lock, Event, Condition)
- Working with legacy code that uses threads

**Avoid threading for CPU-bound work when:**
- Need true parallelism across multiple cores
- Processing large datasets numerically
- Performance-critical path requiring parallelism

## Costs

| Cost | Description |
|------|-------------|
| Learning Curve | Understanding GIL, proper locking, and avoiding race conditions |
| Ecosystem Maturity | Built-in, but advanced patterns may require additional study |
| Performance Overhead | Thread creation and context switching has overhead |
| Operational Burden | Debugging concurrency issues can be challenging |
| Lock-in | Tightly coupled to Python's GIL behavior |