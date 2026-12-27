---
id: helbing-2000-escape-panic
type: source-note
title: Simulating dynamical features of escape panic
authors: ["Helbing, Dirk", "Farkas, Illés", "Vicsek, Tamás"]
year: 2000
venue: Nature
doi_or_url: 10.1038/35035023
verified: true
verified_via: https://api.crossref.org/works/10.1038/35035023
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: theory
independence_group: helbing-crowd-physics
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Author lists of this paper and the 2007 and 2012 papers opened at OpenAlex: Helbing is first author of all three, so the shared label fits the last row of DECISIONS. Units of the citing cards and claims recomputed with the validator's functions, HEAD against now: as the librarian reports, no solid grade falls below the rule. helbing-2005 has the same first author and no label yet; that goes to the librarian. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
librarian_twin_r6: {date: 2026-12-27, changed: "independence_group set to the label of the 2007 and 2012 papers with the same first author (author lists opened at OpenAlex); deps line lists the citing files"}
---
## Thesis
Deadly crushes at exits can be reproduced by a physical model of pedestrians. People are treated as particles pushed by a wish to move and by contact forces. Jamming then appears from poor coordination at bottlenecks, with no need for a special crowd psychology.

## Method
Computer simulation only. The paper appeared in Nature volume 407, issue 6803, pages 487 to 490. The journal version is paywalled; the open copy is the preprint. A preprint is on arXiv (cond-mat/0009448), and the simulation code was released later (arXiv cond-mat/0302021). No human or field data were collected. This is why the note is typed as theory.

## Key findings
- The abstract claims the model gives insight into the conditions for jamming caused by lack of coordination.
- It proposes practical ways to reduce harm.
- It reports a best escape strategy that mixes following others with acting alone.
- Later literature credits the paper with the "faster-is-slower" idea: pushing harder toward an exit lowers outflow.

## Replication and critique
- No retraction (OpenAlex record, https://api.openalex.org/works/doi:10.1038/35035023).
- Haghani and Ronchi (2024, Collective Dynamics, DOI 10.17815/cd.2024.168) re-examined the paper. They report nearly 3,000 Web of Science citations. They found claims whose cited references do not support them. They found that key assumptions about panic behaviour do not match later empirical evidence. They state that experiments on faster-is-slower gave mixed results. They ask the field to stop treating the paper's terms "panic" and "herding" as proven.
- On counting: Helbing is also first author of [[helbing-2007-crowd-disasters]] and [[helbing-2012-love-parade]], on the same question of how crowds crush. The three notes carry one group label and count as one source.
- Experimental tests of faster-is-slower exist with ants, mice and people, for example Soria, Josens and Parisi (2012, DOI 10.1016/j.ssci.2012.03.010) on ants and Oh and Park (2017, DOI 10.1038/s41598-017-14007-6) on rodents (OpenAlex search opened 2026-12-13). Only titles were read, so no result from them is claimed here.

## What it changes in the map
Keep the physics: density, bottlenecks and contact forces kill people in crowds. Drop the psychology: the paper assumes mass panic rather than showing it. Crush deaths should be filed under crowd dynamics and venue design, not under irrational crowds.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[agent-based-models]], [[crowd-crush]], [[crowd-density-and-flow]], [[panic-myth]]; claims [[crowd-crushes-come-from-density-not-panic]], [[dense-crowds-move-collectively-without-intent]]; other file `methods/simulation.md`.
