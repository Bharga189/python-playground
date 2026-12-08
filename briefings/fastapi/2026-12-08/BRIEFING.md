# FastAPI — briefing 2026-12-08

- **Latest stable:** 0.165.2 (2026-12-05) — [S1](SOURCES.md#s1), [S3](SOURCES.md#s3)
- **Window covered:** 2026-11-10 → 2026-12-05 (breaking changes also checked back to the installed baseline 0.135.2)
- **Baseline:** no FastAPI pack in this repo; installed runtime is **0.135.2** on Python 3.14.3
- **Confidence:** high — versions, dates, and API behavior come from the project's own releases, docs, and package metadata
- **Network verified:** 2026-12-08 10:31 +05:30 (05:01 UTC)

## TL;DR

- **0.165.2 is a small patch** (2026-12-05): an OpenTelemetry 1.46 logging fix and a documentation warning about CSRF with Pydantic's `Json` type. Nothing in the runtime API changed in this patch. [S1](SOURCES.md#s1)
- **The material changes are the three opt-in controls from 0.163–0.165:** `Depends(max_concurrency=...)`, `max_body_size`, and `form_limits`. All are per-app/router/route configurable, and none changes an existing default. [S7](SOURCES.md#s7), [S6](SOURCES.md#s6), [S5](SOURCES.md#s5)
- **Request bodies can now be capped in-process:** exceeding `max_body_size` stops the read and returns **413** before the handler runs; form parser overages return **400**. [S8](SOURCES.md#s8)
- **FastAPI 0.162.6 dropped Python 3.10.** 0.165.2 declares `Requires-Python: >=3.11`. [S13](SOURCES.md#s13), [S3](SOURCES.md#s3)
- **The installed 0.135.2 is 30 minor versions behind** and lacks all three features. Upgrading also crosses breaking changes to `**extra`, `router.routes`, and omitted boolean form fields. [S2](SOURCES.md#s2)

## What changed

| Date | Version | Change | Impact | Source |
|---|---|---|---|---|
| 2026-11-10 | 0.162.3 | Python 3.15 support; locked Pydantic 2.14.3 | New interpreter target; no code change for 3.14 users | [S2](SOURCES.md#s2) |
| 2026-11-11 | 0.162.5 | Fix synchronous dependency cleanup on cancellation | Long requests that disconnect no longer skip cleanup | [S2](SOURCES.md#s2) |
| 2026-11-13 | 0.162.6 | **Drop Python 3.10** | Installs refuse Python 3.10 from this version on | [S13](SOURCES.md#s13) |
| 2026-11-13 | 0.162.7 | Fix async yield dependency cleanup on cancellation | Streaming clients that disconnect run the exit code | [S14](SOURCES.md#s14) |
| 2026-11-14 | 0.163.0 | `Depends(max_concurrency=...)` | Bound concurrent dependency calls without a worker-thread cost | [S7](SOURCES.md#s7) |
| 2026-11-18 | 0.164.0 | `max_body_size` on app, router, route, and `include_router()` | In-process 413 for oversized bodies, per-route overrides | [S6](SOURCES.md#s6) |
| 2026-11-18 | 0.165.0 | `form_limits` (`max_fields`, `max_files`, `max_part_size`) | Parser-level 400 instead of parsing unbounded forms | [S5](SOURCES.md#s5) |
| 2026-12-03 | 0.165.1 | Fix multiple file upload pickers in Swagger UI | Docs UI only; no runtime API change | [S4](SOURCES.md#s4) |
| 2026-12-05 | 0.165.2 | Fix OpenTelemetry 1.46 logging; document CSRF risk with Pydantic `Json` | Observability compatibility; documentation-only security note | [S1](SOURCES.md#s1) |

Also notable, not a runtime feature: release pages point to an official FastAPI skill for coding agents, installed with `uvx library-skills`. [S1](SOURCES.md#s1)

## Why it matters

**Body limits move a security control into the framework.** Before 0.164, the usual answer was an edge-proxy limit or custom middleware, and the app still parsed whatever reached it. `max_body_size` counts the bytes FastAPI reads, including chunked bodies without `Content-Length`, and applies the app limit, router limit, route limit, or `include_router()` default by inheritance. A read past the limit stops and returns 413 if the response has not started. Upload endpoints can raise the cap while the rest of the app keeps a small one. [S8](SOURCES.md#s8)

**Form limits defend the parser, not just the endpoint.** `form_limits` passes `max_fields` (default 1,000), `max_files` (default 1,000), and `max_part_size` (default 1 MiB per text field) to Starlette whenever a `Form`, `File`, or `UploadFile` parameter is parsed, including in dependencies. Overages return 400. Each key inherits independently, so a single route can tighten only the limit it needs. [S8](SOURCES.md#s8)

**Concurrency limits replace hand-rolled semaphores for the common case.** `Depends(..., max_concurrency=N)` queues calls beyond N; waiting does not occupy a worker thread. A `yield` dependency holds its slot until its exit code runs, and `scope="request"` — the default — runs that after the streaming response is sent, which is what a long-lived SSE handler needs. The limit belongs to the `Depends()` object, not the function, and is per event loop and per worker process. [S9](SOURCES.md#s9)

**The runtime floor moved.** If any deployment image is still on Python 3.10, 0.162.6+ will not install; 0.165.2 requires 3.11 or newer. [S13](SOURCES.md#s13), [S3](SOURCES.md#s3)

## Breaking changes and migrations

These matter because the local baseline is 0.135.2, which predates all of them.

| Change | Who breaks | Smallest safe migration | Source |
|---|---|---|---|
| Python 3.10 support dropped (0.162.6, 2026-11-13) | Images and CI on 3.10 | Move the runtime to 3.11+ before pinning 0.165.2 | [S13](SOURCES.md#s13) |
| `**extra` removed from `Path`, `Query`, `Header`, `Cookie`, `Body`, `Form`, `File` (0.155.0) | Code passing unknown keyword args to parameter functions | Replace `Query(custom="v")` with `Query(json_schema_extra={"custom": "v"})`; unknown kwargs now raise `TypeError` | [S2](SOURCES.md#s2) |
| `router.routes` is a tree, not a flat `APIRoute` list (0.137.0) | Code that indexes or assumes every entry is an `APIRoute` | Audit traversal code; entries can be intermediate router objects | [S2](SOURCES.md#s2) |
| Omitted boolean form fields no longer infer `False` (0.162.0) | HTML forms relying on the old implicit default | Declare the intended default, e.g. `enabled: Annotated[bool, Form()] = False`; otherwise expect a missing-field error | [S2](SOURCES.md#s2) |

## Security and deprecations

- No CVE or security advisory appears in the 0.165.0–0.165.2 release notes reviewed. That is scoped to those notes, not a claim about the project's advisory database. [S1](SOURCES.md#s1), [S4](SOURCES.md#s4), [S5](SOURCES.md#s5), [S6](SOURCES.md#s6)
- 0.165.2 adds documentation for **CSRF risks when using Pydantic's `Json` type**; this is a docs change, not a code fix. Treat it as a review prompt for endpoints that accept serialized JSON blobs from browsers. [S1](SOURCES.md#s1)
- Python 3.10 is no longer installable from 0.162.6 onward, so it also stops receiving FastAPI fixes through normal upgrades. [S13](SOURCES.md#s13)
- 0.165.2 restores OpenTelemetry 1.46 logging compatibility — an operational fix for telemetry pipelines, not a security change. [S1](SOURCES.md#s1)

## What did *not* change

- **No default body cap.** `max_body_size` defaults to `None`, meaning unlimited; positive values are bytes, and `0` allows only an empty body. [S8](SOURCES.md#s8)
- **Form defaults are unchanged:** 1,000 fields, 1,000 files, 1 MiB per text field. Setting `form_limits` only overrides what you name. [S8](SOURCES.md#s8)
- **No default concurrency cap.** `max_concurrency` defaults to `None`. [S9](SOURCES.md#s9)
- **JSON validation still returns 422.** The 400 responses are parser-limit failures for forms, a separate path from Pydantic validation. [S8](SOURCES.md#s8)
- **Form limits do not apply to JSON bodies.** They are passed when parsing `Form`, `File`, or `UploadFile`. [S8](SOURCES.md#s8)
- **Upgrading alone imposes no new limits.** All three controls are opt-in. [S8](SOURCES.md#s8), [S9](SOURCES.md#s9)

## What to watch

- No announced-but-unshipped feature was verified in the sources reviewed. The 0.165 line is maintenance plus the three shipped controls.
- The official agent skill is shipped (documented on release pages and docs), so it is not something to wait for; it only affects how coding agents read version-specific guidance. [S1](SOURCES.md#s1)

## Provenance of the examples

All three examples were executed on 2026-12-08 against exactly `fastapi==0.165.2`, `uvicorn==0.42.0`, `httpx==0.28.1`, and `python-multipart==0.0.34`. Commands and observed output are in [SCENARIOS.md](SCENARIOS.md#verification-log); the comparison with the installed baseline is in [COMPARISON.md](COMPARISON.md).
