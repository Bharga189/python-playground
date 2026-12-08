# Sources — Python 3.15

Network verified at **2026-12-08 11:02 +05:30 (05:32 UTC)** by live web searches and direct fetches of python.org, docs.python.org, and peps.python.org.

| ID | Source | Publisher | Tier | Published | Updated | Accessed | Used for |
|---|---|---|---|---|---|---|---|
| <a id="s1"></a>S1 | [Python 3.15.2](https://www.python.org/downloads/release/python-3152/) | Python Software Foundation | 1 | 2026-10-25 | — | 2026-12-08 | Latest 3.15 patch, release date, security content (CVE-2026-115557, CVE-2026-114583, gh-160300) |
| <a id="s2"></a>S2 | [What's New in Python 3.15](https://docs.python.org/3.15/whatsnew/3.15.html) | Python docs (3.15.2) | 1 | living doc (3.15 released 2026-10-09) | 3.15.2 | 2026-12-08 | PEP 686 behavior, `encoding="locale"`, opt-out flags, `EncodingWarning` guidance, removal/deprecation review |
| <a id="s3"></a>S3 | [PEP 686 — Make UTF-8 mode default](https://peps.python.org/pep-0686/) | Python Steering Council / PEP author | 1 | 2022-03-18 (created); Final | 2026-01-19 | 2026-12-08 | Specification, affected I/O surfaces, backward-compatibility guidance, `locale.getencoding()` |
| <a id="s4"></a>S4 | [Python 3.15.0](https://www.python.org/downloads/release/python-3150/) | Python Software Foundation | 1 | 2026-10-09 | — | 2026-12-08 | Initial 3.15 release date and headline features, including PEP 686 |

## Conflicts and gaps

- **3.15.2 supersedes 3.15.0.** The 3.15.0 page itself says it has been superseded by 3.15.2; this briefing treats **3.15.2** as the latest stable release. [S1](SOURCES.md#s1), [S4](SOURCES.md#s4)
- **3.15.1 was not separately reviewed.** It is referenced only as the release that 3.15.2 follows; no 3.15.1-specific claim is made.
- **Docs are living pages.** `docs.python.org/3.15/` carries no per-page publication date; release dates come from S1/S4. Behavior claims come from S2/S3.
- **The baseline is local, not published.** The 3.14.3 cp1252 behavior is a measurement of this Windows machine, not a claim that every 3.14 install uses cp1252. PEP 686 says the old default was platform-dependent. [S3](SOURCES.md#s3)
- No claim in this package was left `UNVERIFIED`.

## Freshness notes

- Newest source: **2026-10-25** (3.15.2 release).
- Release window covered: **2026-10-09 → 2026-10-25**.
- Oldest source used for a behavior claim: **PEP 686**, Final, last modified 2026-01-19; the behavior it specifies shipped on 2026-10-09.
- All four sources are tier 1 (python.org, official docs, final PEP).
