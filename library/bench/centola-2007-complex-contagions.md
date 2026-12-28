---
id: centola-2007-complex-contagions
type: source-note
title: "Complex Contagions and the Weakness of Long Ties"
authors: ["Centola, Damon", "Macy, Michael"]
year: 2007
venue: "American Journal of Sociology, 113(3), 702-734"
doi_or_url: 10.1086/521848
verified: true
verified_via: https://api.openalex.org/works/doi:10.1086/521848
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: theory
independence_group: centola-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0088 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2422892122 (200): Wan and colleagues, abstract read; 5% margin in 22% of the parameter space.'
  changed:
  - 'Replication and critique: sentences added for the Wan 2025 model (random networks do as well or better in most of the parameter space).'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wan 2025 sentences checked against the OpenAlex abstract for doi 10.1073/pnas.2422892122, fetched 2026-12-26: random networks spread as far or farther in most cases even with reinforcement; clustered networks ahead by a 5% margin in 22% of the parameter space under their most favourable conditions. The reworded examples bullet keeps the three examples.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: ugander-2012-structural-diversity added as an empirical qualification of the clustering claim, with its limits; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read. Ugander 2012 abstract opened on OpenAlex and at PMC3341012: growth of Facebook, chance of joining governed by the number of connected components among contacts and not by their number, contact number a negative predictor once that is held fixed. The five added sentences match, keep the hedge usually, and state the limits (one product, observational). The auditor's omission is cured without turning the study into a reply to this paper. Fixed in place: the deps line left out simulations/contagion/README.md, which lists the note as a source.", verdict: minor}
---
## Thesis
Weak, long ties move information fast, but that advantage does not carry over to contagions that need confirmation from more than one source. For those, long ties can slow or block spread.

## Method
Formal model and computer simulation. The authors take small-world networks and raise the adoption threshold above one contact, then compare diffusion as ties are rewired from local to long-range. No human data. Record and abstract opened via OpenAlex.

## Key findings
- As adoption thresholds rise, long ties can impede diffusion.
- What matters for a complex contagion is the width of the bridge between groups, meaning how many ties cross it, and not only its length.
- Wide bridges are typical of spatial networks, which the authors offer as one reason social movements tend to spread from place to place.
- As examples the abstract names unproven technologies, avant-garde fashions and social movements that carry high risk.

## Replication and critique
No retraction (OpenAlex). The model was tested experimentally in [[centola-2010-online-network-experiment]] and reviewed after ten years in [[guilbeault-2018-complex-contagions-review]]. The main theoretical challenge is [[eckles-2024-long-ties]]: if people adopt below threshold with even a small probability, random rewiring speeds spread again. The result therefore depends on thresholds being strict. [[wan-2025-reach-reinforcement]] is a second theoretical challenge. Once adoption is a matter of probability, random networks spread a behaviour as far as clustered ones, or farther, in most cases, even with reinforcement. Under the conditions kindest to clustering, clustered networks lead by 5% or more in just 22% of the parameter space. An empirical qualification is [[ugander-2012-structural-diversity]]. In observational data on joining Facebook, the chance of joining tracked how many separate clusters a person's contacts formed, and with that held fixed, more contacts usually went with a lower chance. Several contacts from one cluster did worse than the same number spread over separate clusters, which runs against reinforcement from clustered ties. It is one product and the data are observational. The paper builds on [[granovetter-1978-threshold]] and on the cascade model in [[watts-2002-global-cascades]].

## What it changes in the map
Source of the terms complex contagion and wide bridge. Use it for the mechanism, not as evidence that real behaviours follow strict thresholds.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[simple-versus-complex-contagion]]`, `[[small-world-networks]]`; claims: `[[complex-contagion]]`; other notes: `[[centola-2010-online-network-experiment]]`, `[[centola-2018-how-behavior-spreads]]`, `[[eckles-2024-long-ties]]`, `[[gonzalez-bailon-2011-protest-recruitment]]`, `[[granovetter-1978-threshold]]`, `[[guilbeault-2018-complex-contagions-review]]`, `[[ugander-2012-structural-diversity]]`, `[[wan-2025-reach-reinforcement]]`, `[[watts-1998-small-world-networks]]`, `simulations/contagion/README.md`.
