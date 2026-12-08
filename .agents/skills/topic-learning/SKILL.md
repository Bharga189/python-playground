---
name: topic-learning
description: Build a complete, runnable learning pack for any topic after asking for the programming language and topic name, split into basic, advanced, and real-time usage folders, with pros/cons and animated flow diagrams when the topic has connections to show. Use when the user wants to learn a new topic or asks for a tutorial, curriculum, study pack, or deep dive.
---

# Topic Learning Pack

Build one self-contained learning pack for one topic in one programming language. Every pack has three levels — basic, advanced, real-time usage — plus a pros/cons analysis, plus flow diagrams when the topic involves connections or sequences.

## 1. Ask for language and topic first

Ask both in a single message, nothing else:

> To build your learning pack I need:
> 1. **Language** — which programming language should the examples use? (e.g. Python, TypeScript, Go, Java, C#; default: this repo's main language)
> 2. **Topic** — what do you want to learn? Add a version when it matters (e.g. `FastAPI 0.115`, `PostgreSQL 17 indexes`, `Rust async`).
>
> Optional: your current level and time budget.

- If the user already supplied a value, skip that question.
- If the client supports `ask_user`, ask both in one call: language as choices, topic typed into the free-text answer.
- Wait for both answers. Do not create folders, files, or example code before then.

## 2. Pin down scope

- Record the exact version/edition in the pack's root README; behavior that depends on a version must name it.
- Verify version-specific APIs and defaults against official docs or a web search. Never invent an API, flag, or output.
- Choose one primary approach for the examples; mention alternatives in `PROS_CONS.md` instead of duplicating every example.
- Match the repo's conventions for naming and formatting when a repo exists.

## 3. Create the three folder sets

Create under `learn/<topic-slug>/` (slug: lowercase, hyphenated). If the user names a different root, use theirs.

```
learn/<topic-slug>/
├── README.md                  # map of the pack: order, prerequisites, commands, time estimates
├── PROS_CONS.md
├── 01-basic/
│   ├── README.md
│   ├── examples/
│   ├── exercises/
│   └── solutions/
├── 02-advanced/
│   ├── README.md
│   ├── examples/
│   ├── exercises/
│   └── solutions/
├── 03-real-time-usage/
│   ├── README.md
│   ├── examples/
│   └── runbook.md
└── diagrams/
    ├── <flow-name>.mmd
    └── <flow-name>.html
```

Use the chosen language's file extension for examples (`.py`, `.ts`, `.go`, ...). Every example file must be runnable top to bottom and teach exactly one idea.

### Level 1 — `01-basic/`

- Setup and installation for the chosen language and topic version.
- Core vocabulary and the mental model, defined before first use.
- The smallest working example, then 5–7 numbered examples that each add one concept.
- 3–5 exercises with full solutions.
- A self-check checklist ("you can explain/do ...").
- No advanced concept appears without a forward pointer to level 2.

### Level 2 — `02-advanced/`

- Internals and how the topic actually works under the hood.
- Performance characteristics, limits, and measurement (show how to measure, not just claims).
- Edge cases, failure modes, and debugging techniques.
- 4–6 examples covering patterns, concurrency, and non-obvious behavior.
- 3–5 exercises with solutions.

### Level 3 — `03-real-time-usage/`

"Real-time" means production / real-world usage, including live and streaming behavior when the topic has it. Cover:

- One end-to-end scenario assembled from the earlier levels.
- Error handling, retries, timeouts, and graceful degradation.
- Observability: logs, metrics, and what to watch.
- Configuration and secrets handling.
- Load, latency, and scaling considerations with concrete numbers.
- Deployment notes and a short runbook (symptoms → checks → fixes).
- 2–4 runnable examples or reproducible demos.

If the topic has no live/real-time dimension, say so in that level's README and use production usage only. Never fake a real-time demo.

### Root `README.md`

Learning order, prerequisites, copy-paste commands per level, estimated time per level, and links to the diagrams and each level README.

## 4. Write `PROS_CONS.md`

- **The topic itself:** table of advantages and disadvantages with a "why it matters" and "cost/caveat" column.
- **Options within the topic:** compare the main approaches or alternatives in one table, criteria as columns.
- **When to use / when not to use**, stated as concrete conditions.
- **Costs:** learning curve, ecosystem maturity, performance overhead, operational burden, lock-in.
- Cite the version or config where a tradeoff depends on it. Be specific; no marketing language.

## 5. Add diagrams, animated when motion helps

Include diagrams when the topic has any of: request/data flow, lifecycle or state machine, protocol handshake, concurrency/event flow, or components that connect.

- Skip diagrams for purely syntactic topics and say so in the root README instead of inventing connections.
- **Static structure:** Mermaid `.mmd` saved in `diagrams/` and embedded in the relevant README (`flowchart`, `sequenceDiagram`, `stateDiagram-v2`).
- **Animated flows:** a self-contained `.html` per flow, no CDN and no runtime dependency. It must have labeled nodes and edges, a legend, numbered steps matching the text, a pause control, an accessible `<title>`/`<desc>`, and a `prefers-reduced-motion` fallback.
- Every node and edge must correspond to behavior explained in the pack. Delete edges you cannot explain.
- Start from `references/diagram-templates.md` and replace all placeholders.
- Link each diagram from the README section it illustrates.

## 6. Verify before reporting

- Run at least the basic example with the language's runtime and capture the exact command and output.
- Run one advanced example when it is cheap to do so.
- Check that every file linked from a README exists and that the numbered examples are in order.
- For HTML/Mermaid, confirm the files exist and are self-contained; do not claim they were visually checked unless you actually opened them.
- If the runtime is unavailable, report the example as not run instead of guessing.
- Fix failures at the cause; never stub output or weaken an example to make it pass.

## 7. Report

End with: the folder tree, one line per level on what it teaches, the command to start, where the diagrams live, and anything that could not be verified.

## Quality rules

- No TODOs, placeholders, or invented API calls in the final pack.
- Teach by running code, not by dumping documentation.
- One topic per pack unless the user explicitly asks for more.
- Do not add third-party dependencies the topic does not require.
- Always produce all three levels; the three-folder structure is the point of this skill.
