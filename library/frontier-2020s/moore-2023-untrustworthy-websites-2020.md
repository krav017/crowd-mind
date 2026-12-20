---
id: moore-2023-untrustworthy-websites-2020
type: source-note
title: "Exposure to untrustworthy websites in the 2020 US election"
authors: ["Moore, Ryan C.", "Dahlke, Ross", "Hancock, Jeffrey T."]
year: 2023
venue: "Nature Human Behaviour, 7(7), 1096-1105"
doi_or_url: 10.1038/s41562-023-01564-2
verified: true
verified_via: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=37055575
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: replication
independence_group: moore-dahlke-hancock-yougov-pulse
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
    - "added to Replication and critique: preprint full text checked, no user-share concentration statistic found"
independence_review:
  date: 2026-12-14
  agent: skeptic
  change: "independence_group set to moore-dahlke-hancock-yougov-pulse; status unchanged"
  checks:
    - "Shared authors: PubMed PMID 37055575 and Crossref 10.1038/s41562-023-01564-2 list Moore, Dahlke and Hancock; Crossref 10.31234/osf.io/qtdmg_v1 lists Dahlke, Moore and Hancock for dahlke-2026-ai-untrustworthy-websites-2024."
    - "Shared panel: the open preprint (https://osf.io/6bgqh/download) says the 2020 data came from YouGov's Pulse plugin, the same source as 2016. dahlke-2026 (PDF https://osf.io/download/jnakm/, pp. 6, 25) uses YouGov Pulse in 2024 and reuses this paper's 2020 data as its comparison."
    - "Effect: the two notes count as one group for the solid rule. This note's independence from guess-2020-untrustworthy-websites (different team) is unchanged."
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
The 2016 picture of who visits untrustworthy websites held in 2020, with fewer people exposed and a smaller role for Facebook.

## Method
A repeat, for the 2020 election, of the browsing-data design used for 2016 in [[guess-2020-untrustworthy-websites]], by a different team. The abstract reports data from 1,151 American adults, who made more than 7.5 million website visits. Record opened on OpenAlex; abstract read on PubMed (PMID 37055575).

## Key findings
- In 2020, exposure to untrustworthy websites reached 26.2% of Americans (95% confidence interval 22.5% to 29.8%).
- The comparable figure for 2016 was 44.3% (95% confidence interval 40.8% to 47.7%).
- Older adults and conservatives remained the most exposed, at lower rates than in 2016.
- Facebook played a smaller part in leading people to these sites in 2020.

## Replication and critique
No retraction (OpenAlex). It is filed as a replication because an independent team applied the earlier design to a new election and compared the two directly. The abstract reports the share exposed at least once, not how concentrated the visits were, so it confirms the demographic skew more directly than the small-share claim. A panel of 1,151 people gives wide intervals. The exposed share fell, but a quarter of adults is not a small group. Added by the skeptic: the open preprint (https://osf.io/6bgqh/download, text opened) was searched for a user-share concentration statistic of the kind in [[grinberg-2019-fake-news-twitter]]. None was found. The paper cites earlier work for concentration and reports the share of people exposed and the skew by age and ideology. It replicates the design and the skew; it does not itself measure concentration.

## What it changes in the map
It qualifies the claim. Being exposed at least once is common; heavy exposure is what is concentrated. Cards must keep those two measures apart.

## Cards that depend on it
Exposure concentration, see [[grinberg-2019-fake-news-twitter]] and [[budak-2024-misinformation-harms]].
