---
id: salganik-2006-music-lab
type: source-note
title: "Experimental Study of Inequality and Unpredictability in an Artificial Cultural Market"
authors: ["Salganik, Matthew J.", "Dodds, Peter Sheridan", "Watts, Duncan J."]
year: 2006
venue: "Science, 311(5762), 854-856"
doi_or_url: 10.1126/science.1121066
verified: true
verified_via: https://api.crossref.org/works/10.1126/science.1121066
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: D
evidence_type: primary-study
independence_group: music-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0157, X0223 (L-B); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1145/3479553 (200): Epstein and colleagues, abstract read.'
  - 'https://api.openalex.org/works/doi:10.1111/j.1756-8765.2009.01030.x (200): Salganik and Watts 2009, abstract read; 2,930 participants, 48 songs.'
  - 'library note epstein-2021-local-trends, Replication and critique (preprint reading: preregistered 1,000, 549 users, 16 worlds; the preprint was not re-opened today).'
  changed:
  - 'Replication and critique: sentences added for the same-lab 2009 replication and the independent 2021 replication with images, with its shortfall against the preregistered sample.'
  - 'Replication and critique: the three studies named by DOI (2008 follow-up, 2019 opinion experiment, 2019 critique) are now links to their notes.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note. New sentences checked against the notes salganik-2009 (same team, 2,930 participants, 48 songs, similar results) and epstein-2021 (independent lab, machine-made images, preregistered 1,000, stopped at 549 users in 16 worlds, per its preprint reading); macy-2019 n = 4581 confirmed in the abstract re-fetched at OpenAlex.", verdict: pass}
---
## Thesis
Hits are far more successful than average products, yet experts fail to pick them in advance. The paper argues that social influence explains both facts. When people see what others chose, success becomes more unequal and less predictable. Quality sets limits but does not fix the outcome.

## Method
A web experiment known as the Music Lab. The abstract, read at https://api.openalex.org/works/doi:10.1126/science.1121066, reports 14,341 participants. They could listen to and download songs they had not heard before. Some saw how often earlier participants had downloaded each song and some did not. The design ran several separate "worlds" side by side, so the same songs could end up with different histories. That detail comes from the later literature that reuses the label "multiple worlds", not from the abstract.

## Key findings
- Stronger social influence raised the inequality of success.
- Stronger social influence also raised unpredictability.
- Quality mattered only in part. The abstract puts it as "The best songs rarely did poorly, and the worst rarely did well".
- Songs in the middle could land almost anywhere.
- No effect sizes are given in the abstract, so none are recorded here.

## Replication and critique
OpenAlex flags no retraction. Follow-up by the same lab: [[salganik-2008-leading-herd-astray]] inverted the displayed popularity for 12,207 participants. Most songs kept their false rank, but the best songs recovered over time. This is same-lab evidence and is not independent. [[salganik-2009-web-experiments-cultural-markets]] is a same-lab replication with 2,930 new participants and 48 songs; its results were similar. Independent replication in another medium: [[epstein-2021-local-trends]] adapted the design to machine-made images, and its authors report that social signals again gave a winner-take-all, unpredictable market. Per that note's reading of the preprint, the study stopped short of its preregistered sample of 1,000 (549 users, 16 worlds), so it is weak confirmation. Independent conceptual replication: [[macy-2019-opinion-cascades]] ran two multiple-worlds experiments with 4,581 people on political opinions and again found that influence made outcomes diverge between worlds. Main critique: [[van-de-rijt-2019-self-correcting]] reanalysed earlier experiments and ran a longer one. Its author argues that gaps between popularity and quality usually correct themselves when enough choices accumulate. Other limits: unknown songs, low stakes, one website.

## What it changes in the map
It is the cleanest experimental support for cumulative advantage in crowds. It justifies forecasting ranges, not winners. It must be held together with the self-correction critique: lock-in of a poor option is possible but not the default.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[attention-economy]]`, `[[cumulative-advantage]]`, `[[mimetic-desire]]`, `[[social-proof]]`; claims: `[[social-influence-makes-hits-unpredictable]]`; methods: `[[computational-social-science]]`; other notes: `[[abeliuk-2017-taming-unpredictability]]`, `[[bol-2018-matthew-effect-funding]]`, `[[easley-2010-networks-crowds-markets]]`, `[[epstein-2021-local-trends]]`, `[[fox-2021-academic-literature-market]]`, `[[krumme-2012-quantifying-social-influence]]`, `[[macy-2019-opinion-cascades]]`, `[[martin-2016-limits-prediction]]`, `[[maruyama-1963-second-cybernetics]]`, `[[merton-1968-matthew-effect]]`, `[[muchnik-2013-social-influence-bias]]`, `[[salganik-2008-leading-herd-astray]]`, `[[salganik-2009-web-experiments-cultural-markets]]`, `[[tucker-2011-popularity-information-field]]`, `[[weng-2012-competition-memes-attention]]`.

Cumulative advantage. Social proof and popularity signals. Unpredictability of hits. Quality sets bounds, luck sets rank. Self-fulfilling popularity. Limits of prediction.
