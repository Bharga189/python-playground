# Level 3 — generators in production

**Goal:** stream data at a boundary with bounded memory, batch work with retries and metrics, and keep the producer from outrunning the consumer.

**Prerequisites:** levels 1 and 2.

Run from this folder:

```bash
python examples/01_streaming_logs.py
```

## What production adds

| Concern | Pattern used here | Why it matters |
|---|---|---|
| Untrusted bytes | Decode each line once with `errors="replace"` | One bad byte must not kill the stream |
| Malformed records | Yield an `invalid` event; count and continue | Partial data is normal |
| Early stop | `break` closes the generator; `finally` reports | A consumer must be able to stop without draining the source |
| Unbounded input | Consumer bounds with a counter or `islice` | `list()` on an endless generator is an outage |
| Batching | `islice` into lists of a fixed size | Downstream APIs work in batches; memory stays per-batch |
| Retries | Bounded attempts per batch, counted | Transient failures are normal; silent retries hide them |
| Rejected rows | Counted separately from stored rows | Data loss must be visible |
| Backpressure | Pull model: the source advances only when the sink asks | A slow sink cannot force unbounded buffering |
| Peak memory | `tracemalloc` around the pipeline | Claims need a measurement |

## 1. Streaming logs

[`examples/01_streaming_logs.py`](examples/01_streaming_logs.py)

`read_lines` decodes bytes line by line; `parse` splits level and message and emits `("invalid", line)` instead of raising; `only_errors` is a third stage. Counters live in the consumer, where the business meaning is.

The example shows three stops:

1. Full pass: every line counted.
2. Early `break` on the first error: the generator closes, `finally` runs, and the remaining lines are never decoded.
3. An endless byte source bounded by an index counter: memory and progress are controlled by the consumer.

## 2. Batched ETL with retries

[`examples/02_batched_etl.py`](examples/02_batched_etl.py)

- `rows()` yields input records lazily.
- `validated()` yields `("ok", row)` or `("rejected", reason, row)`; nothing raises for expected bad data.
- `batches()` collects at most `size` items with `islice`, including a short final batch.
- `Warehouse.insert` raises `TransientError` once; each batch retries up to three attempts, and a batch is dropped only after that.
- `metrics` counts batches, retries, stored, rejected, and failed batches.

Retries operate on the **batch**, which is already a list; the source generator is not restarted. That is why a batch is the retry unit and why the batch size bounds memory.

## 3. Backpressure

[`examples/03_backpressure_pipeline.py`](examples/03_backpressure_pipeline.py)

A generator pipeline is pull-based: the consumer calls `next()`, which pulls one item through the stages. The producer cannot run ahead, so in-flight work is one batch, not the whole input.

- Before the first batch, `produced` is `0`; after one batch of 1,000 it is `1,000`.
- Peak memory while streaming 20,000 1 KB payloads is hundreds of KB; materializing the same list costs several MB.
- In a threaded design, replace the pull loop with a **bounded** `queue.Queue(maxsize=...)`; an unbounded queue removes backpressure and reintroduces the memory problem.

## Production checklist

1. Decode at the boundary once; never mix `bytes` and `str` inside the pipeline.
2. Make malformed input an event, not an exception, unless the whole stream is invalid.
3. Bound every infinite source and every batch size.
4. Keep the retry unit equal to the idempotency unit; retrying a batch must be safe.
5. Count accepted, rejected, retried, and dropped records; alert on drops and unknown events.
6. Close generators you stop early (`close()` or let the `for` loop drop the reference) so `finally` releases resources.
7. Measure peak memory with `tracemalloc` and time-to-first-item before claiming a streaming win.
8. Prefer pull pipelines; if you must use threads/processes, make the queue bounded.

## Exercise

Extend `02_batched_etl.py`:

1. Add a `max_rejects` policy: abort the run with a clear error once rejected rows exceed a threshold.
2. Write `audit(batch)` that yields one line per stored row and consume it without building a list.
3. Make the warehouse fail two consecutive batches, assert both are retried, and check that `metrics["retries"]` matches the attempt count.

## Runbook

See [`runbook.md`](runbook.md) for empty generators, double consumption, unclosed sources, memory growth, `send`/priming errors, `groupby` mistakes, and async-generator misuse.

## Self-check

- [ ] I can explain why `break` stops the producer and when `finally` runs.
- [ ] I can name the counters I would alert on in the ETL example.
- [ ] I can explain why a batch is the retry unit.
- [ ] I can describe backpressure without saying "queue".
- [ ] I can bound an endless source at the consumer.
- [ ] I can state the measurement that justifies a streaming pipeline.

Return to the [`../README.md`](../README.md) for the full map.
