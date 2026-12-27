---
id: gee-2017-paradox-weak-ties
type: source-note
title: "The paradox of weak ties in 55 countries"
authors: ["Gee, Laura", "Jones, Jason Jeffrey", "Fariss, Christopher J.", "Burke, Moira", "Fowler, James H."]
year: 2017
venue: "Journal of Economic Behavior & Organization, 133, 362-372"
doi_or_url: 10.1016/j.jebo.2016.12.004
verified: true
verified_via: https://api.openalex.org/works?search=The%20paradox%20of%20weak%20ties%20in%2055%20countries&per-page=2
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: gee-facebook-jobs
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the kim-2023 sentence now states the two questions that review raises; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full fresh review. OpenAlex records and abstracts opened for this paper, kim-2023-weak-ties-review and rajkumar-2022-weak-ties-causal: authors, volume 133, pages, nearly 17 million ties, 55 countries, every finding and the kim-2023 sentence match; shared group with gee-2017-strong-ties-job-finding confirmed from the author lists; deps line matches a grep. Fixed in place: the map line said inequality raises the value of strong ties; the abstract reports a cross-country correlation, so the line now says that.", verdict: minor}
---
## Thesis
Across many societies, more people end up working where a weak tie works, yet each strong tie is individually more likely to lead to a job. Weak ties win on count, not on strength.

## Method
Cross-country observational study using de-identified Facebook data. The abstract reports data on nearly 17 million social ties across 55 countries, analysed with one dataset and one method. The outcome is going to work at a friend's employer. Record and abstract opened on OpenAlex, which dates online publication to December 2016; the volume is 133.

## Key findings
- In every country studied, the chance of joining a given friend's employer rose with tie strength.
- More jobs still came via weak ties, because people have many more of them.
- How much extra a strong tie was worth varied a lot between countries.
- Strong ties mattered more where income inequality was higher.

## Replication and critique
No retraction (OpenAlex). Same team and same platform as [[gee-2017-strong-ties-job-finding]], so the two count as one line of evidence. The outcome is a proxy for help, and the data are correlational. [[rajkumar-2022-weak-ties-causal]] later found causal gains from moderately weak ties on LinkedIn. [[kim-2023-weak-ties-review]] asks whether weak ties are in fact bridges and whether enough information passes over them for bridging to pay off.

## What it changes in the map
It shows the per-tie advantage of strong ties is not a United States quirk. It also adds a boundary condition: a single strong tie is worth more in countries with more income inequality.

## Cards that depend on it
The paper tests [[granovetter-1973-weak-ties]]. As of 2026-12-26 these files cite the note: card [[clustering-and-weak-ties]]; claim [[weak-ties-carry-novel-opportunities]].
