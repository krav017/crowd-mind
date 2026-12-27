---
id: xie-2011-committed-minorities
type: source-note
title: "Social consensus through the influence of committed minorities"
authors: ["Xie, J.", "Sreenivasan, S.", "Korniss, G.", "Zhang, W.", "Lim, C.", "Szymanski, B. K."]
year: 2011
venue: "Physical Review E, 84(1), 011130"
doi_or_url: 10.1103/physreve.84.011130
verified: true
verified_via: https://api.openalex.org/works/doi:10.1103/physreve.84.011130
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: theory
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. The iacopini-2022 line against that paper's abstract, opened at OpenAlex: very small critical mass when agents are little inclined to change, group size acts in no simple way, no thresholds given: match. This paper's record at OpenAlex: not retracted. Fix in place: the map line said the 10% figure comes from a simulation; the Method here is an analytical model plus simulation, so it now says a model. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: minor}
last_checked: 2026-12-27
librarian_twin_r6: {date: 2026-12-27, changed: "Replication and critique: the line on iacopini-2022 now says what its abstract says; the sentence on the spread and the map line separate the simulation from the human experiment; deps line lists the citing files"}
---
## Thesis
In a model population, a small set of agents who never change their opinion and keep promoting it can reverse the majority view quickly, once their share passes a critical value.

## Method
Analytical model and simulation, with no human participants. Committed agents are scattered at random, argue for the minority opinion and are immune to influence. The authors derive the time to full consensus on complete graphs and simulate random and scale-free networks. Record and abstract opened via OpenAlex.

## Key findings
- The critical committed fraction is about 10%.
- Below it, the time to consensus grows exponentially with population size.
- Above it, the time grows only with the logarithm of population size.
- Random graphs and scale-free networks behaved in a qualitatively similar way.

## Replication and critique
No retraction (OpenAlex). This is a physics model, not evidence about people. Its number differs from the roughly 25% observed with human subjects in [[centola-2018-tipping-points]]. [[iacopini-2022-critical-mass-groups]] adds group interactions to a model of this family. There the critical mass can be very small when people are only a little inclined to change their minds, and what a committed minority can overturn depends on group size in no simple way (abstract re-opened on OpenAlex on 2026-12-27; it gives no thresholds). The spread, from very small in that model to about a quarter in the human experiment, is the main reason not to quote a single threshold. The model also assumes that the minority never wavers.

## What it changes in the map
Establishes that a tipping threshold is a generic property of opinion models with committed agents. Shows that the popular 10% figure comes from a model and the 25% figure from an experiment with people, so neither is a law.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[committed-minorities]], [[critical-mass]]; claim [[committed-minorities-flip-conventions]].
