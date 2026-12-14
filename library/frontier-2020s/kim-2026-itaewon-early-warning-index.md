---
id: kim-2026-itaewon-early-warning-index
type: source-note
title: "A behavioral early-warning index for crowd-crush risk in confined pedestrian corridors: A simulation study of the 2022 Itaewon disaster"
authors: ["Kim, Seong-Wook", "Adhikari, Manik Das", "Song, Moon-Soo", "Park, Seunghee", "Yum, Sang-Guk"]
year: 2026
venue: "Developments in the Built Environment, 28, 101052"
doi_or_url: 10.1016/j.dibe.2026.101052
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.dibe.2026.101052
verified_on: 2026-12-13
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
  verdict: pass
  date: 2026-12-14
  scope: "re-sign after the librarian wording fix requested by gate 5 red-team round 2"
  checked:
    - "OpenAlex W7214095012 (verified_via) re-opened: title, five authors, Developments in the Built Environment 28, 101052, gold open access, is_retracted false, cited_by_count 0. Crossref: journal-article, issued 2026-12, no abstract, no update-to."
    - "Every number and statement checked against the abstract: 1:1 corridor, transit and floating-population inputs, 9.48 plus or minus 0.59 agents per square metre, 22:17 against 22:15, Individual Control Index, four indicators, 25 simulations, out-of-sample operating points, fourth of five, AUC 0.92 and 0.74, three-quarters of cells, approaches finding under a mechanical criterion."
    - "7-word scan of the whole body against the abstract: no shared run. The wording fix resolved the non-blocking round 2 request. No quotes."
    - "evidence_type primary-study and empty independence_group are right. No retraction, correction or comment found."
  history:
    - verdict: minor
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "OpenAlex abstract re-fetched: five authors, Developments in the Built Environment 28, 101052, gold open access. 1:1 corridor, 9.48 plus or minus 0.59 agents per square metre, 22:17 against 22:15, the Individual Control Index, 25 simulations, fourth of five, AUC 0.92 and 0.74, three-quarters of cells, and the approaches finding all match."
      fixes:
        - "Replication and critique said the paper 'agrees with' the event record that danger built for hours. The abstract says nothing about hours; that point comes from liang-2024 alone. Reworded to 'complements'."
wording_fix:
  date: 2026-12-14
  agent: librarian
  reason: "Gate 5 red-team round 2, non-blocking request: remove 7-word runs shared with the abstract."
  opened: "https://api.openalex.org/works/doi:10.1016/j.dibe.2026.101052 (abstract re-read 2026-12-14)"
  changes:
    - "Key findings bullets 1, 3, 4 and 5 and one Method sentence reworded; facts and numbers unchanged. A 7-word scan of the whole note against the abstract now finds no shared run."
---
## Thesis
Density tells you that a crowd is dangerous, not where or when people lose control. Density and pressure alarms work in open approaches but lose their value inside a narrow corridor, so warning should happen before the crowd enters it.

## Method
Simulation. The authors rebuilt the 2022 Itaewon alley in Seoul at full scale and fed an agent model with measured public-transport flows and counts of people present in the district. They proposed an "Individual Control Index" that tracks loss of the ability to move as intended, and compared it with four established indicators over 25 simulation runs, with alarm thresholds fixed out of sample. Abstract read on OpenAlex; the Crossref record (https://api.crossref.org/works/10.1016/j.dibe.2026.101052) has no abstract. Issue date December 2026.

## Key findings
From the abstract.
- The simulation matched the observed maximum density (9.48 plus or minus 0.59 agents per square metre) and the time of maximum load (22:17 in the model, 22:15 on record).
- Pooled over the whole site, the new index ranked fourth of five indicators.
- In the open streets leading to the alley, density and pressure alarms scored high, at AUC 0.92. Inside the narrow corridor their AUC dropped to 0.74.
- By the time the corridor reached the load seen in the disaster, roughly three cells in four were already in danger, so an alarm there added little.
- In the open streets, the new index beat the other four when danger was judged by a mechanical criterion.

## Replication and critique
- Simulation of one event, calibrated to it; the warning comparison is not tested on real sensor data. No comment or retraction found on OpenAlex (2026-12-13).
- The authors' own index did not win overall, which they report plainly.
- Complements the event record in [[liang-2024-seoul-crowd-crush]], which shows danger building for hours before the crush; this paper's abstract does not address timing beyond peak loading. Bears on the warning claims around [[gu-2025-collective-oscillations]]: a signal read inside the jam may come too late.

## What it changes in the map
Location matters for early warning. Sensors and alarms belong at the approaches and inflow points, not only at the pinch point.

## Cards that depend on it
Crowd crushes from density. Early warning of crowd danger. Crowd safety engineering. Frontier file hypothesis-oscillation-onset-warning.
