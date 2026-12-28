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
last_checked: 2026-12-27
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
o3_p8: {date: 2026-12-27, added: [eisenberg-2013-roommate-mental-health-contagion], changed: "Replication and critique: sentences added for the one held assignment-based test of this result, on roommates, with its sample, happiness coefficient, standard error, interval bound, the scale difference from this paper's 25%, the authors' own statement that it does not refute this paper, and the two limits its note gives (self-report; noisy baseline with the instrumental-variable check)"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read line by line. Each added sentence compared with the Eisenberg note and with the full author manuscript at PMC4381550 (BioC), opened today. Sample chain 4,971 eligible, 1,641 analysed, 33%; surveys in August 2009 and March to April 2010; Table II happiness -0.020, SE 0.028, p 0.48 on the 0 to 9 score; Results give the upper bound 0.04; Discussion sets 0.04 beside 0.25 for friends living near each other, gives about seven months, and says the result is not a direct refutation of the Framingham estimates; the footnote on the instrumental-variable check says most coefficients about double and that happiness and depression come no appreciably closer. The 25% and the scale caveat agree with this note's own Key findings. Impact bullet L49 cured; L52 holds. The line that the library holds one such test tried by grep over library/ for roommate, happiness, happy and well-being: only the Eisenberg note assigns the companion; Coviello 2014 and Kramer 2014 measure post wording among chosen friends, Parkinson 2009 is a diary. Crossref lists no update and OpenAlex marks the paper as not retracted (2026-12-27). Sibling claim read: agrees. wording_check --offline --cross: 0 hits; my own 7-word run test against the manuscript: 0 hits. Fixed in place: two universities, so housing office became housing offices.", verdict: minor}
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
No retraction is listed. Every interval above has a lower bound near zero, so the estimates are fragile. The same BMJ issue carried [[cohen-cole-2008-implausible-network-effects]], which used the method to find network effects in acne and height. [[lyons-2011-evidence-poor-medicine]] names the happiness paper among those whose conclusions do not follow from the statistics. [[vanderweele-2011-sensitivity-contagion]] judged the happiness result less robust to hidden confounding than the obesity result. [[shalizi-2011-homophily-contagion]] applies in full. The original authors reviewed and defended their programme in [[christakis-2013-social-contagion-theory]]. It is the same team, not independent evidence. It grants that current methods for causal inference from network data have known limits that often cannot be avoided. Experimental work on emotion spread online ([[kramer-2014-facebook-emotional-contagion]]) finds a shift in the emotional wording of posts, which is not the same as felt happiness. The library holds one test of this result in which the companion was not chosen. [[eisenberg-2013-roommate-mental-health-contagion]] surveyed 1,641 first-year students at two US universities whose roommates the housing offices assigned (33% of those eligible), once in August before arrival and again the next March and April. A roommate's happiness at the start did not predict the student's own later happiness: -0.020 score points per roommate point on a 0 to 9 scale (SE 0.028, p = 0.48). The upper end of the 95% interval is 0.04. Its authors set that 0.04 beside this paper's 25% for a nearby friend, written as 0.25. The first is in score points and the second is a rise in probability, so the two scales differ. They also say their result is not a direct refutation of this paper, because roommates are not spouses, siblings or old friends. Two limits bear on the null. All scores are self-reports. And a roommate's score before arrival is a noisy guide to that roommate's mood during the year, so the estimate may be too small; a check that allows for this about doubled most coefficients and still did not bring the happiness estimate appreciably nearer to this paper's figure. It tests a different tie with a different measure over about seven months of shared living, so it is not a replication. This note and the obesity note share one dataset and one team; they are not independent confirmations of each other.

## What it changes in the map
Happiness contagion in offline friendship networks is a single-cohort observational claim. Treat clustering as established and causal spread as contested.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[mcdougall-group-emotion]]`; claims: `[[network-contagion-of-obesity-and-happiness]]`; other notes: `[[christakis-2013-social-contagion-theory]]`, `[[cohen-cole-2008-implausible-network-effects]]`, `[[eisenberg-2013-roommate-mental-health-contagion]]`, `[[lyons-2011-evidence-poor-medicine]]`, `[[shalizi-2011-homophily-contagion]]`, `[[vanderweele-2011-sensitivity-contagion]]`.

Emotional contagion in networks. Homophily versus influence. Three degrees of influence.
