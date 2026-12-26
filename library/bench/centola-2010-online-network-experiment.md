---
id: centola-2010-online-network-experiment
type: source-note
title: "The Spread of Behavior in an Online Social Network Experiment"
authors: ["Centola, Damon"]
year: 2010
venue: "Science, 329(5996), 1194-1197"
doi_or_url: 10.1126/science.1185231
verified: true
verified_via: https://api.openalex.org/works/doi:10.1126/science.1185231
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: centola-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0089 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2422892122 (200): Wan and colleagues, abstract read; 5% margin in 22% of the parameter space.'
  - 'https://api.openalex.org/works/doi:10.15195/v12.a28 (200): Lee, Lazer and Riedl, abstract read.'
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2312202121 (200): St-Onge and colleagues, abstract read.'
  changed:
  - 'Replication and critique: sentences added for the Wan 2025 model, the Lee 2025 field experiment (reinforcement supported; clustering not tested) and the St-Onge 2023 method caution.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wan 2025 sentences checked against the OpenAlex abstract for doi 10.1073/pnas.2422892122, fetched 2026-12-26: random networks spread as far or farther in most cases even with reinforcement; clustered networks ahead by a 5% margin in 22% of the parameter space under their most favourable conditions. Lee 2025 against the OpenAlex abstract for doi 10.15195/v12.a28: country-scale randomized field experiment, one or two friends encouraged to share a coupon, strong support, signals from several sources amplify each other; Lazer and Riedl are on both author lists; the no-clustering-test sentence matches the lee-2025 note. St-Onge 2023 against the OpenAlex abstract for doi 10.1073/pnas.2312202121: ignoring unequal transmission rates biases a simple contagion toward looking complex, a caution for inference from incidence data.", verdict: pass}
---
## Thesis
A behaviour that needs social reinforcement spreads further and faster through a clustered network than through a random network with the same number of ties. Redundant ties help because one contact is often not enough.

## Method
Controlled online experiment. Participants were placed in artificially built online health communities whose network structure the researcher set: clustered lattices or random networks of matching size and degree. A health behaviour was seeded and its adoption tracked from neighbour to neighbour. Record and abstract opened via OpenAlex. Sample sizes are not in the abstract and are not verified here.

## Key findings
- A person was much more likely to adopt after reinforcement from several network neighbours than after one signal.
- The behaviour reached more people, and reached them sooner, in clustered-lattice networks than in the matched random networks.
- The result runs against the prediction that long shortcut ties always speed diffusion.

## Replication and critique
No retraction (OpenAlex). This is the founding experiment for the claim and comes from one researcher; the theory is in [[centola-2007-complex-contagions]] and the book-length account in [[centola-2018-how-behavior-spreads]]. Independent support: [[monsted-2017-twitter-bots]], a field experiment by another group, and the observational studies [[romero-2011-hashtag-diffusion]] and [[state-2015-equal-sign]]. Qualifications: [[ugander-2012-structural-diversity]] finds that the number of separate social contexts matters more than the count of adopting contacts, [[weng-2013-virality-community]] finds that the most viral memes spread like simple contagions, and [[eckles-2024-long-ties]] shows that a small chance of adopting below threshold restores the advantage of long ties. [[wan-2025-reach-reinforcement]] is a second theoretical challenge. Once adoption is a matter of probability, random networks spread a behaviour as far as clustered ones, or farther, in most cases, even with reinforcement. Under the conditions kindest to clustering, clustered networks lead by 5% or more in just 22% of the parameter space. [[lee-2025-complex-contagion-field-experiment]], which shares two authors with the Wan paper, is a country-scale randomized field experiment in which people had one or two friends encouraged to share a coupon. It reports strong support for reinforcement: signals from two sources amplified each other. It does not test whether clustered networks spread behaviour further. [[st-onge-2023-nonlinear-bias]] warns that when transmission rates differ between settings and the analysis ignores this, simple contagion can look complex. That caution applies to the observational studies named above, not to this randomized design. The abstract describes the behaviour only as a health behaviour in an online community, so how costly or risky it was is not verified here; the test of "costly or risky" behaviour may be indirect.

## What it changes in the map
Gives the causal evidence that network structure, not just who is in the network, changes how far a reinforced behaviour spreads. It is one lab's experiment, so it cannot carry a solid grade alone.

## Cards that depend on it
Complex contagion. Wide bridges. Clustering and diffusion. Seeding strategy for behaviour change. Weak ties.
