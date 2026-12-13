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
last_checked: 2026-12-13
review:
  verdict: minor
  date: 2026-12-13
  signoff:
    - verdict: minor
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "OpenAlex abstract re-fetched: five authors, Developments in the Built Environment 28, 101052, gold open access. 1:1 corridor, 9.48 plus or minus 0.59 agents per square metre, 22:17 against 22:15, the Individual Control Index, 25 simulations, fourth of five, AUC 0.92 and 0.74, three-quarters of cells, and the approaches finding all match."
      fixes:
        - "Replication and critique said the paper 'agrees with' the event record that danger built for hours. The abstract says nothing about hours; that point comes from liang-2024 alone. Reworded to 'complements'."
---
## Thesis
Density tells you that a crowd is dangerous, not where or when people lose control. Density and pressure alarms work in open approaches but lose their value inside a narrow corridor, so warning should happen before the crowd enters it.

## Method
Simulation. The authors rebuilt the 2022 Itaewon alley in Seoul at full scale and drove an agent model with measured transit and floating-population data. They proposed an "Individual Control Index" that tracks loss of the ability to move as intended, and compared it with four established indicators over 25 simulation runs, with alarm thresholds fixed out of sample. Abstract read on OpenAlex; the Crossref record (https://api.crossref.org/works/10.1016/j.dibe.2026.101052) has no abstract. Issue date December 2026.

## Key findings
From the abstract.
- The model reproduced the recorded peak density (9.48 plus or minus 0.59 agents per square metre) and the peak-loading time (22:17 against a recorded 22:15).
- Pooled over the whole site, the new index ranked fourth of five indicators.
- Density and pressure measures scored near the ceiling in the open approaches (AUC 0.92) but fell to 0.74 in the narrow corridor.
- At incident loading about three-quarters of corridor cells were already dangerous, so detection there had little meaning.
- In the approaches, the new index was the most accurate under a mechanical danger criterion.

## Replication and critique
- Simulation of one event, calibrated to it; the warning comparison is not tested on real sensor data. No comment or retraction found on OpenAlex (2026-12-13).
- The authors' own index did not win overall, which they report plainly.
- Complements the event record in [[liang-2024-seoul-crowd-crush]], which shows danger building for hours before the crush; this paper's abstract does not address timing beyond peak loading. Bears on the warning claims around [[gu-2025-collective-oscillations]]: a signal read inside the jam may come too late.

## What it changes in the map
Location matters for early warning. Sensors and alarms belong at the approaches and inflow points, not only at the pinch point.

## Cards that depend on it
Crowd crushes from density. Early warning of crowd danger. Crowd safety engineering. Frontier file hypothesis-oscillation-onset-warning.
