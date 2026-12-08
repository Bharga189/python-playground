# FastAPI — real-time usage scenarios

Three production-shaped uses of the 0.163–0.165 controls, each backed by a runnable example executed on 2026-12-08 against FastAPI 0.165.2. See [the verification log](#verification-log) for the environment and stderr notes.

## Scenario 1 — A public webhook ingest that must not buffer a 500 MB body

- **Situation:** a multi-tenant event API accepts JSON webhooks. Most events are a few kilobytes, but one bulk endpoint legitimately receives up to 1 MiB. The service sits behind a proxy today, but internal callers and direct pod traffic bypass it.
- **Before (0.135.2 baseline):** no in-process cap exists; the entire body is read and validated before any application-level rejection. A proxy limit protects only the path that goes through the proxy. (Baseline behavior read from the installed signature, not executed.)
- **After (0.165.2):** the app declares a 64 KiB cap, the bulk route overrides it with 1 MiB, and a 70 KiB request to the normal route is rejected with **413** before the handler runs.
- **When to adopt:** any service reachable without a proxy, or any API whose routes need different body budgets (uploads vs JSON).
- **When not to:** if all traffic is already bounded at the edge *and* the app has no other ingress — but note the in-process limit is still the only one that covers internal callers.
- **Tradeoffs:** clients must handle 413; middleware that reads the body before routing is subject to the **app** limit, so an upload route cannot escape a low app-wide cap if middleware buffers first. [S8](SOURCES.md#s8)
- **Example:** [`examples/01_body_limits.py`](examples/01_body_limits.py)
- **Verification:** `uv run --with-requirements requirements.txt python examples/01_body_limits.py` → all three statuses as expected, handler invoked twice.

| Dimension | Baseline 0.135.2 | Latest 0.165.2 | Evidence |
|---|---|---|---|
| In-process body cap | absent (`FastAPI.__init__` has no `max_body_size`) | app/router/route/`include_router()` | [S8](SOURCES.md#s8) |
| 70 KiB request to a 64 KiB route | reaches parsing/validation | **413**, handler not called | observed |
| Per-route override | needs separate middleware | `max_body_size=` on the decorator | [S8](SOURCES.md#s8) |
| Chunked body without `Content-Length` | no byte-count guard | counted as read; still rejected | [S8](SOURCES.md#s8) |

Measured output:

```text
small event -> POST /events                bytes=   1051 status=200
70 KiB event -> POST /events               bytes=  71707 status=413
70 KiB event -> POST /events/bulk          bytes=  71709 status=200
handler invocations: 2 (expected 2; the 413 never reached it)
PASS: app cap rejected 70 KiB with 413; route override accepted it
```

Migration sketch:

```python
app = FastAPI(max_body_size=64 * 1024)

@app.post("/events")
async def ingest(event: dict): ...

@app.post("/events/bulk", max_body_size=1024 * 1024)
async def bulk_ingest(events: list[dict]): ...
```

## Scenario 2 — A note form that must stop parser abuse before validation

- **Situation:** a support tool exposes a public note-submission form. Legitimate notes have a short body and an author; attackers can send thousands of fields or a multi-megabyte text part and force the parser to allocate before Pydantic ever validates.
- **Before (0.135.2 baseline):** the parser defaults apply (1,000 fields, 1,000 files, 1 MiB per text field) with no per-route tuning; tightening them required handling `request.form()` manually.
- **After (0.165.2):** `form_limits` caps the route at 3 fields and 1 KiB per text field; a fourth field and a 2 KiB field both return **400**, and the handler runs only for the valid request.
- **When to adopt:** public HTML forms, file-upload endpoints, and any route where the expected field count/size is known.
- **When not to:** forms that legitimately exceed the limits (bulk CSV as a text field, many dynamic rows) — raise that specific key rather than removing the limit.
- **Tradeoffs:** parser-limit errors are **400**, not validation **422**, so client error handling must branch; the limit applies to text parts, not uploaded file bytes, which need `max_body_size`. [S8](SOURCES.md#s8)
- **Example:** [`examples/02_form_limits.py`](examples/02_form_limits.py)
- **Verification:** `uv run --with-requirements requirements.txt python examples/02_form_limits.py` → 200/400/400, handler invoked once.

| Dimension | Baseline 0.135.2 | Latest 0.165.2 | Evidence |
|---|---|---|---|
| Form parser config | manual `request.form(...)` | `form_limits` on app/router/route | [S8](SOURCES.md#s8) |
| Default fields / files / part size | 1,000 / 1,000 / 1 MiB | unchanged | [S8](SOURCES.md#s8) |
| Four fields with `max_fields=3` | parser accepts (default 1,000) | **400** | observed |
| 2 KiB part with `max_part_size=1 KiB` | parser accepts (default 1 MiB) | **400** | observed |
| Handler invocation on parser error | n/a (no parser cap) | skipped | observed |

Measured output:

```text
2 fields, 5-byte text -> /notes                status=200
4 fields (limit 3) -> /notes                   status=400
2 KiB text field (limit 1 KiB) -> /notes       status=400
handler invocations: 1 (expected 1; parser rejections never reached it)
PASS: field-count and field-size overages both returned 400
```

Migration sketch:

```python
app = FastAPI(form_limits={"max_fields": 3, "max_part_size": 1024})

@app.post("/notes")
async def create_note(text: Annotated[str, Form()], author: Annotated[str, Form()]): ...
```

## Scenario 3 — Six live dashboards, one rate-limited upstream

- **Situation:** an operations dashboard opens an SSE stream per viewer, and each tick calls a rate-limited upstream. Six viewers open the page at once during an incident. The upstream allows two concurrent calls; without a bound, all six hit it together and get throttled.
- **Before (0.135.2 baseline):** no `max_concurrency` parameter exists; the usual fix is a module-level `asyncio.Semaphore` inside the dependency, which is easy to leak or scope incorrectly.
- **After (0.165.2):** a shared `Depends()` with `max_concurrency=2` holds a slot for the whole streamed response. Peak upstream calls fall from **6 to 2**; wall time rises from **0.54 s to 1.37 s** because the third wave waits.
- **When to adopt:** database pools, third-party rate limits, and streaming handlers that hold a resource until the response finishes.
- **When not to:** if the upstream can absorb the burst and latency matters more than protection; or if one request acquires several limited dependencies in inconsistent order — the docs warn this can deadlock. [S9](SOURCES.md#s9)
- **Tradeoffs:** queueing latency grows with the number of waves; the limit is **per `Depends()` object, per event loop, per worker process**, so four workers at `N=2` allow up to eight concurrent calls process-wide. [S9](SOURCES.md#s9)
- **Example:** [`examples/03_dependency_concurrency.py`](examples/03_dependency_concurrency.py)
- **Verification:** `uv run --with-requirements requirements.txt python examples/03_dependency_concurrency.py` → peak 6 → 2, 24 tick events both runs.

| Dimension | Baseline path (unlimited) | Latest path (`max_concurrency=2`) | Evidence |
|---|---|---|---|
| Peak concurrent upstream calls | **6** | **2** | observed |
| Wall time for six 0.4 s streams | **0.54 s** | **1.37 s** | observed |
| Worker thread while queued | n/a | not occupied | [S9](SOURCES.md#s9) |
| Limit ownership | function-local semaphore | shared `Depends()` object | [S9](SOURCES.md#s9) |
| Scope | app code decides | per event loop and worker process | [S9](SOURCES.md#s9) |

Measured output:

```text
unlimited: peak=6 elapsed=0.54s tick_events=24
limited:   peak=2 elapsed=1.37s tick_events=24 (max_concurrency=2)
PASS: peak upstream calls 6 -> 2; wall time 0.54s -> 1.37s
```

Timings vary by machine; the peak values and tick counts are asserted by the script. Migration sketch:

```python
async def upstream_slot():
    tracker.acquire()
    try:
        yield tracker          # holds the slot through the stream
    finally:
        tracker.release()

LimitedDep = Annotated[Tracker, Depends(upstream_slot, max_concurrency=2)]

@app.get("/progress")
async def progress(_: LimitedDep):
    return StreamingResponse(tick_stream(), media_type="text/event-stream")
```

<a id="verification-log"></a>

## Verification log

- **Date:** 2026-12-08, 10:31 +05:30 (05:01 UTC)
- **Runtime:** Python 3.14.3; `fastapi==0.165.2`; `uvicorn==0.42.0`; `httpx==0.28.1`; `python-multipart==0.0.34`
- **Commands** (run from `briefings/fastapi/2026-12-08/`):

```bash
uv run --with-requirements requirements.txt python examples/01_body_limits.py
uv run --with-requirements requirements.txt python examples/02_form_limits.py
uv run --with-requirements requirements.txt python examples/03_dependency_concurrency.py
```

- **Result:** all three exited 0 and printed `PASS`.
- **stderr:** examples 01 and 02 emit `StarletteDeprecationWarning: Using httpx with starlette.testclient is deprecated; install httpx2 instead` from `fastapi/testclient.py`. It is a warning only; all assertions passed. Not suppressed.
- **Not verified:** behavior on Python 3.11–3.13, multi-worker deployments, and the 0.135.2 "before" status codes (the baseline was inspected, not executed).
