# Real-time Usage Level: Python Threading in Production

## What You'll Learn

- End-to-end production threading scenarios
- Error handling, retries, and timeouts
- Observability: logs, metrics, and what to watch
- Configuration and secrets handling
- Load, latency, and scaling considerations
- Deployment notes and a short runbook

## End-to-End Scenario: Web Request Processor

This level assembles a complete production scenario from the earlier levels:
1. Thread pool for handling requests
2. Error handling with timeouts
3. Observability with logging and metrics
4. Graceful shutdown

## Error Handling, Retries, and Timeouts

- Use `threading.Event` for cancellation signals
- Implement try/except in worker functions
- Set reasonable timeouts on `join()` calls
- Graceful degradation when threads fail

## Observability: Logs, Metrics, and What to Watch

- Thread lifecycle logging (start, finish, errors)
- Error counts and success rates
- Thread count monitoring to detect leaks
- Use `threading.active_count()` for health checks

## Configuration and Secrets Handling

- Thread pool size from environment variables
- Timeout values from configuration
- Use `os.environ.get()` with sensible defaults

## Load, Latency, and Scaling Considerations

- GIL limits true parallelism for CPU-bound work
- I/O-bound work benefits from threading
- Thread count vs. core count tradeoffs
- Monitor `active_count()` for thread leaks

## Deployment Notes and Runbook

### Symptoms → Checks → Fixes

| Symptom | Check | Fix |
|---------|-------|-----|
| High memory usage | `threading.active_count()`, inspect thread list | Check for unjoined threads, thread leaks |
| Slow responses | Monitor queue times, thread pool saturation | Increase pool size, optimize worker logic |
| Thread crashes | Check logs for unhandled exceptions | Add try/except in worker functions |
| Deadlock detected | Check lock ordering, wait patterns | Reorder lock acquisition, use timeouts |

## Runnable Examples (2–4 runnable examples or reproducible demos)

1. `01_live_plot.py` — Real-time metrics plotting with matplotlib
2. `02_metrics.py` — Basic thread metrics and monitoring
3. `03_graceful_shutdown.py` — Graceful shutdown with Event signals
4. `04_error_handling.py` — Error handling and retries in threads

## Self-Check Checklist

- [ ] I can set up a thread pool for production workloads
- [ ] I can implement timeouts and graceful shutdown
- [ ] I can add basic observability (logs, metrics) to threaded code
- [ ] I understand GIL limitations and when to use multiprocessing
- [ ] I can configure thread settings via environment variables