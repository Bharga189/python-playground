# Sources — FastAPI

Network verified at **2026-12-08 10:31 +05:30 (05:01 UTC)** by live web searches, direct fetches of fastapi.tiangolo.com and github.com/fastapi/fastapi, and PyPI's JSON API.

| ID | Source | Publisher | Tier | Published | Updated | Accessed | Used for |
|---|---|---|---|---|---|---|---|
| <a id="s1"></a>S1 | [Release 0.165.2](https://github.com/fastapi/fastapi/releases/tag/0.165.2) | fastapi/fastapi (GitHub) | 1 | 2026-12-05 | — | 2026-12-08 | Latest version and date; OpenTelemetry fix; CSRF documentation note |
| <a id="s2"></a>S2 | [Release Notes](https://fastapi.tiangolo.com/release-notes/) | FastAPI docs | 1 | living doc | 2026-12-05 (latest entry) | 2026-12-08 | Dated entries 0.162.3–0.165.2; breaking changes 0.137.0, 0.155.0, 0.162.0 |
| <a id="s3"></a>S3 | [PyPI JSON API — fastapi](https://pypi.org/pypi/fastapi/json) | Python Package Index | 1 | 2026-12-05 (0.165.2 upload) | — | 2026-12-08 | Machine-readable latest version, upload timestamp, `Requires-Python: >=3.11` |
| <a id="s4"></a>S4 | [Release 0.165.1](https://github.com/fastapi/fastapi/releases/tag/0.165.1) | fastapi/fastapi (GitHub) | 1 | 2026-12-03 | — | 2026-12-08 | Swagger UI multiple-file-picker fix |
| <a id="s5"></a>S5 | [Release 0.165.0](https://github.com/fastapi/fastapi/releases/tag/0.165.0) | fastapi/fastapi (GitHub) | 1 | 2026-11-18 | — | 2026-12-08 | Form parsing limits |
| <a id="s6"></a>S6 | [Release 0.164.0](https://github.com/fastapi/fastapi/releases/tag/0.164.0) | fastapi/fastapi (GitHub) | 1 | 2026-11-18 | — | 2026-12-08 | Request body size limits |
| <a id="s7"></a>S7 | [Release 0.163.0](https://github.com/fastapi/fastapi/releases/tag/0.163.0) | fastapi/fastapi (GitHub) | 1 | 2026-11-14 | — | 2026-12-08 | `Depends(max_concurrency=...)` |
| <a id="s8"></a>S8 | [Request Body Limits](https://fastapi.tiangolo.com/advanced/request-body-limits/) | FastAPI docs | 1 | living doc | — | 2026-12-08 | `max_body_size` inheritance, 413 behavior, `form_limits` keys/defaults, 400 behavior |
| <a id="s9"></a>S9 | [Advanced Dependencies — Limit dependency concurrency](https://fastapi.tiangolo.com/advanced/advanced-dependencies/) | FastAPI docs | 1 | living doc | — | 2026-12-08 | `max_concurrency` semantics, sharing, yield/scope, per-process/event-loop scope |
| <a id="s10"></a>S10 | [PR #16781 — Add configurable request body size limits](https://github.com/fastapi/fastapi/pull/16781) | fastapi/fastapi (GitHub) | 1 | 2026-11-18 | — | 2026-12-08 | Merge date and scope of body-limit feature |
| <a id="s11"></a>S11 | [PR #16784 — Add configurable form parsing limits](https://github.com/fastapi/fastapi/pull/16784) | fastapi/fastapi (GitHub) | 1 | 2026-11-18 | — | 2026-12-08 | Merge date and scope of form-limit feature |
| <a id="s12"></a>S12 | [PR #16746 — Add dependency concurrency limits](https://github.com/fastapi/fastapi/pull/16746) | fastapi/fastapi (GitHub) | 1 | 2026-11-14 | — | 2026-12-08 | Merge date and scope of `max_concurrency` |
| <a id="s13"></a>S13 | [Release 0.162.6](https://github.com/fastapi/fastapi/releases/tag/0.162.6) | fastapi/fastapi (GitHub) | 1 | 2026-11-13 | — | 2026-12-08 | Python 3.10 support dropped |
| <a id="s14"></a>S14 | [Release 0.162.7](https://github.com/fastapi/fastapi/releases/tag/0.162.7) | fastapi/fastapi (GitHub) | 1 | 2026-11-13 | — | 2026-12-08 | Async yield dependency cleanup on cancellation |

## Conflicts and gaps

- **PyPI HTML page vs JSON API.** The rendered `pypi.org/project/fastapi/` page showed `0.165.0` (Nov 18) as latest, while the JSON API, GitHub release, and FastAPI release notes all showed `0.165.2` (Dec 5). The JSON API reports version `0.165.2` with wheel and sdist uploads at `2026-12-05T12:53:14Z`. Treated the JSON API and GitHub as authoritative; the HTML page was a stale render at access time.
- **Docs are living pages.** `fastapi.tiangolo.com` pages carry no publication date. They were used for behavior, not as evidence of when a change shipped; the dated release notes carry the dates.
- **No security advisory found in the 0.165.x notes.** This is a statement about the sources reviewed, not a guarantee that none exist.
- No claim in this package was left `UNVERIFIED`.

## Freshness notes

- Newest source: **2026-12-05** (0.165.2 release and PyPI upload).
- Oldest source used for a "latest" claim: **2026-11-10** (Python 3.15 support in 0.162.3, cited via S2).
- Covered window: **2026-11-10 → 2026-12-05**, plus breaking changes back to the installed baseline 0.135.2.
- All 14 sources are tier 1 (project releases, project docs, pull requests, package index).
