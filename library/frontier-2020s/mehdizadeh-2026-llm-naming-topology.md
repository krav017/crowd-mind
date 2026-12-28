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
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: minor
  date: 2026-12-14
  scope: "first sign-off of a new note written for the gate 5 red-team round 2 fix of ashery-2025-llm-conventions"
  checked:
    - "arXiv API (verified_via) re-opened: title, Mehdizadeh and Hilbert, v1 2026-06-02, cs.MA primary, comment 'Submitted to the Journal of Artificial Societies and Social Simulation (JASSS)', no journal_ref. OpenAlex W7163547849: 2026, is_retracted false."
    - "arXiv PDF v1 (22 pages) checked: eight Mason-Watts 16-node topologies, memory M in {2, 5, 10}, 18 runs per cell giving 432 (section 2.1); Gemini 2.0 Flash with default decoding (section 2.2); 240 sampled decisions, Claude Haiku 4.5 95.4% (229/240) and GPT-4o-mini 94.2% (226/240), chance 10% (section 3.6 and appendix); introduction cites Ashery et al. as well-mixed early evidence. All four Key findings match the abstract."
    - "Absence claim carries its search; the PDF text has no 'leak', 'contamin', 'memoriz' or 'Barrie'."
    - "evidence_type primary-study is right; independence_group empty is right (no author shared with the Baronchelli group)."
    - "7-word scan against abstract and full text: no shared run outside the title and venue name. No quotes."
    - "No retraction, correction or critique found."
  fixes:
    - "Replication and critique: added the page locator (Passaro p. 2) for the 'only earlier networked study' statement."
    - "Method: memory depth is counted in each agent's own past interactions, not in global rounds (one round is one edge interaction); wording corrected (section 2.1)."
---
## Thesis
How much an LLM agent remembers and how agents are connected interact when a group forms a convention. The same memory setting can speed settling in one network shape and slow it in another. Centralised networks settle fast, but onto a split state with several names still in use, not onto one shared name.

## Method
A networked naming game with live model agents, run by a group unrelated to [[ashery-2025-llm-conventions]]. 432 simulation runs on eight fixed network shapes of 16 agents each, varying memory depth (each agent's last 2, 5 or 10 interactions) and network structure (abstract; arXiv PDF v1, section 2). The main model was Gemini 2.0 Flash with default decoding settings (section 2.2). As a cross-check, 240 sampled decisions were replayed to GPT-4o-mini and Claude Haiku 4.5, which matched the original choice in 94.2% and 95.4% of cases (cross-validation section and appendix). The chance baseline stated there is 10%.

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
- [[passaro-2026-network-llm-tipping]] cites it as the only earlier networked LLM naming-game study it knew of (Passaro arXiv PDF v1, p. 2).

## What it changes in the map
It is the first note in the library from an independent group that ran LLM agents in a naming game. It shows that full agreement is not guaranteed: network shape can leave a machine population split. That narrows any reading of [[ashery-2025-llm-conventions]] as "LLM populations always converge" to well-mixed settings.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[synthetic-consensus]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[frontier-generative-ai-and-synthetic-crowds]]`; other notes: `[[ashery-2025-llm-conventions]]`.

[[committed-minorities]] (machine evidence line, as context). [[synthetic-consensus]].
