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
last_checked: 2026-12-28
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
r6t_p8: {date: 2026-12-28, changed: "Method: design, sample, trial sizes and the seeded behaviour added from the author's submitted manuscript and supporting material (Penn repository, opened 2026-12-27); Key findings: reach, speed and hazard-ratio figures added with manuscript pages; Replication and critique: the line on the unverified cost of the behaviour replaced by what the manuscript says (a free, one-off forum sign-up; costly behaviour not tested); map line scoped to cheap acts"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read. OpenAlex record for doi 10.1126/science.1185231 re-opened: not retracted, the open copy is the submitted version. The author's submitted manuscript with supporting material (31 pages) fetched from the Penn repository and every new sentence compared with its manuscript page: 1,528 participants, 764 per condition (pp. 4, 21); 4 May to 5 September 2009 (p. 21); six paired trials, 98, 128 or 144 nodes, 6 or 8 neighbours, three weeks each (pp. 6-7); a health forum sign-up, one email per adopting neighbour (pp. 6, 15-18); free, recorded once, irreversible (pp. 20, 31); avatars and interests shown, no identities or contact (pp. 8, 16); signals not assigned (p. 16); reach 53.77% against 38.26%, rate over four times, P < 0.01 by rank-sum test (pp. 7, 23-26); hazard ratios 1.67 (1.35 to 2.05) and 1.32 (1.01 to 1.73), no significant effect of further signals (pp. 8, 26-27); the author's stated limit and his expectation for costly behaviour (pp. 8, 30-31). All match. The node count agrees with the sample: 2 x (98 + 3 x 128 + 2 x 144) less 12 seed nodes = 1,528. Lead cured: the cheap, one-off bracket now rests on an opened page. The version of record was not opened and the note says so. Own check for shared runs of 6 or more tokens against the manuscript text: 0. wording_check --offline --cross: 0 hits (its cache holds no text for this note).", verdict: pass}
---
## Thesis
A behaviour that needs social reinforcement spreads further and faster through a clustered network than through a random network with the same number of ties. Redundant ties help because one contact is often not enough.

## Method
Controlled online experiment. Participants were placed in artificially built online health communities whose network structure the researcher set: clustered lattices or random networks of matching size and degree. A health behaviour was seeded and its adoption tracked from neighbour to neighbour. Record and abstract opened via OpenAlex. The full text was read on 2026-12-27 in the author's submitted manuscript, with its supporting material, in the University of Pennsylvania repository (https://repository.upenn.edu/handle/20.500.14332/2253). Page numbers below are manuscript pages. The published Science text was not opened, so a figure may differ in the version of record.

From the manuscript:
- 1,528 people took part, recruited from health-interest websites, 764 in each network condition (pp. 4, 21). The study ran from 4 May to 5 September 2009 (p. 21).
- There were six trials. Each was a matched pair: a clustered lattice and a random network of the same size, with the same number of neighbours per person. Networks had 98, 128 or 144 nodes and 6 or 8 neighbours each (pp. 6-7). Each trial ran for three weeks (p. 6).
- The behaviour was signing up for a health forum website, where members could see and rate online health resources. One randomly chosen seed node sent the first email invitations. Each person who signed up set off one email to each neighbour, so the emails a person got equalled the neighbours who had adopted (pp. 6, 15-18).
- Signing up cost nothing, was recorded once and could not be undone (pp. 20, 31). Participants saw their neighbours' avatars and health interests, not their identities, and could not contact them (pp. 8, 16).
- What was randomized was the network a person joined. The number of signals a person received was not assigned; it followed from who adopted (p. 16).

## Key findings
- A person was much more likely to adopt after reinforcement from several network neighbours than after one signal.
- The behaviour reached more people, and reached them sooner, in clustered-lattice networks than in the matched random networks.
- The result runs against the prediction that long shortcut ties always speed diffusion.
- Figures from the manuscript read on 2026-12-27. Reach: on average 53.77% of a clustered network adopted, against 38.26% of a random one (p. 7). Speed: the average rate of spread in the clustered networks was over four times the rate in the random ones (p. 7). Both gaps were significant across the six trials (P < 0.01, rank-sum test; pp. 7, 23-26).
- Reinforcement, from a Cox model with the one-signal hazard as baseline: a second signal raised the likelihood of adoption by a factor of 1.67 (95% CI 1.35 to 2.05), a third by a factor of 1.32 (1.01 to 1.73). Further signals had no significant effect; the author puts that down to the shrinking number of people who received that many (pp. 8, 26-27).

## Replication and critique
No retraction (OpenAlex). This is the founding experiment for the claim and comes from one researcher; the theory is in [[centola-2007-complex-contagions]] and the book-length account in [[centola-2018-how-behavior-spreads]]. Independent support: [[monsted-2017-twitter-bots]], a field experiment by another group, and the observational studies [[romero-2011-hashtag-diffusion]] and [[state-2015-equal-sign]]. Qualifications: [[ugander-2012-structural-diversity]] finds that the number of separate social contexts matters more than the count of adopting contacts, [[weng-2013-virality-community]] finds that the most viral memes spread like simple contagions, and [[eckles-2024-long-ties]] shows that a small chance of adopting below threshold restores the advantage of long ties. [[wan-2025-reach-reinforcement]] is a second theoretical challenge. Once adoption is a matter of probability, random networks spread a behaviour as far as clustered ones, or farther, in most cases, even with reinforcement. Under the conditions kindest to clustering, clustered networks lead by 5% or more in just 22% of the parameter space. [[lee-2025-complex-contagion-field-experiment]], which shares two authors with the Wan paper, is a country-scale randomized field experiment in which people had one or two friends encouraged to share a coupon. It reports strong support for reinforcement: signals from two sources amplified each other. It does not test whether clustered networks spread behaviour further. [[st-onge-2023-nonlinear-bias]] warns that when transmission rates differ between settings and the analysis ignores this, simple contagion can look complex. That caution applies to the observational studies named above, not to this randomized design. The behaviour tested was cheap. The manuscript describes a free sign-up for a health forum website, recorded once (see Method). The author calls it easy next to real health behaviours such as dieting, exercise or screening, and names this as a key limit of the design (pp. 8, 30-31). He expects costly behaviours to depend on reinforcement and on clustered networks even more. That is his expectation. The experiment did not test a costly or risky behaviour.

## What it changes in the map
Gives the causal evidence that network structure, not just who is in the network, changes how far a reinforced behaviour spreads. It is one lab's experiment, so it cannot carry a solid grade alone. It tested a free, one-off sign-up, so it speaks directly to cheap acts only.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[bass-diffusion-model]]`, `[[diffusion-of-innovations]]`, `[[simple-versus-complex-contagion]]`, `[[small-world-networks]]`, `[[tarde-imitation]]`, `[[threshold-models]]`; claims: `[[complex-contagion]]`; methods: `[[networks]]`; other notes: `[[aral-2017-exercise-contagion]]`, `[[banerjee-2013-diffusion-microfinance]]`, `[[beaman-2021-network-targeting]]`, `[[centola-2007-complex-contagions]]`, `[[centola-2018-how-behavior-spreads]]`, `[[christakis-2013-social-contagion-theory]]`, `[[eckles-2024-long-ties]]`, `[[greenhalgh-2004-diffusion-service-organizations]]`, `[[guilbeault-2018-complex-contagions-review]]`, `[[lee-2025-complex-contagion-field-experiment]]`, `[[monsted-2017-twitter-bots]]`, `[[romero-2011-hashtag-diffusion]]`, `[[shalizi-2011-homophily-contagion]]`, `[[van-den-bulte-2001-medical-innovation-revisited]]`, `[[wan-2025-reach-reinforcement]]`, `simulations/contagion/README.md`.

Complex contagion. Wide bridges. Clustering and diffusion. Seeding strategy for behaviour change. Weak ties.
