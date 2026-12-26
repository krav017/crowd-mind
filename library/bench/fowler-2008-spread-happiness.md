---
id: fowler-2008-spread-happiness
type: source-note
title: "Dynamic spread of happiness in a large social network: longitudinal analysis over 20 years in the Framingham Heart Study"
authors: ["Fowler, James H.", "Christakis, Nicholas A."]
year: 2008
venue: "BMJ, 337, a2338"
doi_or_url: 10.1136/bmj.a2338
verified: true
verified_via: https://api.crossref.org/works/10.1136/bmj.a2338
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: framingham-christakis-fowler
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed", cross_r5: {date: 2026-12-26, runs: 1, change: "cross-source check (R5): source wording stored in the skeptic_resign_p8 record replaced by a pointer to the note body; body, verdict and date unchanged"}}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0092 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1002/sim.5408 (200): Christakis and Fowler, abstract read.'
  changed:
  - 'Replication and critique: sentences added for the 2013 review by the same authors and defence, marked as same-team.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Christakis and Fowler sentences checked against the OpenAlex abstract for doi 10.1002/sim.5408, fetched 2026-12-26: a review by the two original authors of their own research; the note's sentence on the limits of the methods agrees with the abstract's hedge (source wording not stored here; see the note body, Replication and critique). Marked as same-team in the note. The reworded tie bullet keeps the three estimates and intervals.", verdict: pass}
---
## Thesis
Happiness clusters in social networks and, the authors argue, passes from person to person through close ties that are also close in space.

## Method
Longitudinal network analysis of the Framingham Heart Study. The abstract reports 4739 people followed from 1983 to 2003. Happiness was measured with a four-item scale. Models related a person's happiness to the earlier happiness of friends, spouses, siblings, neighbours and coworkers. Observational, same cohort and same modelling approach as [[christakis-2007-spread-obesity]]. Abstract read on OpenAlex.

## Key findings
- Happy and unhappy people formed visible clusters, with association out to three degrees of separation.
- People with many happy contacts, and people central in the network, were more likely to become happy later.
- A friend living within a mile who became happy raised the probability of being happy by 25% (95% CI 1% to 57%).
- For other ties the figures are 8% (0.2% to 16%) for a coresident spouse, 14% (1% to 28%) for a sibling within a mile, and 34% (7% to 70%) for a neighbour next door.
- Coworkers showed no effect. The association faded with time and distance.

## Replication and critique
No retraction is listed. Every interval above has a lower bound near zero, so the estimates are fragile. The same BMJ issue carried [[cohen-cole-2008-implausible-network-effects]], which used the method to find network effects in acne and height. [[lyons-2011-evidence-poor-medicine]] names the happiness paper among those whose conclusions do not follow from the statistics. [[vanderweele-2011-sensitivity-contagion]] judged the happiness result less robust to hidden confounding than the obesity result. [[shalizi-2011-homophily-contagion]] applies in full. The original authors reviewed and defended their programme in [[christakis-2013-social-contagion-theory]]. It is the same team, not independent evidence. It grants that current methods for causal inference from network data have known limits that often cannot be avoided. Experimental work on emotion spread online ([[kramer-2014-facebook-emotional-contagion]]) finds a shift in the emotional wording of posts, which is not the same as felt happiness. This note and the obesity note share one dataset and one team; they are not independent confirmations of each other.

## What it changes in the map
Happiness contagion in offline friendship networks is a single-cohort observational claim. Treat clustering as established and causal spread as contested.

## Cards that depend on it
Emotional contagion in networks. Homophily versus influence. Three degrees of influence.
