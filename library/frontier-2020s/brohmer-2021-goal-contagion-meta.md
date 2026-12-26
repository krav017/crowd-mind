---
id: brohmer-2021-goal-contagion-meta
type: source-note
title: "Do Behavioral Observations Make People Catch the Goal? A Meta-Analysis on Goal Contagion"
authors: ["Brohmer, Hilmar", "Eckerstorfer, Lisa V.", "van Aert, Robbie C. M.", "Corcoran, Katja"]
year: 2021
venue: "International Review of Social Psychology, 34(1), 3"
doi_or_url: 10.5334/irsp.428
verified: true
verified_via: https://api.openalex.org/works?per-page=3&search=goal%20contagion%20meta-analysis%20Brohmer
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group: graz-goal-contagion
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record and abstract re-fetched on OpenAlex by DOI; 48 effects, 4,751 participants, g = 0.30 [0.21, 0.40] and selection-model g = 0.15 [-0.02, 0.32] all match"
    - "no change to the text"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
Goal contagion is the idea that seeing someone pursue a goal makes the observer infer that goal and then pursue it too. Pooled across experiments, the effect is small, and it may be about half as large as published once publication bias is taken into account.

## Method
A meta-analysis of experiments that compared a condition showing goal-directed behaviour with a control condition. The authors searched 4 databases plus citing literature. They included 48 effects covering 4,751 participants; the sources were registered reports and studies both published and unpublished. They ran several publication-bias tests and moderator tests.

## Key findings
- Summary effect: g = 0.30, 95% CI 0.21 to 0.40.
- A selection model that corrects for publication bias gave g = 0.15, 95% CI -0.02 to 0.32. That interval includes zero.
- No moderator was detected, including how the behaviour was presented and what the control condition was.
- The authors conclude the effect may hold for some people and call for open-science practices in this area.

## Replication and critique
- No retraction flag in OpenAlex or Crossref.
- Members of the same team ran new experiments and found no goal contagion: [[corcoran-2020-goal-contagion-null]]. The two notes are not independent of each other.
- Scope limit: goal contagion covers goals such as earning money or helping. It is a cousin of Girard's claim about desire for objects, not a direct test of it. The object-rating experiment is [[lebreton-2012-mimetic-desires-brain]].

## What it changes in the map
It caps how strongly the map can state that wanting spreads by observation alone. The honest reading is a small effect whose bias-corrected lower bound touches zero. Cards built on [[girard-1961-deceit-desire-novel]] should cite this as the quantitative check.

## Cards that depend on it
Mimetic desire; behavioural contagion; social proof.
