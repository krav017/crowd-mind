---
id: liang-2024-seoul-crowd-crush
type: source-note
title: "Unraveling the causes of the Seoul Halloween crowd-crush disaster"
authors: ["Liang, Haoyang", "Lee, Seunghyeon", "Sun, Jian", "Wong, S.C."]
year: 2024
venue: "PLoS ONE, 19(7), e0306764"
doi_or_url: 10.1371/journal.pone.0306764
verified: true
verified_via: https://api.openalex.org/works/doi:10.1371/journal.pone.0306764
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched on OpenAlex: title, authors, year, volume and pages match; no retraction flag. 7.57 and 9.95 pedestrians per square metre, 1,063 and 1,961 N/m and entropy 10.99 are in the abstract."
    - "Full text opened on Europe PMC (PMC11244771) to find the basis of the panic cause."
    - "Cureus editorial doi 10.7759/cureus.68811 opened on OpenAlex."
    - "OpenAlex citing-works search for comment, reply, replication, critique, correction and retraction run on 2026-12-13. Nothing found."
  fixes:
    - "Critique: the guess that panic was read off model indicators is replaced by what the full text says: panic is inferred from emergency calls to the police and then treated as a factor that raises pressure in the model."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "- Simulated average crowd pressure peaked at 1,063 N/m, maximum 1,961 N/m."
      after: "- Simulated crowd pressure: the average peaked at 1,063 N/m, maximum 1,961"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
The 2022 Seoul crush followed from an unusually large crowd, two flows meeting head-on in a narrow street, and what the authors call escalating panic.

## Method
Two parts. An empirical part uses mobile device data and other sources to track how many people were in the area. A modelling part uses a hydrodynamic crowd model to simulate the two-way collision and to test management strategies. Abstract read on OpenAlex. Density and pressure values are model outputs, not measurements.

## Key findings
- Device data show the population in the area rose well above normal in the hours before the crush.
- Simulated average density during the crush: 7.57 pedestrians per square metre, maximum 9.95.
- Simulated crowd pressure: the average peaked at 1,063 N/m, maximum 1,961 N/m.
- Maximum velocity entropy: 10.99.
- The authors name three primary causes: the large population, the two-way collision, and escalating panic.
- Simulated management measures lowered the indicators.

## Replication and critique
No retraction on the record. The paper is the one opened source that lists panic among primary causes of a documented crush. The abstract does not say how panic was measured. The full text (Europe PMC, PMC11244771) gives the basis. The authors infer rising panic from overcrowding calls to the police between 18:34 and 22:11, which reported crushing risk, pushing and falls. They then treat panic as a factor that raises pressure and turbulence in the model. No emotion or flight was measured. Callers asking for crowd control are also evidence of people judging the danger correctly, so the label is an interpretation. Two of the three named causes are density and flow geometry, which agrees with [[helbing-2007-crowd-disasters]] and [[helbing-2012-love-parade]]. An editorial on the same event by a disaster-medicine team (doi 10.7759/cureus.68811, abstract read on OpenAlex) stresses how little official data on the event are available.

## What it changes in the map
Limits the absolute wording that crushes never involve panic: one modelling team does name it. It adds a further event where density and counterflow come first.

## Cards that depend on it
Crowd crushes from density. Counterflow. Panic myth.
