---
id: lee-2025-complex-contagion-field-experiment
type: source-note
title: "Complex Contagion in Social Networks: Causal Evidence from a Country-Scale Field Experiment"
authors: ["Lee, Jaemin", "Lazer, David", "Riedl, Christoph"]
year: 2025
venue: "Sociological Science, 12, 685-714"
doi_or_url: 10.15195/v12.a28
verified: true
verified_via: https://sociologicalscience.com/download/vol_12/october/SocSci_v12_685to714.pdf
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
shares_authors_with: [wan-2025-reach-reinforcement]
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Author lists of this paper and wan-2025 opened at OpenAlex: Lazer and Riedl wrote both, so the link fits the last row of DECISIONS. Units of the citing cards and claims recomputed with the validator's functions, HEAD against now: as the librarian reports, no solid grade falls below the rule. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref and OpenAlex re-fetched: title, authors, DOI match; no retraction flag. Crossref pages 601-633 differ from the PDF, which prints 685-714; PDF kept."
    - "Publisher PDF opened: about 50 million subscribers, 60 megabytes, about 4 million focal nodes, 12.8% and 0.8% adoption, 70,000-person shared sample all found in the text. No preregistration statement found."
    - "evidence_type primary-study stands: not billed as a replication, not preregistered."
redteam_round3:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 3, part B (seed 20261219), from scratch"
  checked:
    - "Crossref (title, three authors, DOI; pages 601-633) and OpenAlex (verified_via is the publisher PDF; is_retracted false; no update-to) re-opened. Publisher PDF re-opened: pp. 685-714 printed, published 16 October 2025; 50 million subscribers, 60 megabytes, about 4 million focal nodes, 12.8% and 0.8% adoption (p. 695), 70,000-person de-identified sample (p. 685), the two named limits (p. 708) and the Wan et al. point on clustered spread (pp. 688, 707, note 10) all match. No preregistration statement in the PDF, so primary-study is right."
    - "Critique and version search: all 12 OpenAlex citing works read by title (none a comment, reply, reanalysis or replication); OpenAlex also lists an SSRN copy, an earlier version, which the note does not rely on. Linked notes wan-2025, centola-2010 and monsted-2017 exist and are verified; Mønsted et al. 2017 is cited in the PDF."
  fixes:
    - "Wording: three sentences shared 7-word runs with the PDF (the carrier's subscriber count, the adoption-rate sentence, and the clustered-spread sentence). Rewritten in own words; no 7-word run with the abstract or PDF remains."
librarian_twin_r6: {date: 2026-12-27, changed: "shares_authors_with set to wan-2025 (Lazer and Riedl wrote both; author lists opened at OpenAlex); deps line lists the citing files"}
---
## Thesis
A second source adds more than a second independent chance to adopt. Signals from two friends amplify each other. The authors treat this synergy, not faster spread on clustered networks, as the proper test of complex contagion.

## Method
Randomized field experiment run with the largest mobile carrier of a large Asian country, a firm with roughly 50 million customers. The campaign seeded a shareable coupon for 60 megabytes of free mobile data. A peer encouragement design randomly exposed people to one or to two friends who had been encouraged to share the coupon. About 4 million focal people were observed. Three analytical methods were used to identify the causal effect. The full open-access PDF was opened. Crossref confirms title, authors and DOI (https://api.crossref.org/works/10.15195/v12.a28) but lists pages 601-633; the PDF itself prints 685-714, which is used here. No preregistration is mentioned in the text I read.

## Key findings
- All three methods rejected the model of independent cascades. Two exposed friends produced more adoption than two separate single exposures would predict.
- Of the seeds, 12.8% adopted the product; of the focal people, 0.8% did.
- Embeddedness, the number of friends two people share, moderated the strength of reinforcement.
- The authors argue that whole-network patterns, for example quicker diffusion on clustered than on random networks, can miss real reinforcement.
- Limits named by the authors: they see spillovers, not the mechanism; the design compares only one against two encouraged friends.

## Replication and critique
No retraction in OpenAlex. Published October 2025; no replication or critique found. The behaviour is a free coupon, so it is cheap, not costly or risky. The data are proprietary; the authors share a de-identified sample of 70,000 people and code. The study is independent of the lab behind [[centola-2010-online-network-experiment]] and tests the reinforcement half of that work with randomization at very large scale. It does not test whether clustered networks spread behaviour farther. The same group's model, [[wan-2025-reach-reinforcement]], argues that they usually do not. Lazer and Riedl wrote both papers, so the two notes are linked and count as one source. The authors build on [[monsted-2017-twitter-bots]] for the point that repeats from one source differ from signals from several sources.

## What it changes in the map
Reinforcement from a second source now has causal support from a third independent team, at country scale. The step from reinforcement to "clustered networks win" is cut: the authors of the strongest reinforcement test reject that inference.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[simple-versus-complex-contagion]]`, `[[small-world-networks]]`, `[[tarde-imitation]]`, `[[threshold-models]]`; claims: `[[complex-contagion]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; mind: `[[02-diagnostic-questions]]`, `[[03-mechanism-selector]]`; methods: `[[networks]]`; synthesis: `[[unified-model]]`; other notes: `[[beaman-2021-network-targeting]]`, `[[centola-2010-online-network-experiment]]`, `[[st-onge-2023-nonlinear-bias]]`.
