# Diagram Templates

Copy, replace placeholders, and delete anything the topic does not actually do.

## Mermaid — request/data flow

```mermaid
flowchart LR
  A["Client"] -->|"request"| B["API gateway"]
  B --> C{"Authorized?"}
  C -->|"yes"| D["Service"]
  C -->|"no"| E["401 response"]
  D -->|"query"| F[("Database")]
  F -->|"rows"| D
  D -->|"response"| A
```

Use when components and their connections are the point. Keep edge labels to one or two words.

## Mermaid — sequence

```mermaid
sequenceDiagram
  autonumber
  participant C as Client
  participant S as Server
  participant D as Database
  C->>S: request
  S->>D: query
  D-->>S: rows
  S-->>C: response
```

Use when order and round-trips matter. `->>` is a call, `-->>` is a return.

## Mermaid — state machine

```mermaid
stateDiagram-v2
  [*] --> Idle
  Idle --> Running: start()
  Running --> Idle: stop()
  Running --> Failed: error
  Failed --> Idle: reset()
```

Use for lifecycles and retry/connection states.

## Animated HTML flow

Self-contained: inline CSS, no CDN, no external fonts or scripts. Dashed connectors animate in the direction of travel; the pause button freezes them; reduced-motion users get a static diagram. Replace labels, coordinates, and the numbered steps together so they stay consistent.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{{TOPIC}} — {{FLOW_NAME}}</title>
  <style>
    :root {
      --bg: #0b1220; --panel: #111a2b; --fg: #e6edf7; --muted: #93a4bd;
      --node: #16233a; --edge: #4b6280; --accent: #38bdf8; --ok: #34d399;
    }
    @media (prefers-color-scheme: light) {
      :root {
        --bg: #f6f8fc; --panel: #ffffff; --fg: #0f172a; --muted: #55657c;
        --node: #eef3fa; --edge: #94a8c0; --accent: #0284c7; --ok: #059669;
      }
    }
    * { box-sizing: border-box; }
    body {
      margin: 0; min-height: 100vh; display: grid; place-items: center;
      background: var(--bg); color: var(--fg);
      font: 14px/1.55 system-ui, -apple-system, "Segoe UI", sans-serif;
    }
    .panel {
      width: min(960px, 94vw); background: var(--panel); padding: 20px 20px 16px;
      border: 1px solid var(--edge); border-radius: 14px;
    }
    h1 { font-size: 18px; margin: 0 0 4px; }
    .sub { margin: 0 0 14px; color: var(--muted); }
    svg { width: 100%; height: auto; display: block; }
    .node rect { fill: var(--node); stroke: var(--edge); stroke-width: 1.5; rx: 10; }
    .node text { fill: var(--fg); font-size: 14px; font-weight: 600; text-anchor: middle; }
    .node .detail { fill: var(--muted); font-size: 11px; font-weight: 400; }
    .badge circle { fill: var(--accent); }
    .badge text { fill: #04121f; font-size: 11px; font-weight: 700; text-anchor: middle; }
    .edge { stroke: var(--edge); stroke-width: 2; fill: none; }
    .edge.flow {
      stroke: var(--accent); stroke-dasharray: 7 7;
      animation: dash 1.1s linear infinite;
    }
    .edge.flow.return { stroke: var(--ok); }
    .edge-label { fill: var(--muted); font-size: 11px; text-anchor: middle; }
    @keyframes dash { to { stroke-dashoffset: -14; } }
    svg.paused .flow { animation-play-state: paused; }
    .controls {
      display: flex; gap: 10px; align-items: center; flex-wrap: wrap; margin-top: 12px;
    }
    button {
      background: var(--accent); color: #04121f; border: 0; border-radius: 8px;
      padding: 7px 14px; font-weight: 700; cursor: pointer;
    }
    .legend { display: flex; gap: 14px; color: var(--muted); font-size: 12px; margin-left: auto; }
    .swatch { display: inline-block; width: 18px; height: 2px; vertical-align: middle; margin-right: 5px; }
    .swatch.request { background: var(--accent); }
    .swatch.response { background: var(--ok); }
    ol.steps { margin: 14px 0 0; padding-left: 22px; color: var(--muted); }
    ol.steps b { color: var(--fg); }
    @media (prefers-reduced-motion: reduce) {
      .edge.flow { animation: none; stroke-dasharray: none; }
    }
  </style>
</head>
<body>
  <main class="panel">
    <h1>{{FLOW_NAME}}</h1>
    <p class="sub">{{TOPIC}} — one sentence describing what this flow shows.</p>

    <svg id="flow" viewBox="0 0 920 310" role="img" aria-labelledby="flow-title flow-desc">
      <title id="flow-title">{{FLOW_NAME}}</title>
      <desc id="flow-desc">Animated request flow from client to database and back. The same steps are listed below the diagram.</desc>

      <defs>
        <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5"
                markerWidth="7" markerHeight="7" orient="auto-start-reverse">
          <path d="M0 0 L10 5 L0 10 z" fill="var(--edge)"></path>
        </marker>
        <marker id="arrow-ok" viewBox="0 0 10 10" refX="9" refY="5"
                markerWidth="7" markerHeight="7" orient="auto-start-reverse">
          <path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"></path>
        </marker>
      </defs>

      <!-- Connections: start point -> end point. class "flow" animates direction. -->
      <g id="edges">
        <path class="edge flow" d="M170 160 H245" marker-end="url(#arrow)"></path>
        <path class="edge flow" d="M385 160 H460" marker-end="url(#arrow)"></path>
        <path class="edge flow" d="M600 160 H675" marker-end="url(#arrow)"></path>
        <path class="edge flow return" d="M745 200 V265 H100 V200" marker-end="url(#arrow-ok)"></path>
        <text class="edge-label" x="207" y="150">request</text>
        <text class="edge-label" x="422" y="150">call</text>
        <text class="edge-label" x="637" y="150">query</text>
        <text class="edge-label" x="422" y="256">response</text>
      </g>

      <!-- Components -->
      <g class="node">
        <rect x="30" y="120" width="140" height="80"></rect>
        <text x="100" y="153">{{NODE_1}}</text>
        <text class="detail" x="100" y="173">{{NODE_1_DETAIL}}</text>
      </g>
      <g class="node">
        <rect x="245" y="120" width="140" height="80"></rect>
        <text x="315" y="153">{{NODE_2}}</text>
        <text class="detail" x="315" y="173">{{NODE_2_DETAIL}}</text>
      </g>
      <g class="node">
        <rect x="460" y="120" width="140" height="80"></rect>
        <text x="530" y="153">{{NODE_3}}</text>
        <text class="detail" x="530" y="173">{{NODE_3_DETAIL}}</text>
      </g>
      <g class="node">
        <rect x="675" y="120" width="140" height="80"></rect>
        <text x="745" y="153">{{NODE_4}}</text>
        <text class="detail" x="745" y="173">{{NODE_4_DETAIL}}</text>
      </g>

      <!-- Step badges, keep in sync with the ordered list -->
      <g class="badge"><circle cx="156" cy="134" r="11"></circle><text x="156" y="138">1</text></g>
      <g class="badge"><circle cx="371" cy="134" r="11"></circle><text x="371" y="138">2</text></g>
      <g class="badge"><circle cx="586" cy="134" r="11"></circle><text x="586" y="138">3</text></g>
      <g class="badge"><circle cx="801" cy="134" r="11"></circle><text x="801" y="138">4</text></g>
    </svg>

    <div class="controls">
      <button id="toggle" type="button" aria-pressed="false">Pause animation</button>
      <div class="legend">
        <span><i class="swatch request"></i>request path</span>
        <span><i class="swatch response"></i>response path</span>
      </div>
    </div>

    <ol class="steps">
      <li><b>{{NODE_1}}</b> sends the request.</li>
      <li><b>{{NODE_2}}</b> validates it.</li>
      <li><b>{{NODE_3}}</b> queries <b>{{NODE_4}}</b>.</li>
      <li>The response travels back to the client.</li>
    </ol>
  </main>

  <script>
    const svg = document.getElementById('flow');
    const toggle = document.getElementById('toggle');
    toggle.addEventListener('click', () => {
      const paused = svg.classList.toggle('paused');
      toggle.textContent = paused ? 'Resume animation' : 'Pause animation';
      toggle.setAttribute('aria-pressed', String(paused));
    });
  </script>
</body>
</html>
```

Alignment notes: node rects are 140 wide with centers 100/315/530/745; forward edges run at `y=160` between rect boundaries (170→245, 385→460, 600→675). If you change labels, update the `<desc>` and the ordered steps; if you change coordinates, move the badges and edge labels with them. Add one `<path>` per connection and one `<g class="node">` per component.
