# Briefing templates

Replace every `<...>` and delete rows you cannot evidence. Dates are ISO. Keep `UNVERIFIED` labels where they apply.

## BRIEFING.md

```markdown
# <Topic> — briefing <YYYY-MM-DD>

- **Latest stable:** <version> (<YYYY-MM-DD>)
- **Window covered:** <YYYY-MM-DD> → <YYYY-MM-DD>
- **Baseline:** <pack path / version / "none">
- **Confidence:** high | medium | low — <one sentence why>
- **Network verified:** <YYYY-MM-DD HH:MM TZ>

## TL;DR

- <most consequential change, with version and date>
- <second>
- <third>
- <what the reader should do next>

## What changed

| Date | Version | Change | Impact | Source |
|---|---|---|---|---|
| <YYYY-MM-DD> | <x.y> | <feature / fix / removal> | <who is affected and how> | [<id>](<url>) |

## Why it matters

<Concrete impact on code, operations, cost, or risk. Two or three short paragraphs, no marketing.>

## Breaking changes and migrations

| Change | Who breaks | Smallest safe migration | Source |
|---|---|---|---|
| <removed default> | <callers of X> | <replace with Y; see examples/01> | [<id>](<url>) |

## Security and deprecations

| Item | Severity / status | Action | Deadline | Source |
|---|---|---|---|---|
| <CVE / deprecation> | <critical / EOL date> | <upgrade / patch> | <YYYY-MM-DD> | [<id>](<url>) |

## What did *not* change

- <common assumption that is still correct>
- <thing people expect to be new but is not>

## What to watch

- <announced, not shipped — label PREVIEW / ANNOUNCED / RUMOR>
```

## COMPARISON.md

```markdown
# <Topic> — existing vs latest

- **Baseline read:** <pack path / document> on <YYYY-MM-DD>
- **Compared against:** <version / state> as of <YYYY-MM-DD>
- **Verdict:** <up to date | needs minor updates | outdated | wrong>

## Claim-by-claim

| # | Existing claim (file:line) | Status | Latest fact | Evidence | Action |
|---|---|---|---|---|---|
| 1 | `<claim>` (`README.md:12`) | current | <still true> | [S1](<url>) | keep |
| 2 | `<claim>` (`examples/02.py:8`) | outdated | <new behavior> | [S2](<url>) | update |
| 3 | — | missing | <new capability> | [S3](<url>) | add |
| 4 | `<claim>` (`PROS_CONS.md:30`) | wrong | <correction> | [S4](<url>) | remove |

Status values: `current`, `outdated`, `wrong`, `missing`, `removed`.

## What still holds

- <correct material to leave untouched, with why>

## Patch plan

1. `<file>` — <change> — <reason> — risk: low | medium | high
2. `<file>` — <change> — <reason> — risk: <...>

## Not applied

<State that the baseline was not modified, or list the files changed if the user asked for it.>
```

## SCENARIOS.md

```markdown
# <Topic> — real-time usage scenarios

## Scenario 1 — <name>

- **Situation:** <who has this problem, in one or two sentences>
- **Before (baseline):** <how it works today, with the version>
- **After (latest):** <what the new behavior enables or fixes>
- **When to adopt:** <concrete condition>
- **When not to:** <cost, incompatibility, or immaturity>
- **Tradeoffs:** <migration effort, performance, lock-in, operational load>
- **Example:** [`examples/01_<name>.<ext>`](examples/01_<name>.<ext>)
- **Verification:** `<exact command>` → `<observed output, trimmed>`

## Old vs new

| Dimension | Baseline | Latest | Evidence |
|---|---|---|---|
| <latency / API / default / support> | <value> | <value> | [<id>](<url>) |

## Migration sketch

```<language>
<smallest diff that moves a real caller from baseline to latest>
```
```

## SOURCES.md

```markdown
# Sources — <Topic>

Network verified at <YYYY-MM-DD HH:MM TZ> by a live search and at least one page fetch.

| ID | Source | Publisher | Tier | Published | Updated | Accessed | Used for |
|---|---|---|---|---|---|---|---|
| S1 | [<title>](<url>) | <org> | 1 | <YYYY-MM-DD> | <YYYY-MM-DD> | <YYYY-MM-DD> | <version, API> |
| S2 | [<title>](<url>) | <org> | 2 | <YYYY-MM-DD> | — | <YYYY-MM-DD> | <context> |

## Conflicts and gaps

- <source A says X, source B says Y; which was used and why>
- <claim that could not be verified>

## Freshness notes

- Newest source: <YYYY-MM-DD>
- Oldest source used for a "latest" claim: <YYYY-MM-DD>
- Pages with no visible date: <list> (treated as undated, not new)
```
