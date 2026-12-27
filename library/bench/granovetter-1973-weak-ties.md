---
id: granovetter-1973-weak-ties
type: source-note
title: "The Strength of Weak Ties"
authors: ["Granovetter, Mark S."]
year: 1973
venue: "American Journal of Sociology, 78(6), 1360-1380"
doi_or_url: 10.1086/225469
verified: true
verified_via: https://api.openalex.org/works/doi:10.1086/225469
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: theory
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
    - "added to Replication and critique: Park, Blumenstock and Macy 2018 on strong long-range ties"
  redteam:
    - "2026-12-13 red-team re-audit: minor; the Park 2018 mention said no source note existed, but the note exists; replaced with a wikilink"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the abstract of another library source; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Acquaintances matter more than their low intimacy suggests. Close friends tend to know the same people, so their circles overlap. Weak ties overlap less, so they are the links that connect separate groups and carry information and opportunity between them.

## Method
Theoretical argument in network sociology. The abstract states the core premise: the stronger the tie between two people, the more their friendship networks overlap. The paper then traces what follows for diffusion, job mobility and community organisation. The abstract reports no sample or statistics. The job-finding survey often attributed to this paper was not read on the opened record, so it is not described here. Record and abstract opened on OpenAlex.

## Key findings
- Network overlap rises with tie strength.
- Weak ties therefore do the bridging work between groups.
- Models built only on strong ties describe small closed groups and miss links between groups.
- No effect sizes are given in the abstract.

## Replication and critique
No retraction (OpenAlex). The idea has been tested at scale, with mixed results. [[rajkumar-2022-weak-ties-causal]] gives experimental support but finds an inverted U, not a straight line. [[gee-2017-strong-ties-job-finding]] and [[gee-2017-paradox-weak-ties]] find that weak ties win only because there are more of them; one strong tie helps more than one weak tie. [[aral-2011-diversity-bandwidth]] shows bridging ties can deliver less novelty because little flows through them. [[kim-2023-weak-ties-review]] questions whether weak ties are in fact bridges. Added by the skeptic: [[park-2018-long-range-ties]] (abstract opened at https://api.openalex.org/works/doi:10.1126/science.aau9735) studied 11 population-scale networks; they covered 56 million users of Twitter and 58 million subscribers to mobile phones. Long-range ties were nearly as strong as ties inside a small circle of friends. That challenges the premise that bridges are weak.

## What it changes in the map
This is the origin of the weak-tie claim, and it is theory, not proof. The map should cite it for the mechanism and cite later work for the evidence and the limits.

## Cards that depend on it
Weak ties and bridging. Network structure and information flow. Diffusion across groups, see also [[granovetter-1978-threshold]] and [[centola-2007-complex-contagions]].
