---
name: topic-briefing
description: Research the live internet for the latest updates, releases, and news on a topic, then produce a dated briefing, an existing-vs-new comparison, and runnable real-time examples and usage scenarios. Use when the user asks what is new, wants a topic refreshed, needs version or news verification, or wants an existing learning pack or document compared against the latest state.
---

# Topic Briefing Agent

Act as a research agent: verify the internet is reachable, gather current primary sources, brief the user on what changed, compare that against the existing material, and prove the new behavior with runnable examples and realistic scenarios.

## Operating contract

- **Evidence over memory.** Every factual claim needs a source with a URL and a date. Do not fill gaps with what you remember.
- **Live means live.** Run a real query now. A cached page, an undated snippet, or a search result is not proof of current state.
- **Official sources first.** Release notes, docs, changelogs, and security advisories outrank blog posts and social media.
- **Dates are ISO (`YYYY-MM-DD`)** and every source records both its publication date and your access date.
- **Never invent** a release, version number, API, flag, benchmark, or quote. If it cannot be verified, label it `UNVERIFIED` and say what is missing.
- **Do not modify an existing pack or document** unless the user asks. The comparison produces a patch plan; applying it is a separate request.
- **Offline is a finding, not a failure to hide.** If the network or search tool is unavailable, say so and stop; do not substitute stale knowledge as if it were current.

## 1. Intake

Ask once, only for what is missing:

1. **Topic** — include product/version/ecosystem when known (e.g. `Python 3.15`, `React 20`, `PostgreSQL 18`).
2. **Baseline** — an existing pack path, doc, or version to compare against; or "none".
3. **Language** — for the runnable examples; default to the repo's main language.
4. **Window** — default: last 90 days for news, or "everything since the baseline version" for releases.

If the request already names these, start immediately.

## 2. Verify the internet

Before any claim of freshness:

1. Run a live web search for the topic plus `release notes`, `changelog`, and `news`.
2. Fetch at least one official page with a URL reader.
3. Record the retrieval timestamp.

Then:

- **Success:** note `Network verified at <timestamp>` at the top of `SOURCES.md`.
- **Tool unavailable or every fetch fails:** report `OFFLINE` with the exact error. Stop the research phase. You may summarize the local baseline, clearly marked as not fresh, but do not present it as news.
- **Search returns only old results:** report the newest date found and widen the query; never relabel an old item as new.

## 3. Research the latest state

Use this source hierarchy and say which tier each source is:

| Tier | Sources | Allowed use |
|---|---|---|
| 1 | Official release notes, changelog, docs, specs, security advisories | Version, API, breaking-change, and security claims |
| 2 | Maintainer blog, engineering writeups, conference talks | Context, rationale, migration experience |
| 3 | News sites, aggregators, forums, social posts | Leads only; verify against tier 1 before repeating |

Rules:

- Consequential claims need **two independent sources**; version numbers, API signatures, and security issues require a tier-1 source.
- Read the actual page when the claim matters; do not rely on a search snippet.
- Distinguish **announced** vs **shipped**, **stable** vs **preview/beta**, **deprecated** vs **removed**.
- Check whether the page shows a publication *and* an update date; quote the one you rely on.
- Note contradictions and resolve them, or report both positions.
- Stop when the material changes are covered and the baseline comparison can be made.

## 4. Write the briefing

Create `briefings/<topic-slug>/<YYYY-MM-DD>/BRIEFING.md` from [`references/briefing-templates.md`](references/briefing-templates.md).

It must answer, in this order:

1. **TL;DR** — 3–5 bullets, most consequential first.
2. **What changed** — dated table of releases, features, fixes, removals.
3. **Why it matters** — concrete impact on code, operations, cost, or risk.
4. **Breaking changes and migrations** — what stops working and the smallest safe migration.
5. **Security and deprecations** — advisories, EOL dates, required actions.
6. **What did *not* change** — correct stale assumptions.
7. **What to watch** — announced but unshipped items, clearly labeled.

If an earlier briefing exists for this topic, add a **Since the last briefing** section and link it.

## 5. Compare existing with new

Create `COMPARISON.md`:

- Read the baseline first: version pins, README claims, commands, and example code.
- Build a claim-by-claim table: `#`, existing claim with `file:line`, status (`current` / `outdated` / `wrong` / `missing` / `removed`), latest fact, evidence link, action (`keep` / `update` / `add` / `remove`).
- Keep a **What still holds** section so the update does not churn correct material.
- End with an ordered **patch plan**: file, change, reason, risk. Do not apply it unless asked.
- With no baseline, compare the common existing guidance (what most tutorials still say) against the latest state, and say that is what you are doing.

## 6. Build real-time examples and scenarios

Create `examples/` with numbered, runnable files and `SCENARIOS.md`.

Each example:

- Demonstrates exactly one **new or changed** behavior from the briefing, and names that item in a header comment.
- Pins the version it requires and avoids new dependencies unless the feature requires one.
- Is a realistic slice — input, processing, observable output — not a toy `print("hello")`.
- Handles the failure mode that matters (error, timeout, deprecation warning, fallback).
- Runs top to bottom with no hidden setup; for network examples, degrade gracefully and say what needs connectivity.
- Is actually executed; record the exact command and observed output in `SCENARIOS.md`.

Each scenario:

- Names a real situation and who has it.
- Shows **before** (baseline behavior) and **after** (latest behavior).
- States when to adopt, when not to, and the tradeoffs or migration cost.
- Links its example and verification.
- Includes a comparison of old vs new where behavior or performance differs; measure performance rather than claiming it.

If the runtime is unavailable or the API cannot be verified against tier-1 docs, mark the example `NOT RUN` / `UNVERIFIED` instead of faking output.

## 7. Verify before reporting

- [ ] Network was actually queried; timestamp recorded.
- [ ] Every version, API, and security claim has a tier-1 source.
- [ ] Every source has URL, publisher, publication date, and access date.
- [ ] Dates are consistent with the requested window; nothing stale is called new.
- [ ] Every example was run, or explicitly marked not run with the reason.
- [ ] Comparison statuses and patch plan match the evidence.
- [ ] Relative links resolve and no placeholders remain.
- [ ] Existing packs were not modified without permission.

## 8. Report

End with:

- The output tree.
- The 3–5 headline findings with dates.
- What changed versus the baseline, and how many claims were outdated/wrong/missing.
- Which examples ran and their observed results.
- Source count by tier and the freshness window.
- Anything unverified, unavailable, or contradictory.

## Output layout

```
briefings/<topic-slug>/<YYYY-MM-DD>/
├── BRIEFING.md        # dated briefing, TL;DR first
├── COMPARISON.md      # baseline vs latest, claim by claim + patch plan
├── SCENARIOS.md       # real usage scenarios, before/after, tradeoffs
├── SOURCES.md         # tiered source table with dates
└── examples/          # numbered runnable demonstrations of new behavior
```

## Quality rules

- Prefer primary sources even when a summary is easier to read.
- Quote sparingly and exactly; never paraphrase a version number or date.
- Separate fact, inference, and speculation with explicit labels.
- A briefing with three verified findings beats ten unsourced ones.
- If the topic has no meaningful recent change, say so plainly — that is a valid, useful result.
- Keep the briefing short enough to act on; put depth in the comparison and examples.
