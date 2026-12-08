# Inventory: python-workspace

Snapshot: `2026-12-08T08:46:10Z` · source: [`data/inventory.json`](data/inventory.json) · produced by `scan_repo.py` before this folder's docs were written, with `maps/` excluded.

## Totals

| Metric | Value |
|---|---|
| Files | 124 (124 text) |
| Text lines | 8,102 |
| Bytes | 355,626 |
| Directories with files | 49 |

## By top-level area

| Area | Files | Lines | Share of lines |
|---|---|---|---|
| `learn/` | 98 | 5,022 | 62.0% |
| `briefings/` | 15 | 1,096 | 13.5% |
| `.agents/` | 7 | 1,300 | 16.0% |
| `scripts/` | 2 | 575 | 7.1% |
| `(root)` — `README.md` | 1 | 87 | 1.1% |
| `.github/` — CI workflow | 1 | 22 | 0.3% |

The content areas are independent: no script under `learn/` imports anything from `briefings/` or `.agents/`, and the root README only links to them.

## By extension

| Extension | Files | What they are |
|---|---|---|
| `.py` | 77 | 67 learning scripts, 6 briefing examples, 3 repo tools (scanner, link checker, combined check) |
| `.md` | 39 | 6 skill files, 8 briefing documents, 24 pack documents, 1 root README |
| `.html` | 3 | Self-contained animated diagrams |
| `.mmd` | 3 | Mermaid sources for those diagrams |
| `.yml` | 1 | `.github/workflows/check.yml` |
| `.txt` | 1 | `briefings/fastapi/2026-12-08/requirements.txt` |

## Largest text files

| File | Lines |
|---|---|
| `scripts/check.py` | 362 |
| `.agents/skills/repo-animation/references/map-templates.md` | 327 |
| `.agents/skills/repo-animation/scripts/scan_repo.py` | 232 |
| `scripts/check_links.py` | 213 |
| `.agents/skills/topic-learning/references/diagram-templates.md` | 206 |
| `briefings/fastapi/2026-12-08/examples/03_dependency_concurrency.py` | 174 |
| `.agents/skills/topic-briefing/SKILL.md` | 153 |
| `learn/python-asyncio/diagrams/await-flow.html` | 147 |
| `learn/python-functions-classes/diagrams/method-call-flow.html` | 147 |
| `learn/python-strings/diagrams/encode-decode.html` | 147 |

## Skills found

- `.agents/skills/repo-animation/SKILL.md`
- `.agents/skills/topic-briefing/SKILL.md`
- `.agents/skills/topic-learning/SKILL.md`

## Directories skipped by the scan

| Directory | Reason |
|---|---|
| `.venv/` | Local Python environment |
| `briefings/fastapi/2026-12-08/venv/` | Per-briefing Python environment |
| `learn/python-strings/02-advanced/examples/__pycache__/` | Compilation cache |
| `learn/python-strings/03-real-time-usage/examples/__pycache__/` | Compilation cache |
| `.github/modernize/.runtime/` | Host runtime hooks, not repository content |

## Reproduce

From the repository root:

```bash
python .agents/skills/repo-animation/scripts/scan_repo.py . --exclude-dir maps --markdown
python .agents/skills/repo-animation/scripts/scan_repo.py . --exclude-dir maps \
  --out maps/python-workspace/2026-12-08/data/inventory.json
```

The JSON contains the full per-file list (path, extension, bytes, line count) behind these tables.
