---
id: piccardi-2025-feed-reranking
type: source-note
title: "Reranking partisan animosity in algorithmic social media feeds alters affective polarization"
authors: ["Piccardi, Tiziano", "Saveski, Martin", "Jia, Chenyan", "Hancock, Jeffrey", "Tsai, Jeanne L.", "Bernstein, Michael S."]
year: 2025
venue: "Science, 390(6776), eadu5584"
doi_or_url: 10.1126/science.adu5584
verified: true
verified_via: https://api.crossref.org/works/10.1126/science.adu5584
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group: stanford-feed-reranking
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-20
review:
  date: 2026-12-13
  fixes:
    - "independence_group set to stanford-feed-reranking (phase 5 reopen): stray-2026-prosocial-ranking-challenge shares Bernstein and Saveski and extends this study's extension method, so the two are one group. Metadata only; no text changed."
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text and with the abstract of another library source; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'library notes gauthier-2026-x-feed-algorithm (DOIs match the ones named here; statements compared with each note).'
  changed:
  - 'Studies named by DOI or record address are now links to their notes: gauthier-2026-x-feed-algorithm. No fact changed.'
---
## Thesis
What a feed ranks high changes how people feel about the other party. Pushing hostile political posts down cools feelings toward opponents. Pushing them up heats those feelings. The effect can be tested without the platform's help.

## Method
A preregistered field experiment on X lasting 10 days during the 2024 US presidential campaign, with 1,256 participants. A tool built without platform cooperation reranked each participant's real feed in real time. A large language model scored each post for partisan animosity and antidemocratic attitudes; the tool then moved such posts down or up. The record was opened at Crossref. The abstract was read at arXiv (https://export.arxiv.org/api/query?id_list=2411.14652, version 2), which lists the Science reference, and at OpenAlex. The Science version is the version of record; the preprint is free to read.

## Key findings
- Less exposure and more exposure each moved out-party feeling by roughly 2 points on a 100-point thermometer, in opposite directions. The preprint abstract says two points; the Science abstract says more than 2. No exact estimate or interval was read.
- No detectable difference between Democrats and Republicans.
- The authors read this as causal evidence that exposure to this content changes affective polarization.

## Replication and critique
No retraction or correction is listed in the records opened. No independent replication was found. The effect is small and was measured over 10 days in volunteers; whether it lasts is not shown in the abstract. Other feed experiments point elsewhere. A 2026 Nature experiment on X, [[gauthier-2026-x-feed-algorithm]], switched users between algorithmic and chronological feeds for 7 weeks and found no significant change in affective polarization, though opinions shifted. That abstract also notes that earlier experiments on Meta platforms, in which the algorithm was switched off, found no political effects. The results fit together if what matters is the specific content reranked, not the presence of an algorithm.

## What it changes in the map
It moves "feeds affect polarization" from assertion to a measured, small, content-specific effect. It also adds a research method: independent audits by client-side reranking.

## Cards that depend on it
Algorithmic amplification of outrage. Affective polarization. Feed ranking as an intervention point. Platform-independent audits.
