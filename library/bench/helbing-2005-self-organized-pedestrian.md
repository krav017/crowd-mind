---
id: helbing-2005-self-organized-pedestrian
type: source-note
title: "Self-Organized Pedestrian Crowd Dynamics: Experiments, Simulations, and Design Solutions"
authors: ["Helbing, Dirk", "Buzna, Ľuboš", "Johansson, Anders", "Werner, Torsten"]
year: 2005
venue: "Transportation Science, 39(1), 1-24"
doi_or_url: 10.1287/trsc.1040.0108
verified: true
verified_via: https://api.openalex.org/works/doi:10.1287/trsc.1040.0108
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: helbing-crowd-physics
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched by the skeptic; metadata, numbers and wording compared with the opened record (OpenAlex)"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'wording-flags-2 (W44)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1287/trsc.1040.0108 (200): abstract read; it does not mention where obstacles are placed.'
  changed:
  - 'Key findings: "suitably placed" is cut; the abstract says only that obstacles can help.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; OpenAlex abstract: obstacles can help; nothing on placement.", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
librarian_twin_r8: {date: 2026-12-27, changed: "author rule of 2026-12-27 (DECISIONS.md): independence_group set to the label of the other three Helbing papers and stated in the text; author lists and author IDs opened today at OpenAlex; deps line lists the citing files"}
skeptic_twin_r8: {date: 2026-12-27, checked: "OpenAlex author lists opened for this note and the notes it is joined to: same first author, link right under the author rule; joined unit recomputed with the validator's functions, no solid grade touched, and no citing card or claim states a count that turns false. Dependents list checked. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
The shape of a walkway changes how a crowd organises itself, so geometry is a safety tool. Experiments plus calibrated simulation can tell designers which shapes keep flow smooth and pressure low.

## Method
Video-recorded experiments on pedestrian flow in corridors, at bottlenecks and at intersections. The recordings were used to calibrate simulation models, and the models were then used to propose design changes. Abstract read on OpenAlex. Numbers of participants and runs are not given there.

## Key findings
- Geometry affects not only capacity but also the distribution of time gaps between walkers, which the authors read as a sign of self-organisation.
- Obstacles can make flow patterns more stable and more fluid. The abstract does not say where they have to stand.
- Crossing flows can be improved by using the stripes that crossing streams form on their own.
- Wider egress routes in stadiums, theatres and lecture halls are recommended, to cut waiting at the back and shock waves driven by impatience.
- Zigzag layouts and columns are proposed to lower pressure in a crowd the authors call panicking.
- Applications named: passenger ship evacuation and pilgrim flows on the Jamarat bridge.

## Replication and critique
No retraction (OpenAlex record). The obstacle proposal has weak empirical backing. The review [[shiwakoti-2019-obstacle-near-exit]] finds large uncertainty about when an obstacle helps and little verification with people. The panic framing is rejected by [[haghani-2019-panic-irrationality-herding]]. Many design claims rest on simulation, in the line of [[helbing-2000-escape-panic]]. Helbing is first author of that paper, of [[helbing-2007-crowd-disasters]] (with Johansson, as here) and of [[helbing-2012-love-parade]]; these notes carry one group label and count as one independent unit.

## What it changes in the map
It is the founding statement of design-led crowd safety: change the venue, not the people. Treat widening of egress routes as well supported in spirit and the obstacle and zigzag ideas as proposals.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): card [[crowd-safety-engineering]].
