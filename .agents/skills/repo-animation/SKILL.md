---
name: repo-animation
description: Understand a repository and turn it into a self-contained animated graphical map plus a detailed documentation workspace (architecture, measured inventory, how to navigate). Use when the user asks to visualize, animate, explain, or map an existing repo or codebase, wants onboarding material, or wants a repo diagram with documentation.
---

# Repo Animation Agent

Turn one repository into an animated, self-contained graphical map and a documentation workspace that explains what the repo is, how its parts connect, and how to work in it. The map is built from measurements and file paths, not from imagination.

## Operating contract

- **Read-only on the source.** Inspect and measure the repo; never edit, move, or "clean" its files. All output goes into a new workspace folder.
- **Every node is a real path.** A box in the map names a directory, file, or measured artifact. No decorative components.
- **Every edge is a real relationship.** An arrow must be backed by an import, a command, a config reference, or a documented workflow. If you cannot point to the evidence, delete the edge.
- **Numbers come from the scanner.** File counts, line counts, and sizes come from `scripts/scan_repo.py`; never estimate them.
- **No secrets, no vendored code.** Skip `.env*`, credentials, and dependency/cache directories (the scanner already skips them).
- **Self-contained animation.** One HTML file: inline CSS/JS, no CDN, no external fonts, works from `file://`.
- **Offline-safe.** No network needed to open the map. Use the web only if you must confirm what an unfamiliar dependency does, and cite it in the docs.
- **Mark the unverified.** If you cannot run the repo's checks or open the HTML, say exactly that. Do not claim visual confirmation you did not perform.

## 1. Intake

Ask once, only for what is missing:

1. **Repo** — path or "this repo" (default: current project root).
2. **Focus** — whole repo (default), one subsystem, or one runtime flow.
3. **Audience** — newcomer onboarding (default), maintainer, or stakeholder overview.
4. **Output root** — default `maps/`.

Do not ask if the request already answers these. Do not start writing files before the repo is scanned.

## 2. Understand before drawing

Run the scanner, then read the repo:

```bash
python .agents/skills/repo-animation/scripts/scan_repo.py . --markdown
python .agents/skills/repo-animation/scripts/scan_repo.py . --out <workspace>/data/inventory.json
```

Then establish, from files you actually opened:

- **What it is** — one sentence a newcomer would understand, from README/manifest and the file mix.
- **Proof it is what it claims** — which files carry the real work (largest files, entry points, skills, workflows).
- **Layers** — the 3–6 groups that explain the layout (e.g. agent definitions, workspaces, generated output, tooling).
- **Entry points** — how a human starts using it: commands, manifests, skill files, CI, docs index.
- **Flows** — the 2–4 sequences that actually happen (request → skill → output → verification). Each flow becomes a numbered scene.
- **Conventions** — naming, folder shape, language, formatting rules that repeat.
- **Gaps** — missing README, no tests, no build, duplicated outputs, dead folders. State them as findings, not fixes.

Record the evidence for each edge as `path` or `path:line` while reading, so the docs can cite it.

## 3. Create the workspace

```
maps/<repo-slug>/<YYYY-MM-DD>/
├── index.html          # animated map, self-contained, opens with a double-click
├── README.md           # entry point: what this is, how to open, scene index, regenerate command
├── ARCHITECTURE.md     # layers, flows, entry points, conventions, gaps, each with paths
├── INVENTORY.md        # measured tables from inventory.json
└── data/
    └── inventory.json  # scanner output backing every number
```

Slug: repo folder name, lowercase, hyphenated. If `maps/<slug>/<date>/` already exists, update it in place and note the revision in README rather than creating a sibling.

## 4. Build the animated map

Start from [`references/map-templates.md`](references/map-templates.md) and replace every placeholder.

Required properties:

- **Scene model.** One SVG per layer/flow or one SVG with 3–6 numbered steps that highlight in order. Step numbers in the SVG match the ordered list in the page and in README.
- **Real labels.** Node title = the thing (e.g. "Skill definitions"), detail line = the real path and measured count (e.g. `.agents/skills/ · 3 SKILL.md`).
- **Motion with meaning.** Only the active flow animates (dashed edges in travel direction, active node highlight). Nothing animates that does not describe a real sequence.
- **Controls.** Pause/resume button with `aria-pressed`, and a step control (click a step to jump). No autoplay loop without a pause.
- **Accessibility.** `<title>` and `<desc>`, visible labels (not color-only), `prefers-reduced-motion` disables animation and starts paused, readable contrast in both color schemes.
- **Portability.** No build step, no network, no external assets. Keep the file under ~60 KB.
- **Honesty.** Caption states what was measured, from which commit/date, and what is illustrative.

## 5. Write the documentation

- **README.md** — purpose in two sentences, how to open the map, scene list with what each shows, the measured headline numbers, the regenerate command, and a short "what this map does not show".
- **ARCHITECTURE.md** — the newcomer path: what the repo is, layer table (layer → folders → responsibility), one section per real flow with numbered steps and `path` evidence, entry points with exact commands, conventions, extension points ("to add a new X, do Y"), and gaps/risks you observed.
- **INVENTORY.md** — totals, files and lines per top-level area, extension table, largest files, skipped directories, and the scan timestamp. Include the exact command that reproduces it.
- Prefer tables over prose for anything countable; prefer paths over descriptions for anything locatable.
- Do not invent history, ownership, roadmap, or performance claims. If it is not in the repo, leave it out.

## 6. Verify before reporting

- [ ] Scanner rerun after the workspace was created; numbers in README/INVENTORY match `data/inventory.json`.
- [ ] Every path mentioned in ARCHITECTURE.md exists (check with a script or `ls`).
- [ ] `index.html` contains no `http://`, `https://`, `<link` to a CDN, or external `<script src>`.
- [ ] `index.html` parses as HTML and every numbered step in the page appears in the SVG badges.
- [ ] No placeholders (`{{`, `TODO`, `Lorem`) remain in any output file.
- [ ] The source repo is unchanged (`git status` when it is a git repo); only `maps/` was added.
- [ ] If you did not open the HTML in a browser, say so and list what a human should check.

## 7. Report

End with: the workspace tree, the headline measured facts, the scene list, the command to open the map, what you verified, and what remains unverified or out of scope.

## Quality rules

- An accurate map of five parts beats a beautiful map of twenty invented ones.
- If the repo is too large to map fully, map the top three layers and say what was omitted and why.
- If the repo has no runtime flow, animate the filesystem/navigation flow instead of faking a request cycle.
- Regenerating the map must be one command plus a scan; do not hand-maintain numbers.
- Keep the docs useful to someone who has never seen the repo and cannot ask you questions.
