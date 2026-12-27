---
id: deffuant-2000-mixing-beliefs
type: source-note
title: "Mixing beliefs among interacting agents"
authors: ["Deffuant, Guillaume", "Neau, David", "Amblard, Frédéric", "Weisbuch, Gérard"]
year: 2000
venue: "Advances in Complex Systems, 3(1-4), 87-98"
doi_or_url: 10.1142/S0219525900000078
verified: true
verified_via: https://api.openalex.org/works/doi:10.1142/S0219525900000078
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: theory
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_twin_r3: {date: 2026-12-27, checked: "git diff 0345544 read; the new sentences compared with the Chacoma and Jayles notes. Abstracts opened on OpenAlex: 10.1142/S0219525900000078 and 10.1073/pnas.1703695114; threshold results and the direction of the distance effect match; no retraction. wording_check --notes: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record and abstract re-fetched on OpenAlex; metadata and findings match. No numbers in the note."
librarian_twin_r2: {date: 2026-12-27, changed: "Replication and critique and map lines: the held Jayles experiments, where influence rose with opinion distance, are carried beside Chacoma 2015; deps line lists the citing file"}
---
## Thesis
If people only adjust toward others whose views are already close to their own, a population can either merge into one opinion or freeze into separate camps. Which one happens depends on how wide the tolerance is.

## Method
Simulation model, no human data. Opinions are continuous numbers. Agents meet in random pairs. A pair moves closer only when the gap between their opinions is below a fixed threshold; otherwise nothing happens. Record and abstract read on OpenAlex. Population sizes and parameter values were not on the opened page.

## Key findings
- A high threshold leads opinions to converge on an average.
- A low threshold yields several clusters.
- Inside a cluster everyone ends with the same opinion.
- Clusters stop influencing each other once they are further apart than the threshold.
- The abstract reports no numerical values.

## Replication and critique
No retraction (OpenAlex). The simulation behaviour has been reproduced and extended many times; a parallel model with simultaneous averaging is [[hegselmann-2002-bounded-confidence]]. That confirms the logic of the model, not its fit to people. The key assumption is the cut-off: influence stops beyond a set distance. Two held laboratory studies go against it. [[chacoma-2015-opinion-experiments]] found that the size of opinion change did not depend on initial distance. [[jayles-2017-social-information]] found the reverse of a cut-off: people leaned on social information more when their own estimate was further from the group's (abstract re-opened on OpenAlex, 2026-12-27). Both used estimates of quantities, not political views. [[flache-2017-models-social-influence]], co-written by Deffuant, says the micro assumptions of such models still need empirical testing.

## What it changes in the map
Founding source for the bounded-confidence card, in its pairwise form. It shows one possible route to stable opinion clusters without any hostility between groups. Treat it as a proof of possibility. The threshold is an assumption, and neither laboratory test held here supports it.

## Cards that depend on it
As of 2026-12-27 this file cites the note: card [[bounded-confidence-models]].
