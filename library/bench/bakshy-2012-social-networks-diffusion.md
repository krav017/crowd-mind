---
id: bakshy-2012-social-networks-diffusion
type: source-note
title: "The role of social networks in information diffusion"
authors: ["Bakshy, Eytan", "Rosenn, Itamar", "Marlow, Cameron", "Adamic, Lada A."]
year: 2012
venue: "Proceedings of the 21st International World Wide Web Conference (WWW 2012), 519-528"
doi_or_url: 10.1145/2187836.2187907
verified: true
verified_via: https://api.openalex.org/works/doi:10.1145/2187836.2187907
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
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
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
Seeing that a friend shared a link makes a person more likely to share it, and sooner. Strong ties are more influential one by one, but weak ties carry most of the novel information because there are so many of them.

## Method
Large field experiment on Facebook. The platform randomly withheld or showed signals about friends' link sharing. The abstract reports 253 million subjects. The authors then compared strong ties with weak ties for the part each played in spreading links. Record and abstract opened on OpenAlex; the same abstract was read on arXiv (1201.4145), where the paper is free.

## Key findings
- Exposed users were significantly more likely to share the same information than unexposed users, and did so sooner.
- Individual strong ties had more influence than individual weak ties.
- Weak ties, being far more abundant, accounted for most propagation of novel information.
- The abstract gives no effect sizes.

## Replication and critique
No retraction (OpenAlex). The study is a randomized experiment at very large scale, run by the platform's own researchers, with no outside replication found. It concerns link sharing, not jobs. Its two-part result matches the later job-market pattern in [[gee-2017-strong-ties-job-finding]]: strong ties win per tie, weak ties win in aggregate. [[aral-2011-diversity-bandwidth]] gives the reason a single weak tie delivers less.

## What it changes in the map
It supports the novel-information half of the weak-tie claim with experimental data, and it fixes the wording: weak ties collectively, not individually.

## Cards that depend on it
Weak ties and bridging, see [[granovetter-1973-weak-ties]]. Social influence in sharing, see also [[bakshy-2011-everyones-influencer]].
