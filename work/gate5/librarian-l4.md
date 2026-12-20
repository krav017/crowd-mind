---
id: librarian-l4
type: note
title: Librarian L4 brief, sweep g3 note fixes (2026-12-20)
status: draft
author_agent: orchestrator
reviewer_agent:
last_checked: 2026-12-20
---

# Brief: librarian L4

Today is 2026-12-20. Repo /home/user/crowd-mind. Do not run git. Work in your own uniquely named scratch subdirectory under /tmp/claude-0/s/111493159849/scratchpad/.

SCOPE FREEZE (owner decision 2026-12-20): NO NEW LIBRARY NOTES. Do not create Enríquez 2024, Oswald 2025, Xiang 2026, Anadu 2023 or Falkenberg 2024, or any other new note. Only extend or correct notes that already exist.

Sweep g3 (`work/gate5/sweep-r6-g3.md`) read the open full texts behind seven hypothesis files and asked for these note fixes. Read the report's section for each, then open the full text yourself (the report gives URLs) and write from what you read, not from the report:

- `mlakar-2026-consistent-minorities-tipping`: rewrite from the full text (design, counts, both outcome definitions, data location; drop "did not test the roughly 25% share"); check `independence_group` (shares the Ye 2021 platform; group `groningen-social-diffusion`).
- `centola-2018-tipping-points` (bench): add the counts and pages (194 subjects, 10 groups of 20 to 30, five trials, as the report says, if you confirm them); set `verified_via` to the repository copy you opened as well.
- `liu-2026-terra-luna-run`: rewrite from the version of record; clock times with figure and page; the replication package as opened.
- `cornelli-2023-crypto-shocks-retail-losses`: read the PDF; fix Method and Key findings (two data sources, what each measures, daily grain, bitcoin balances, not app use and not the stressed token).
- `demirel-pegg-2018-gezi-escalation`: rewrite from the manuscript; event count, the two phases, the 211 and 75 figures with page numbers and the unit as printed, the single-newspaper limit; backlash under chemical agents and decline under arrests as the paper states it.
- `gruning-2026-nextdoor-filtering`: re-read from the arXiv HTML; add the viewed-toxicity result and the OSF deposit; the two unreported outcomes.
- `ireland-2026-science-versus-scientists-trust`: add Table S22 (seven country-level moderators, outcome definition); drop "reports none of them"; say whether the supplementary archive is deposited and what it holds, as opened.
- `kishi-2020-acled-summer-demonstrations`: add the 54%, 5% and 65-event figures and the Oregon figures as printed, with locations.

Rules (CLAUDE.md): every number from an opened page, with a locator; own words (no run of 7+ words shared with the source; at most one quote under 15 words); PDFs: count characters per page, read near-empty pages by eye, search with line breaks removed, then with spaces and hyphens removed. Never solve bot challenges, spoof user-agents or request web-archive copies; generic client name. If a text will not open, say so and change nothing you cannot read.

For each note you change: set `status: draft`, `reviewer_agent:` empty, `last_checked: 2026-12-20`, and add a frontmatter block `librarian_fix_l4:` {date, agent, answers (which g3 finding), opened (URLs, HTTP status, pages read), changes, not_confirmed, wording_check}. No duplicate YAML keys (check with a strict loader). Then grep the slug across frontier/, map/, ledger/, cases/, applications/, exams/, mind/ and list every citing sentence your change makes stale, with file:line and the needed fix. Do NOT edit those files.

Run `python3 tools/build_index.py` and `python3 tools/validate.py` at the end (0 errors).

## Return
Per note: what you opened, what changed, what you could not confirm. Then the stale citing sentences (file:line, fix). Then anything you could not open.
