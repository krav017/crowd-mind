---
id: mehdizadeh-2026-llm-naming-topology
type: source-note
title: "Exploring the Topology and Memory of Consensus: How LLM Agents Agree, Fragment, or Settle When Forming Conventions"
authors: ["Mehdizadeh, Aliakbar", "Hilbert, Martin"]
year: 2026
venue: "arXiv preprint 2606.04197 (cs.MA); submitted to the Journal of Artificial Societies and Social Simulation"
doi_or_url: 10.48550/arXiv.2606.04197
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2606.04197
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-14
---
## Thesis
How much an LLM agent remembers and how agents are connected interact when a group forms a convention. The same memory setting can speed settling in one network shape and slow it in another. Centralised networks settle fast, but onto a split state with several names still in use, not onto one shared name.

## Method
A networked naming game with live model agents, run by a group unrelated to [[ashery-2025-llm-conventions]]. 432 simulation runs on eight fixed network shapes of 16 agents each, varying memory depth (2, 5 or 10 past rounds) and network structure (abstract; arXiv PDF v1, section 2). The main model was Gemini 2.0 Flash with default decoding settings (section 2.2). As a cross-check, 240 sampled decisions were replayed to GPT-4o-mini and Claude Haiku 4.5, which matched the original choice in 94.2% and 95.4% of cases (cross-validation section and appendix). The chance baseline stated there is 10%.

Records opened 2026-12-14: arXiv API (verified_via), OpenAlex (https://api.openalex.org/works/doi:10.48550/arxiv.2606.04197: 2026, not retracted) and the arXiv PDF v1 (https://arxiv.org/pdf/2606.04197v1).

## Key findings
- Longer memory slowed settling in decentralised networks and sped it in centralised ones (abstract).
- Centralised networks kept more competing names than decentralised ones; their faster settling meant locking into a split state sooner (abstract).
- Agents in bridging positions coordinated less successfully; agents in tightly clustered neighbourhoods did better (abstract).
- Agent choices were well described by fictitious play, a belief-based learning rule, rather than reward-based learning (abstract).

## Replication and critique
- An independent extension, not a direct re-run of [[ashery-2025-llm-conventions]]: different model, 16-agent networks rather than mixed populations, and no committed-minority test. Its introduction cites Ashery and colleagues as early evidence from well-mixed populations.
- It does not address the data-leakage critique in [[barrie-2025-llm-data-leakage]] (searched the arXiv PDF v1 text for "leak", "contamin", "memoriz" and "Barrie", 2026-12-14). The cross-model agreement check shows that three providers' models make similar choices; it does not separate local coordination from recalled game knowledge.
- Small networks and one main model. A preprint under review; no retraction in the records opened.
- [[passaro-2026-network-llm-tipping]] cites it as the only earlier networked LLM naming-game study it knew of.

## What it changes in the map
It is the first note in the library from an independent group that ran LLM agents in a naming game. It shows that full agreement is not guaranteed: network shape can leave a machine population split. That narrows any reading of [[ashery-2025-llm-conventions]] as "LLM populations always converge" to well-mixed settings.

## Cards that depend on it
[[committed-minorities]] (machine evidence line, as context). [[synthetic-consensus]].
