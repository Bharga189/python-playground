# FastAPI — existing vs latest

- **Baseline read:** this repository has **no FastAPI learning pack**. The baseline is therefore the installed runtime (**0.135.2**, verified with `fastapi.__version__`) plus guidance that is still widely repeated for that generation. No repo `file:line` claims exist to quote.
- **Compared against:** FastAPI **0.165.2**, released **2026-12-05**.
- **Verdict:** **outdated** — the baseline lacks the three new controls and predates four breaking changes, one of which removes Python 3.10 support.

## Claim-by-claim

| # | Existing claim (baseline) | Status | Latest fact | Evidence | Action |
|---|---|---|---|---|---|
| 1 | "FastAPI has no built-in request-body cap; put `client_max_body_size` in nginx or write middleware." | wrong | `FastAPI(max_body_size=...)`, `APIRouter(max_body_size=...)`, per-route `max_body_size=...`, and `include_router()` all exist; the framework returns 413 itself. | [S8](SOURCES.md#s8), [S6](SOURCES.md#s6) | add |
| 2 | "A size check based on `Content-Length` is sufficient." | wrong | FastAPI counts bytes as it reads, including chunked bodies with no `Content-Length`, and stops at the limit. | [S8](SOURCES.md#s8) | add |
| 3 | "Any body limit is global to the app." | outdated | Limits inherit from app → router → route, and a route can set a smaller or larger value; mounted apps inherit the parent's limit unless overridden. | [S8](SOURCES.md#s8) | update |
| 4 | "Protect a database pool by hand-rolling `asyncio.Semaphore` inside the dependency." | outdated | `Depends(get_session, max_concurrency=5)` is built in; waiting does not occupy a worker thread. A hand-rolled semaphore remains a valid alternative for multi-resource ordering. | [S9](SOURCES.md#s9), [S7](SOURCES.md#s7) | update |
| 5 | "`max_concurrency` is one app-wide limit." | wrong | The limit belongs to the `Depends()` object and is per event loop and per worker process; reuse the same `Depends()`/`Annotated` alias to share it across routes. | [S9](SOURCES.md#s9) | add |
| 6 | "Starlette form limits require manually calling `request.form(...)` with custom settings." | outdated | `form_limits={"max_fields": ..., "max_files": ..., "max_part_size": ...}` applies automatically to `Form`/`File`/`UploadFile` parameters, including in dependencies. | [S8](SOURCES.md#s8), [S5](SOURCES.md#s5) | update |
| 7 | "A parser-limit violation surfaces as a 422 validation error." | wrong | Exceeding a form parser limit returns **400**; 422 remains the Pydantic validation path. | [S8](SOURCES.md#s8) | add |
| 8 | "FastAPI supports Python 3.10." | outdated | 0.162.6 dropped Python 3.10; 0.165.2 declares `Requires-Python: >=3.11`. | [S13](SOURCES.md#s13), [S3](SOURCES.md#s3) | update |
| 9 | "`Query(custom=...)`-style `**extra` keyword arguments still work." | outdated | `**extra` was removed from `Path`, `Query`, `Header`, `Cookie`, `Body`, `Form`, and `File` in 0.155.0; unknown kwargs raise `TypeError`. | [S2](SOURCES.md#s2) | remove |
| 10 | "`router.routes` is a flat list of `APIRoute` objects." | outdated | Since 0.137.0 it can contain intermediate router objects forming a tree. | [S2](SOURCES.md#s2) | update |
| 11 | "An omitted boolean form field means `False`." | outdated | Since 0.162.0 omitted `bool`/`bool \| None` form fields use their declared defaults or raise a missing-field error; declare `= False` for checkbox semantics. | [S2](SOURCES.md#s2) | update |
| 12 | "Upgrading adds new default caps." | wrong | `max_body_size=None` (unlimited), form defaults 1,000/1,000/1 MiB, and `max_concurrency=None` are unchanged. Installing 0.165.2 alone enforces nothing new. | [S8](SOURCES.md#s8), [S9](SOURCES.md#s9) | add |

Status values: `current`, `outdated`, `wrong`, `missing`, `removed`.

## What still holds

- **Edge limits are still worthwhile.** An nginx/load-balancer cap remains a useful outer boundary; the new `max_body_size` is an in-process control, not a replacement for network-level protection. (Inference from the two layers, not a claim that the docs recommend both.)
- **Hand-rolled semaphores are still valid** when a request needs several resources and acquisition order matters; FastAPI applies each limit separately and does not reserve future resources, which the docs call out as a deadlock risk. [S9](SOURCES.md#s9)
- **422 is still the validation error** for Pydantic field failures; only parser limits use 400. [S8](SOURCES.md#s8)
- **JSON request handling is unchanged** by the form controls. [S8](SOURCES.md#s8)
- **`TestClient` still works** on 0.165.2; with httpx 0.28 it prints a `StarletteDeprecationWarning` recommending `httpx2` (observed while running the examples, not a functional failure).

## Patch plan

1. **Pin the target and the runtime.** Set `fastapi==0.165.2` and require Python `>=3.11`; verify the interpreter before rollout. Risk: low, except deployments still on 3.10 (blocker, not a warning). [S3](SOURCES.md#s3)
2. **Add a body-limit layer.** Choose an app default, raise it only on upload routes, and keep the edge-proxy limit as the outer bound. Test 413 and confirm the handler does not run. Risk: medium — clients that never handled 413 need a retry/error path. [S8](SOURCES.md#s8)
3. **Add form limits to every public form endpoint.** Start from the defaults and tighten `max_fields`/`max_part_size` where the form is intentionally small; return a clear 400 body to clients. Risk: medium — legitimate large forms will start failing. [S8](SOURCES.md#s8)
4. **Bound the expensive dependency, not the endpoint.** Apply `max_concurrency` where the resource is created, using one shared `Depends()` alias; size it to the real pool, leaving headroom for other users. Risk: medium — undersizing adds queueing latency and multi-resource requests can deadlock if acquired out of order. [S9](SOURCES.md#s9)
5. **Audit before the upgrade.** Search for `**extra` kwargs, `router.routes` indexing, and boolean `Form` fields without defaults. Risk: high if skipped; each is a runtime break, not a warning. [S2](SOURCES.md#s2)

## Not applied

No existing pack or document was modified. This folder is a new briefing; applying the patch plan above is a separate request.
