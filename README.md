# Python workspace

Agent skills, runnable Python learning packs, dated research briefings, and repository maps. No application, build step, or root manifest: each folder is a self-contained deliverable, and the examples use the standard library.

## Start here

| I want to… | Go to | First command |
|---|---|---|
| Learn Python strings | [`learn/python-strings/`](learn/python-strings/README.md) | `python learn/python-strings/01-basic/examples/01_literals_and_indexing.py` |
| Learn asyncio | [`learn/python-asyncio/`](learn/python-asyncio/README.md) | `python learn/python-asyncio/01-basic/examples/01_hello_coroutine.py` |
| Learn functions, methods, and classes | [`learn/python-functions-classes/`](learn/python-functions-classes/README.md) | `python learn/python-functions-classes/01-basic/examples/01_functions.py` |
| See what changed in Python 3.15 | [`briefings/python/2026-12-08/`](briefings/python/2026-12-08/BRIEFING.md) | open `BRIEFING.md` |
| See what changed in FastAPI | [`briefings/fastapi/2026-12-08/`](briefings/fastapi/2026-12-08/BRIEFING.md) | open `BRIEFING.md` |
| Understand this repo visually | [`maps/python-workspace/2026-12-08/`](maps/python-workspace/2026-12-08/README.md) | open `index.html` |
| Build something new | [`.agents/skills/`](.agents/skills/) | read the matching `SKILL.md` |

Python 3.11 or newer is required for the packs. Nothing needs installing except the FastAPI briefing demo, which has its own [`requirements.txt`](briefings/fastapi/2026-12-08/requirements.txt).

## Layout

```
.agents/skills/     # agent instructions (the "programs" of this repo)
learn/              # three-level learning packs
briefings/          # dated, sourced research packages
maps/               # animated repository maps with documentation
scripts/            # repo-wide checks
```

## Agent skills

Skills are Markdown instruction sets. The host loads one by name from `.agents/skills/<name>/SKILL.md`; there is nothing to install or run.

| Skill | Use it when | Produces |
|---|---|---|
| [`topic-learning`](.agents/skills/topic-learning/SKILL.md) | You want a curriculum for a topic in a language | `learn/<topic-slug>/` with basic, advanced, and real-time levels, exercises, solutions, and diagrams |
| [`topic-briefing`](.agents/skills/topic-briefing/SKILL.md) | You want the latest releases, news, or a baseline-vs-latest comparison | `briefings/<topic-slug>/<YYYY-MM-DD>/` with briefing, comparison, scenarios, tiered sources, and runnable examples |
| [`repo-animation`](.agents/skills/repo-animation/SKILL.md) | You want a repo explained visually or turned into onboarding docs | `maps/<repo-slug>/<YYYY-MM-DD>/` with an animated self-contained map, architecture, and measured inventory |

`repo-animation` also ships a standalone scanner: `python .agents/skills/repo-animation/scripts/scan_repo.py . --markdown`.

## Learning packs

All packs have the same shape: `01-basic`, `02-advanced`, `03-real-time-usage`, plus `PROS_CONS.md`, a self-check list, and a runbook in the production level. All examples are numbered, runnable top to bottom, and stdlib-only. Tested on Python 3.14.3 (Windows).

| Pack | Basic | Advanced | Real-time | Time | Diagram |
|---|---|---|---|---|---|
| [Python strings](learn/python-strings/README.md) | 6 examples, 4 solutions | Unicode model, encode/decode, normalization, performance, regex (6 examples, 3 solutions) | Log ingestion, search keys, throughput, emoji-safe truncation (4 examples) | 7–10 h | [`encode-decode.html`](learn/python-strings/diagrams/encode-decode.html) |
| [Python asyncio](learn/python-asyncio/README.md) | Coroutines, `gather`, tasks, timeouts, async generators, queues (6 examples, 4 solutions) | Bounded and structured concurrency, blocking traps, async context managers, cancellation (5 examples, 3 solutions) | Resilient client, streaming backpressure, graceful shutdown (3 examples) | 7–10 h | [`await-flow.html`](learn/python-asyncio/diagrams/await-flow.html) |
| [Python functions, methods, and classes](learn/python-functions-classes/README.md) | `def`, parameters, scope and mutation, methods vs. functions, classes, composition (6 examples, 4 solutions) | Properties, data-model methods, MRO and `super()`, dataclasses/slots, closures and decorators, context managers, measured cost (7 examples, 4 solutions) | Pricing with value objects, retrying methods, plugin registry and event bus, runbook (3 examples) | 7–10 h | [`method-call-flow.html`](learn/python-functions-classes/diagrams/method-call-flow.html) |

Each diagram has a Mermaid `.mmd` source beside it. The packs print ASCII-safe values so they work on Windows code pages; the strings briefing covers the Python 3.15 default-encoding change.

## Briefings

Dated packages that answer "what changed", with claim-by-claim comparisons and executed examples.

| Topic | Date | Latest covered | Headline finding |
|---|---|---|---|
| [Python](briefings/python/2026-12-08/BRIEFING.md) | 2026-12-08 | 3.15.2 (2026-10-25) | PEP 686 makes UTF-8 the default for files, stdio, and pipes; `str` itself is unchanged, and all 23 pack scripts still pass |
| [FastAPI](briefings/fastapi/2026-12-08/BRIEFING.md) | 2026-12-08 | 0.165.2 (2026-12-05) | Opt-in `Depends(max_concurrency=...)`, `max_body_size`, and `form_limits`; 0.162.6 dropped Python 3.10 |

Each package contains `BRIEFING.md`, `COMPARISON.md`, `SCENARIOS.md`, `SOURCES.md`, and runnable `examples/`. Network checks and access dates are recorded in `SOURCES.md`.

## Repository maps

[`maps/python-workspace/2026-12-08/`](maps/python-workspace/2026-12-08/README.md) — a self-contained animated map of this repo (6 steps, no CDN), plus `ARCHITECTURE.md`, measured `INVENTORY.md` (124 files, 8,102 text lines), and the raw `data/inventory.json`.

## Checks

```bash
python scripts/check.py                      # verify
python scripts/check.py --update             # refresh documented inventory tables from a scan
python scripts/check.py --update --dry-run   # print the table diff, write nothing
```

Runs the Markdown link/anchor check and the repository inventory in one pass, and exits non-zero when a relative link or anchor breaks, or when a documented inventory in `maps/*/*/INVENTORY.md` drifts from a fresh scan. `--update` rewrites those tables, the snapshot timestamp, and `data/inventory.json`, then verifies. The individual tools are [`scripts/check_links.py`](scripts/check_links.py) and [`scan_repo.py`](.agents/skills/repo-animation/scripts/scan_repo.py). The same command runs in CI on every push: [`.github/workflows/check.yml`](.github/workflows/check.yml).

## Conventions

- Dated output: produced packages live at `<kind>/<slug>/<YYYY-MM-DD>/`.
- Every claim in a briefing has a source URL and dates; every node in a map is a real path.
- Examples are standalone, numbered, and print ASCII-safe output on Windows.
- Verification is recorded in each package. CI runs `python scripts/check.py` on every push; the examples themselves are still verified by hand.

## Adding to the workspace

Create `learn/<topic-slug>/`, `briefings/<topic-slug>/<date>/`, or `maps/<repo-slug>/<date>/` by following the matching skill in `.agents/skills/`. To add a new skill, create `.agents/skills/<skill-name>/SKILL.md` with a `name` field that matches its folder.
