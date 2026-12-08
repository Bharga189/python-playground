# python-workspace — animated repository map

A workspace of three agent skills, three three-level Python learning packs, and two dated research briefings. This folder is its map: one self-contained animation plus the documentation needed to navigate the repo without prior context.

Open [`index.html`](index.html) in a browser — double-click works, there is no server, build step, or dependency.

## Measured facts

Scanned **2026-12-08** with `scan_repo.py`, excluding `maps/` and vendored directories:

| Metric | Value |
|---|---|
| Files | 124 (all text) |
| Text lines | 8,102 |
| Bytes | 355,626 |
| Directories with files | 49 |
| Agent skills | 3 |
| Learning packs | 3 |
| Learning scripts | 68 Python files |
| Briefings | 2, dated 2026-12-08 |

## What the animation shows

| # | Step | Evidence |
|---|---|---|
| 1 | A request arrives in chat; nothing is installed | No manifest or build file at the repo root |
| 2 | A skill is matched by name | `.agents/skills/*/SKILL.md` frontmatter `name:` |
| 3 | That skill's workflow runs: intake → write → verify | Each `SKILL.md` section list |
| 4 | Output lands in a dated folder | `learn/<topic>/`, `briefings/<topic>/<date>/`, `maps/<repo>/<date>/` |
| 5 | Runnable Python examples are executed | 68 scripts under `learn/`, standard library only |
| 6 | Documentation and checks are recorded | Pack READMEs, `SCENARIOS.md`, `SOURCES.md`, this folder |

The animation is a diagram of the documented workflow, not a runtime trace. No example was executed to draw it.

## Read next

- [`ARCHITECTURE.md`](ARCHITECTURE.md) — layers, flows with file evidence, entry points, conventions, gaps.
- [`INVENTORY.md`](INVENTORY.md) — the measured tables and the scan command.
- [`data/inventory.json`](data/inventory.json) — raw scanner output behind every number.

## Regenerate

From the repository root:

```bash
python .agents/skills/repo-animation/scripts/scan_repo.py . --exclude-dir maps --markdown
python .agents/skills/repo-animation/scripts/scan_repo.py . --exclude-dir maps \
  --out maps/python-workspace/2026-12-08/data/inventory.json
```

Re-run both after a structural change, then regenerate the documented numbers in `INVENTORY.md` (and the snapshot) with:

```bash
python scripts/check.py --update
```

## What this map does not show

- **Runtime behavior.** The animation follows the documented workflow; no script output is traced.
- **Vendored or generated directories.** `.venv`, `briefings/fastapi/2026-12-08/venv`, and two `__pycache__` folders were skipped and are not counted.
- **History and ownership.** There is no `.git` directory in this workspace and no license or author metadata in the tree.
- **The host.** How the client loads a skill by name lives outside the repo; this map only shows the skill files.
- **Visual confirmation.** The page was parsed and checked for external references; it was not opened in a browser during this run.
