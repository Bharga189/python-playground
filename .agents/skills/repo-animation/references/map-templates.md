# Map Templates

Copy, replace placeholders, and delete anything the repo does not actually contain. Keep node titles and detail lines short enough to fit the boxes; keep the step list, badges, and edges in the same order.

## Animation template (single file, no dependencies)

Six nodes, two rows, serpentine wrap. Node 1 is the user/entry point, nodes 2–3 are the system's parts, nodes 4–6 are the output and verification path. Rename them to the repo's real layers and put measured facts in the detail line.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{REPO}} — repository map</title>
<style>
  :root {
    --bg: #0b1220; --panel: #101a2b; --fg: #e8eef8; --muted: #9db0c8;
    --line: #33465f; --node: #16233a; --accent: #38bdf8; --ok: #34d399;
  }
  @media (prefers-color-scheme: light) {
    :root {
      --bg: #f5f8fc; --panel: #ffffff; --fg: #0f172a; --muted: #55657c;
      --line: #b9c8da; --node: #eef3fa; --accent: #0369a1; --ok: #047857;
    }
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; padding: 28px 16px 40px; background: var(--bg); color: var(--fg);
    font: 15px/1.55 system-ui, -apple-system, "Segoe UI", sans-serif;
  }
  .wrap { max-width: 1000px; margin: 0 auto; }
  .eyebrow { margin: 0 0 6px; color: var(--accent); font-size: 12px; letter-spacing: .08em; text-transform: uppercase; }
  h1 { margin: 0 0 6px; font-size: 26px; line-height: 1.2; }
  .sub { margin: 0 0 18px; color: var(--muted); max-width: 70ch; }
  .stage { background: var(--panel); border: 1px solid var(--line); border-radius: 16px; padding: 12px; }
  svg { display: block; width: 100%; height: auto; }
  .node rect { fill: var(--node); stroke: var(--line); stroke-width: 1.5; }
  .node text { fill: var(--fg); font-size: 15px; font-weight: 600; text-anchor: middle; }
  .node .detail { fill: var(--muted); font-size: 11.5px; font-weight: 400; }
  .node { opacity: .62; transition: opacity .25s ease; }
  .node.active { opacity: 1; }
  .node.active rect { stroke: var(--accent); stroke-width: 2.5; }
  .badge circle { fill: var(--line); }
  .badge text { fill: var(--fg); font-size: 11px; font-weight: 700; text-anchor: middle; }
  .node.active .badge circle { fill: var(--accent); }
  .node.active .badge text { fill: var(--bg); }
  .edge { stroke: var(--line); stroke-width: 2; fill: none; }
  .edge.flowing { stroke: var(--accent); stroke-dasharray: 8 6; animation: dash .9s linear infinite; }
  .edge-label { fill: var(--muted); font-size: 11px; text-anchor: middle; }
  @keyframes dash { to { stroke-dashoffset: -14; } }
  ol.steps { list-style: none; display: flex; flex-wrap: wrap; gap: 8px; padding: 0; margin: 18px 0; }
  ol.steps button {
    background: var(--panel); color: var(--muted); border: 1px solid var(--line);
    border-radius: 999px; padding: 6px 12px; font: inherit; font-size: 12.5px; cursor: pointer;
  }
  ol.steps button[aria-current="step"] { border-color: var(--accent); color: var(--fg); }
  .controls { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; margin-top: 14px; }
  #pause {
    background: var(--accent); color: #04121f; border: 0; border-radius: 8px;
    padding: 8px 16px; font: inherit; font-weight: 700; cursor: pointer;
  }
  .hint { color: var(--muted); font-size: 12px; }
  .legend { display: flex; gap: 16px; flex-wrap: wrap; color: var(--muted); font-size: 12px; margin-top: 10px; }
  .legend b { color: var(--fg); font-weight: 600; }
  @media (prefers-reduced-motion: reduce) {
    .edge.flowing { animation: none; stroke-dasharray: none; }
    .node { transition: none; }
  }
</style>
</head>
<body>
<main class="wrap">
  <p class="eyebrow">{{REPO}}</p>
  <h1>{{TITLE}}</h1>
  <p class="sub">{{SUBTITLE — one sentence: what this map shows and what was measured.}}</p>

  <ol class="steps" id="steps">
    <li><button type="button" data-step="1">{{STEP_1}}</button></li>
    <li><button type="button" data-step="2">{{STEP_2}}</button></li>
    <li><button type="button" data-step="3">{{STEP_3}}</button></li>
    <li><button type="button" data-step="4">{{STEP_4}}</button></li>
    <li><button type="button" data-step="5">{{STEP_5}}</button></li>
    <li><button type="button" data-step="6">{{STEP_6}}</button></li>
  </ol>

  <div class="stage">
    <svg id="map" viewBox="0 0 1000 420" role="img" aria-labelledby="map-title map-desc">
      <title id="map-title">{{TITLE}}</title>
      <desc id="map-desc">{{DESC — describe the six steps in order and say the dashed edge shows the active step.}}</desc>
      <defs>
        <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
          <path d="M0 0 L10 5 L0 10 z" fill="context-stroke"></path>
        </marker>
      </defs>

      <g id="edges">
        <path class="edge" data-step="1" d="M240 104 H400" marker-end="url(#arrow)"></path>
        <path class="edge" data-step="2" d="M600 104 H760" marker-end="url(#arrow)"></path>
        <path class="edge" data-step="3" d="M860 154 V212 H140 V270" marker-end="url(#arrow)"></path>
        <path class="edge" data-step="4" d="M240 318 H400" marker-end="url(#arrow)"></path>
        <path class="edge" data-step="5" d="M600 318 H760" marker-end="url(#arrow)"></path>
        <text class="edge-label" x="320" y="94">{{EDGE_1_LABEL}}</text>
        <text class="edge-label" x="680" y="94">{{EDGE_2_LABEL}}</text>
        <text class="edge-label" x="500" y="204">{{EDGE_3_LABEL}}</text>
        <text class="edge-label" x="320" y="308">{{EDGE_4_LABEL}}</text>
        <text class="edge-label" x="680" y="308">{{EDGE_5_LABEL}}</text>
      </g>

      <g class="node" data-step="1">
        <rect x="40" y="60" width="200" height="88" rx="12"></rect>
        <text x="140" y="96">{{NODE_1}}</text>
        <text class="detail" x="140" y="118">{{DETAIL_1}}</text>
        <g class="badge"><circle cx="56" cy="76" r="11"></circle><text x="56" y="80">1</text></g>
      </g>
      <g class="node" data-step="2">
        <rect x="400" y="60" width="200" height="88" rx="12"></rect>
        <text x="500" y="96">{{NODE_2}}</text>
        <text class="detail" x="500" y="118">{{DETAIL_2}}</text>
        <g class="badge"><circle cx="416" cy="76" r="11"></circle><text x="416" y="80">2</text></g>
      </g>
      <g class="node" data-step="3">
        <rect x="760" y="60" width="200" height="88" rx="12"></rect>
        <text x="860" y="96">{{NODE_3}}</text>
        <text class="detail" x="860" y="118">{{DETAIL_3}}</text>
        <g class="badge"><circle cx="776" cy="76" r="11"></circle><text x="776" y="80">3</text></g>
      </g>
      <g class="node" data-step="4">
        <rect x="40" y="272" width="200" height="88" rx="12"></rect>
        <text x="140" y="308">{{NODE_4}}</text>
        <text class="detail" x="140" y="330">{{DETAIL_4}}</text>
        <g class="badge"><circle cx="56" cy="288" r="11"></circle><text x="56" y="292">4</text></g>
      </g>
      <g class="node" data-step="5">
        <rect x="400" y="272" width="200" height="88" rx="12"></rect>
        <text x="500" y="308">{{NODE_5}}</text>
        <text class="detail" x="500" y="330">{{DETAIL_5}}</text>
        <g class="badge"><circle cx="416" cy="288" r="11"></circle><text x="416" y="292">5</text></g>
      </g>
      <g class="node" data-step="6">
        <rect x="760" y="272" width="200" height="88" rx="12"></rect>
        <text x="860" y="308">{{NODE_6}}</text>
        <text class="detail" x="860" y="330">{{DETAIL_6}}</text>
        <g class="badge"><circle cx="776" cy="288" r="11"></circle><text x="776" y="292">6</text></g>
      </g>
    </svg>
  </div>

  <div class="controls">
    <button id="pause" type="button" aria-pressed="false">Pause</button>
    <span class="hint">Click a step to jump. The dashed edge is the step in progress.</span>
  </div>
  <div class="legend">
    <span><b>Steps</b> follow the numbers, not the geometry.</span>
    <span><b>Numbers</b> come from the scanner snapshot in <code>data/inventory.json</code>.</span>
  </div>
</main>

<script>
(function () {
  var nodes = Array.prototype.slice.call(document.querySelectorAll('.node'));
  var edges = Array.prototype.slice.call(document.querySelectorAll('.edge'));
  var buttons = Array.prototype.slice.call(document.querySelectorAll('#steps button'));
  var pause = document.getElementById('pause');
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var total = nodes.length;
  var current = 1;
  var timer = null;

  function show(step) {
    current = step;
    nodes.forEach(function (node) {
      node.classList.toggle('active', Number(node.dataset.step) === step);
    });
    edges.forEach(function (edge) {
      edge.classList.toggle('flowing', Number(edge.dataset.step) === step);
    });
    buttons.forEach(function (button) {
      button.setAttribute('aria-current', Number(button.dataset.step) === step ? 'step' : 'false');
    });
  }

  function stopTimer() {
    if (timer !== null) { clearInterval(timer); timer = null; }
  }

  function play() {
    stopTimer();
    if (reduced) { pause.textContent = 'Paused (reduced motion)'; return; }
    pause.textContent = 'Pause';
    pause.setAttribute('aria-pressed', 'false');
    timer = setInterval(function () { show(current % total + 1); }, 2200);
  }

  function halt() {
    stopTimer();
    pause.textContent = 'Play';
    pause.setAttribute('aria-pressed', 'true');
  }

  pause.addEventListener('click', function () {
    if (timer === null) { play(); } else { halt(); }
  });

  buttons.forEach(function (button) {
    button.addEventListener('click', function () {
      show(Number(button.dataset.step));
      halt();
    });
  });

  show(1);
  if (reduced) { halt(); pause.disabled = true; } else { play(); }
})();
</script>
</body>
</html>
```

Layout notes: node rects are 200×88 at x = 40 / 400 / 760, row 1 `y=60`, row 2 `y=272`; centers are 140/500/860. Straight edges run at `y=104` and `y=318` between box edges; the wrap edge leaves node 3 at `M860 154`, drops to `y=212`, runs left to `x=140`, and drops into node 4 at `y=270`. If you change the node count, move the badges, edge labels, and `total` together.

## Documentation skeletons

### README.md

```markdown
# {{REPO}} — animated repository map

{{One sentence: what the repo is.}} This workspace maps it: an animated, self-contained diagram plus the documentation needed to navigate it.

Open [`index.html`](index.html) in a browser (no server, no dependencies).

- Scanned: {{YYYY-MM-DD}} ({{N}} files, {{L}} text lines; `maps/` excluded)
- Repo slug: `{{slug}}`
- Snapshot: [`data/inventory.json`](data/inventory.json)

## What the animation shows

| # | Step | Evidence |
|---|---|---|
| 1 | {{...}} | `{{path}}` |
...

## Read next

- [`ARCHITECTURE.md`](ARCHITECTURE.md) — layers, flows, entry points, gaps.
- [`INVENTORY.md`](INVENTORY.md) — measured file and line counts.

## Regenerate

```bash
python .agents/skills/repo-animation/scripts/scan_repo.py . --exclude-dir maps \
  --out maps/{{slug}}/{{YYYY-MM-DD}}/data/inventory.json
```

## What this map does not show

- {{runtime behavior not exercised, scale limits, deployment, secrets, history}}
```

### ARCHITECTURE.md

```markdown
# Architecture: {{REPO}}

## What it is
{{2–4 sentences, grounded in README/manifest and the file mix.}}

## Layers
| Layer | Where | Responsibility |
|---|---|---|
| {{...}} | `{{path}}/` | {{...}} |

## Flows
### {{Flow name}}
1. {{Step}} — `{{path}}`
...
{{How it fails / what stops it, if known.}}

## Entry points
| Start | Command | What happens |
|---|---|---|

## Conventions
- {{Naming, folder shape, language, formatting rules that repeat.}}

## How to extend
- To add {{X}}: {{exact folder and file}}.

## Gaps and risks observed
- {{No root README, no tests, duplicated output, dead folders — observed only.}}
```

### INVENTORY.md

```markdown
# Inventory: {{REPO}}

Snapshot: {{YYYY-MM-DDTHH:MM:SSZ}} · source: [`data/inventory.json`](data/inventory.json)

| Metric | Value |
|---|---|
| Files | {{N}} |
| Text files | {{N}} |
| Text lines | {{N}} |
| Bytes | {{N}} |

## By area
| Area | Files | Lines |
|---|---|---|

## By extension
| Extension | Files |
|---|---|

## Largest text files
| File | Lines |
|---|---|

## Skipped
- `{{dir}}` — {{vendored/generated}}

## Reproduce
```bash
python .agents/skills/repo-animation/scripts/scan_repo.py . --exclude-dir maps --markdown
```
```
