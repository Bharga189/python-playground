# Architecture: python-workspace

## What it is

A documentation-and-examples workspace rather than an application. Its executable content is 77 Python files: 68 learning scripts, 6 briefing demonstrations, and 3 repo tools (a scanner, a link checker, and a combined check). Everything else is Markdown that tells an agent or a human what to produce, how to produce it, and how to check it. There is no package manifest, build step, server, or test runner.

The repo plays three roles:

| Role | Definition | Output |
|---|---|---|
| Agent definitions | `.agents/skills/*/SKILL.md` | Instructions an agent loads by name |
| Learning packs | `learn/<topic>/` | Three-level curriculum with runnable examples |
| Research briefings | `briefings/<topic>/<date>/` | Dated, sourced state-of-the-art reports |
| Maps (this folder) | `maps/<repo>/<date>/` | Animated architecture plus measured docs |

## Layers

| Layer | Where | Responsibility | Size |
|---|---|---|---|
| Agent definitions | `.agents/skills/` | 3 skills: `topic-learning`, `topic-briefing`, `repo-animation`; each has `SKILL.md`, references, and (for this one) a script | 7 files, 1,300 lines |
| Learning packs | `learn/` | `python-strings`, `python-asyncio`, and `python-functions-classes`, each with basic / advanced / real-time levels, exercises, solutions, runbook, diagrams | 98 files, 5,022 lines |
| Research briefings | `briefings/` | `python` and `fastapi`, dated 2026-12-08, with briefing, comparison, scenarios, sources, examples | 15 files, 1,096 lines |
| Root index | `README.md` | Navigation for all three content areas: quick-start table, skill/pack/briefing indexes, conventions | 1 file, 87 lines |
| Repo checks | `scripts/` | `check_links.py`: relative Markdown links and anchors; `check.py`: links, inventory, drift, `--update`, and `--dry-run` preview | 2 files, 575 lines |
| CI | `.github/workflows/` | `check.yml`: runs `python scripts/check.py` on every push (Ubuntu, Python 3.12) | 1 file, 22 lines |
| Host tooling | `.github/modernize/.runtime/` | Runtime hook scripts (`guardModernizeDelegation.mjs`, telemetry senders). Not part of the packs; skipped by the scanner | not analyzed |
| Generated map | `maps/python-workspace/2026-12-08/` | This animation and its docs | excluded from the scan |

Dependency direction is one-way: skills produce packs, briefings, and maps. No pack imports another pack, and there is no shared library code between the `learn/` scripts — each file runs standalone.

## Flows

### 1. Request to skill to workspace

1. A request names a task, not a file — for example "build a learning pack for asyncio" or "what changed in FastAPI".
2. The skill frontmatter supplies the trigger: `name` and a `description` that lists when to use it (`.agents/skills/topic-learning/SKILL.md`, `.agents/skills/topic-briefing/SKILL.md`, `.agents/skills/repo-animation/SKILL.md`).
3. The skill's numbered sections run in order. All three share the same shape: intake, gather evidence, create a dated folder, write, verify, report.
4. Output goes to a dated slug folder: `learn/<topic-slug>/`, `briefings/<topic-slug>/<YYYY-MM-DD>/`, or `maps/<repo-slug>/<YYYY-MM-DD>/`.
5. Nothing is published; a folder is the deliverable.

Failure mode: the skill contract depends on the host reading the file and on the agent following it. No code enforces the steps.

### 2. Learning pack usage

1. Pick a pack from `learn/<topic>/README.md`; it declares prerequisites and a time estimate per level.
2. Run a numbered example directly: `python learn/python-strings/01-basic/examples/01_literals_and_indexing.py`.
3. Examples print ASCII-safe output so a Windows code page (cp1252) does not fail; the Markdown keeps real Unicode.
4. Diagrams are browser files: `learn/python-strings/diagrams/encode-decode.html`, `learn/python-asyncio/diagrams/await-flow.html`, and `learn/python-functions-classes/diagrams/method-call-flow.html`, each with a `.mmd` source beside it.
5. Exercises are in `exercises/README.md`; worked answers are in `solutions/`.

All three packs require Python 3.11+ and were tested on 3.14.3 on Windows. The strings pack documents default-encoding behavior; the asyncio pack documents `TaskGroup`, `asyncio.timeout`, and `except*`; the functions/classes pack documents binding, properties, the MRO, and dataclasses.

### 3. Briefing production

1. `topic-briefing` verifies the network, then gathers tier-1 sources with dates.
2. `BRIEFING.md` states what changed; `COMPARISON.md` scores an existing baseline claim by claim; `SCENARIOS.md` records before/after usage; `SOURCES.md` holds the dated source table.
3. Each example under `briefings/<topic>/<date>/examples/` demonstrates one changed behavior and is run, with the command and output recorded in `SCENARIOS.md`.
4. The FastAPI package pins its dependency set in `requirements.txt`; the Python package uses the standard library.

### 4. Repository mapping (this folder)

1. `.agents/skills/repo-animation/scripts/scan_repo.py` walks the repo, skipping vendored and generated directories, and records counts, areas, entry points, skills, and largest files.
2. The JSON lands in `data/inventory.json`.
3. `ARCHITECTURE.md` and `INVENTORY.md` are written from that snapshot plus files actually read.
4. `index.html` draws the documented workflow; every node names a real path or a measured count.

## Entry points

| Start | Command | What happens |
|---|---|---|
| Learn strings | `python learn/python-strings/01-basic/examples/01_literals_and_indexing.py` | Prints an ASCII-safe walkthrough of indexing and slicing |
| Learn asyncio | `python learn/python-asyncio/01-basic/examples/01_hello_coroutine.py` | Runs a first coroutine on the event loop |
| Learn functions/classes | `python learn/python-functions-classes/01-basic/examples/01_functions.py` | Defines and calls functions, then passes them as values |
| Read a pack map | open `learn/python-asyncio/README.md` | Level table, prerequisites, run commands |
| See a flow | open `learn/python-strings/diagrams/encode-decode.html` | Self-contained animated `str` ↔ `bytes` diagram |
| Read latest research | open `briefings/python/2026-12-08/BRIEFING.md` | Dated findings with sources in `SOURCES.md` |
| Measure the repo | `python .agents/skills/repo-animation/scripts/scan_repo.py . --markdown` | JSON or Markdown inventory |
| Validate docs | `python scripts/check.py` | 42 files, 271 relative links, 132 anchors, a fresh inventory, and drift checks; exits 1 on any breakage |
| Links only | `python scripts/check_links.py` | Same link check with `--json` support for scripting |
| Refresh numbers | `python scripts/check.py --update` | Rewrites inventory tables, snapshot timestamp, and `data/inventory.json` from a scan |
| Preview refresh | `python scripts/check.py --update --dry-run` | Prints a unified diff of the table changes and writes nothing |

## Conventions

- **Skill files** open with YAML frontmatter (`name`, `description`) and continue with numbered sections ending in a verification checklist and an output layout.
- **Dated output**: every produced package is `<kind>/<slug>/<YYYY-MM-DD>/`; briefings also carry the date inside `BRIEFING.md` and `SOURCES.md`.
- **Examples** are numbered (`01_`, `02_`), runnable top to bottom, standard library only, and never read relative data files.
- **Console output is ASCII-safe** in `learn/`; Markdown uses real Unicode characters.
- **Diagrams** are paired: a Mermaid `.mmd` source plus a self-contained `.html` animation with pause control and reduced-motion fallback.
- **Documents** are structured for skimming: tables before prose, each claim tied to a path or a source.

## How to extend

- **Add a learning pack**: follow `.agents/skills/topic-learning/SKILL.md`; create `learn/<topic-slug>/` with `01-basic`, `02-advanced`, `03-real-time-usage`, `PROS_CONS.md`, `README.md`, and `diagrams/`.
- **Add a briefing**: follow `.agents/skills/topic-briefing/SKILL.md`; output to `briefings/<topic-slug>/<YYYY-MM-DD>/` with all four documents and runnable examples.
- **Add a skill**: create `.agents/skills/<skill-name>/SKILL.md` with `name` matching the folder; put reusable snippets in `references/` and standard-library helpers in `scripts/`.
- **Re-map the repo**: rerun the two `scan_repo.py` commands in this folder's README, then update the counts and the scene descriptions that changed.
- **Add an example to a pack**: name it `NN_topic.py` in the matching `examples/` folder, keep it standalone, and mention it in that level's README.

## Gaps and risks observed

- **Automation is limited to checks, not execution.** `scripts/check.py` covers links, anchors, a fresh inventory, and drift in `INVENTORY.md`, and CI runs it on every push, but there is no test runner; examples and the skills' own claims are verified by hand, and prose outside the inventory tables is found to be stale only by re-reading.
- **No manifest.** No `pyproject.toml`, `requirements.txt`, or `Makefile` at the root, so setup and supported Python versions are stated in prose per pack.
- **Vendored artifacts inside the tree.** `.venv/`, `briefings/fastapi/2026-12-08/venv/`, and two `__pycache__/` folders are present; the scanner skips them, but they inflate the raw directory listing.
- **Hand-maintained duplication.** The three diagram HTML files are independent copies of one pattern; a change to the interaction model must be repeated in each, and new diagrams start from a template rather than shared code.
- **No history or ownership metadata.** This checkout has no `.git` directory and the tree contains no license or author file.
- **No test coverage of the skills themselves.** The skills are prompts; only their scripts and the pack examples are executable.
