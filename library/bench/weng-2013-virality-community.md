---
id: weng-2013-virality-community
type: source-note
title: "Virality Prediction and Community Structure in Social Networks"
authors: ["Weng, Lilian", "Menczer, Filippo", "Ahn, Yong-Yeol"]
year: 2013
venue: "Scientific Reports, 3, 2522"
doi_or_url: 10.1038/srep02522
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/srep02522
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'wording-flags-4 (W44)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1038/srep02522 (200): Weng, Menczer and Ahn, abstract read; second and fifth sentences.'
  changed:
  - 'Key findings, second bullet: now says diseases, as the abstract does, and records that the abstract itself glosses infectious diseases as simple contagions. The flagged reading holds.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Changed bullet checked against the abstract re-fetched at OpenAlex (doi 10.1038/srep02522): the abstract likens the few viral memes that cross many communities to diseases, and it glosses infectious diseases as simple contagions.", verdict: pass}
---
## Thesis
Most memes stay trapped inside the community where they start, as complex contagion predicts. The few that go viral cross many communities, as a disease would.

## Method
Observational study of meme diffusion on a social network, using detected communities. For each meme the authors measured how concentrated its early spread was within communities and tested whether that predicts later popularity. Record and abstract opened via OpenAlex. Platform details and sample sizes are not in the abstract and are not verified here.

## Key findings
- Most memes spread like complex contagions, helped by reinforcement and homophily inside dense communities and held back at community borders.
- A few viral memes cross many communities the way diseases do. The abstract uses infectious disease as its example of a simple contagion, so reading these memes as simple contagions follows its own gloss.
- Early community concentration predicts future popularity: the more communities a meme enters early, the more viral it becomes.

## Replication and critique
No retraction (OpenAlex). The study both supports and limits the claim. Support: typical items do show community trapping. Limit: the items that reach the largest audiences are exactly those that do not need reinforcement. That fits the content split in [[romero-2011-hashtag-diffusion]]. It is observational, so trapping could also reflect shared interests inside communities. The reinforcement step was later tested experimentally in [[monsted-2017-twitter-bots]].

## What it changes in the map
Clustered networks help reinforced items spread locally but also contain them. Mass reach comes from items simple enough to cross community borders. The claim should not be read as "clustering maximises total reach".

## Cards that depend on it
Complex contagion. Simple contagion. Community structure. Early-spread signals for forecasting virality.
