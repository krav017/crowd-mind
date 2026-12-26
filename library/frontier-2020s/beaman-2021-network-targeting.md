---
id: beaman-2021-network-targeting
type: source-note
title: "Can Network Theory-Based Targeting Increase Technology Adoption?"
authors: ["Beaman, Lori", "BenYishay, Ariel", "Magruder, Jeremy", "Mobarak, Ahmed Mushfiq"]
year: 2021
venue: "American Economic Review, 111(6), 1918-1943"
doi_or_url: 10.1257/aer.20200295
verified: true
verified_via: https://api.openalex.org/works/doi:10.1257/aer.20200295
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref and OpenAlex re-fetched: metadata match; no retraction flag. 200 villages and the 'consistent with' wording are in the abstract; no other number is used."
    - "Crossref record 10.1257/rct.2017 opened: registry entry issued 2018-08-03, so no preregistration is shown."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
Whom you train first decides whether a new farming technique spreads. Seeding by network position beats the usual choice, and the pattern fits a process in which many farmers need to hear from several people before they adopt.

## Method
Field experiment across 200 Malawian villages, combined with social network data. Villages were assigned to different ways of choosing the farmers who first received information about a new agricultural technology. Record and abstract opened via OpenAlex; authors, volume and pages cross-checked at https://api.crossref.org/works/10.1257/aer.20200295. Sample of farmers, adoption rates and effect sizes are not in the abstract, so none are given here.

## Key findings
- Targeting network-central farmers mattered for getting diffusion started.
- The results are consistent with complex contagion: many farmers needed to learn from more than one person before adopting.
- Without good targeting, diffusion can stall and adoption can stay low.
- The abstract says "consistent with". It does not claim a direct test of the threshold.

## Replication and critique
No retraction in OpenAlex or Crossref. An AEA RCT Registry record exists (10.1257/rct.2017), but Crossref dates it August 2018, the same month as the NBER working paper, so it does not show preregistration. No direct replication found. A later seeding trial, [[alexander-2022-seeding-urban-india]], also found that treating connected pairs helped. The behaviour here is costly and slow to pay off, which the online studies such as [[centola-2010-online-network-experiment]] and [[lee-2025-complex-contagion-field-experiment]] lack. The evidence for reinforcement is indirect: it comes from which seeding rule worked, not from randomizing the number of exposures per farmer.

## What it changes in the map
It is the main field evidence that a costly behaviour needs several sources. It supports reinforcement for costly adoption. It does not compare clustered with random networks.

## Cards that depend on it
Complex contagion. Seeding strategies. Diffusion of innovations.
