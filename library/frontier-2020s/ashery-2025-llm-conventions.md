---
id: ashery-2025-llm-conventions
type: source-note
title: "Emergent social conventions and collective bias in LLM populations"
authors: ["Ashery, Ariel Flint", "Aiello, Luca Maria", "Baronchelli, Andrea"]
year: 2025
venue: "Science Advances, 11(20), eadu9368"
doi_or_url: 10.1126/sciadv.adu9368
verified: true
verified_via: https://api.openalex.org/works?search=Emergent%20social%20conventions%20and%20collective%20bias%20in%20LLM%20populations&per-page=4
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: baronchelli-naming-game
status: draft
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at https://api.crossref.org/works/10.1126/sciadv.adu9368 and https://api.openalex.org/works/doi:10.1126/sciadv.adu9368; metadata and findings match the opened abstract; first author 'Ashery, Ariel Flint' per Crossref; no retraction flag"
    - "three Key findings bullets tracked the abstract sentence by sentence and were reworded"
    - "search for an independent re-run or critique (OpenAlex) found none; the note already says so"
redteam_round2:
  date: 2026-12-14
  verdict: fail
  auditor: skeptic
  checked:
    - "Crossref (10.1126/sciadv.adu9368): Ashery, Ariel Flint; Aiello; Baronchelli; Science Advances 11(20) eadu9368, 2025-05-16, no update-to. OpenAlex: is_retracted false, 375 citing works. Bibliographic fields, evidence_type primary-study and the three abstract-based findings match the opened abstract. No 7-word run shared with the abstract."
  reasons:
    - "Missed published critique. Barrie and Tornberg 2025, arXiv 2505.23796 (abstract opened at https://api.openalex.org/works/doi:10.48550/arxiv.2505.23796), is a direct reply to this paper: it argues the conventions are better explained by data leakage, since the models recognise the naming game and recall its outcomes from pre-training, so the behaviour is not shown to be emergent. Replication and critique says no critique or re-run was found, and the Thesis and What it changes in the map read the conventions as emergent without this caveat. Record the critique and qualify the Thesis and map sentences."
    - "Absence claim too wide: 'No independent re-run was found in this search.' Mehdizadeh and Hilbert 2026, arXiv 2606.04197 (abstract opened at OpenAlex), an unrelated group, ran 432 networked naming-game simulations with LLM agents on 16-agent topologies and found fragmented plateaus in centralised networks. The same group's follow-up, Passaro and colleagues 2026, arXiv 2610.31165 (abstract opened; shares Flint, Aiello and Baronchelli), measured critical masses of committed agents by network position (medians 3%, 16% and 35% on the most heterogeneous topology). Record both, the second as same-group."
    - "Thesis overstates: 'The critical-mass pattern seen with people also appears with machines.' The opened abstract says committed adversarial minorities can impose a convention and, as the note itself says, gives no threshold. A critical mass is not shown on an opened page; say that a committed minority could flip the convention."
  requests:
    - "Librarian (not blocking the hypothesis files; blocking this note): rewrite Replication and critique and the Thesis with the three points above; consider short notes for Barrie and Tornberg 2025 and Passaro 2026. After the fix, the frontier/review.md section 6 Suspected bullet that cites this note should be re-checked."
---
## Thesis
Populations of large language model agents form shared conventions without central control. A committed minority of agents can then push the whole population onto a different convention. The critical-mass pattern seen with people also appears with machines.

## Method
Experiments with decentralized populations of LLM agents that interact and must coordinate, in the tradition of the naming game. The authors first let conventions emerge. They then measured collective bias. Last, they added committed adversarial agents that held to an alternative convention. No human participants. Record and abstract opened via OpenAlex; author names and issue cross-checked at https://api.crossref.org/works/10.1126/sciadv.adu9368. Population sizes, model names and critical shares are not in the abstract, so none are given here.

## Key findings
- With no central control, every agent in a population ended up using the same convention.
- The populations leaned toward some options as a group, although agents tested one at a time showed no such lean.
- A block of adversarial agents that never switched could move the rest of the population onto its own convention.
- The abstract states no threshold percentage.

## Replication and critique
No retraction is flagged in OpenAlex or Crossref. This is not a human replication of [[centola-2018-tipping-points]]. It shares an author, Baronchelli, with that paper and with [[iacopini-2022-critical-mass-groups]], so it is not independent of that group. LLM agents face no social cost, identity or sanction, which are the conditions [[andreoni-2021-social-tipping]] found decisive for people. Results may depend on the models and prompts used. No independent re-run was found in this search.

## What it changes in the map
It widens the committed-minority mechanism to mixed human and machine settings, at hypothesis level. It also flags a manipulation route: a block of coordinated agents that never yields could shift a convention among other agents. That matters for detection and defence, not for use.

## Cards that depend on it
Committed minorities and tipping of conventions. Coordinated inauthentic behaviour. Machine crowds.
