---
id: edelmann-2026-stadium-crushes
type: source-note
title: "Global spatiotemporal analysis identifies patterns of fatal crowd crush disasters in stadiums from 1979 to 2025"
authors: ["Edelmann, Dóra"]
year: 2026
venue: "Scientific Reports (published 5 December 2026)"
doi_or_url: 10.1038/s41598-026-78422-4
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41598-026-78422-4
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: dataset
independence_group:
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-19
review:
  verdict: minor
  date: 2026-12-13
  signoff:
    - verdict: minor
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "OpenAlex abstract re-fetched; Crossref confirms title, single author, Scientific Reports, published 5 December 2026, CC BY-NC-ND, no volume yet. 67 incidents, 1,470 deaths, 88% under 20,000 US dollars GDP per capita, 1950-1990 facilities, football before 2000 and multi-purpose above half, inflow control most frequent, p > 0.20 and p > 0.15, N = 67, 67 and 44: all match."
      fixes:
        - "Thesis and map section said operational failures 'matter more'. The abstract reports operational factors as significant in some model specifications only. Both sentences narrowed to what the abstract says."
librarian_wording_r6b:
  date: 2026-12-19
  agent: librarian
  check: "Each pair rewords one sentence that shared a run of 7 or more tokens with the OpenAlex abstract. No number, name, scope or meaning was changed. Abstract re-fetched from OpenAlex on 2026-12-19 and the run check re-run."
  changed:
    - before: "- GDP per capita (p > 0.20) and facility age (p > 0.15) did not predict severity in any model (N = 67, 67 and 44)."
      after: "- Neither facility age (p > 0.15) nor GDP per capita (p > 0.20) predicted severity in any model (N = 67, 67 and 44)."
---
## Thesis
Fatal stadium crushes cluster in poorer countries, but national wealth and stadium age do not predict how deadly a crush is. Operational factors, such as conflict and blocked escape routes, were significant in some model specifications but not in all.

## Method
Retrospective statistical analysis of fatal stadium crushes from 1979 to 2025, drawn from a database the abstract calls TBDCA. Incidents were coded by facility age, national GDP per capita, event type and incident category (for example inflow control, exit blockage, conflict). Severity was modelled with robust quantile regression under several denominators and subsets. Abstract read on OpenAlex; the Crossref record (https://api.crossref.org/works/10.1038/s41598-026-78422-4) has no abstract and no volume yet.

## Key findings
From the abstract.
- 67 fatal incidents with 1,470 deaths.
- 88% of the deaths were in countries with GDP per capita under 20,000 US dollars.
- More fatal incidents occurred in facilities built in 1950 to 1990.
- Football dominated until 2000; multi-purpose use now accounts for more than half of incidents.
- Poor inflow control was the most common category, especially in Africa, but its crowd-adjusted severity was not higher than that of exit blockage.
- Neither facility age (p > 0.15) nor GDP per capita (p > 0.20) predicted severity in any model (N = 67, 67 and 44).

## Replication and critique
- Single author; no comment or retraction found on OpenAlex (2026-12-13).
- A sample of fatal events only, so it can describe severity among disasters but not the risk of a disaster. With 67 events, power to detect predictors is low; a non-significant p-value is not evidence of no effect.
- The database is named only by its acronym in the abstract; its coverage was not checked.
- Comparable in scope to [[feliciani-2023-crowd-accident-trends]] (different team, all venue types).
- It does not code the time from first warning to stopping inflow, so it does not test that interval.

## What it changes in the map
Consistent with the view that crush severity turns on operations (exits, inflow, conflict) more than on wealth or old buildings, but the operational effects held only in some models and power is low.

## Cards that depend on it
Crowd crushes from density. Crowd safety engineering. Frontier file hypothesis-warning-to-stop-interval.
