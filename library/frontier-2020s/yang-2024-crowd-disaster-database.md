---
id: yang-2024-crowd-disaster-database
type: source-note
title: "Characteristics of crowd disaster: Database construction and pattern identification"
authors: ["Yang, Xiangmin", "Liu, Yuelin", "Majumdar, Arnab", "Grass, Emilia", "Ochieng, Washington"]
year: 2024
venue: "International Journal of Disaster Risk Reduction, 111, 104653"
doi_or_url: 10.1016/j.ijdrr.2024.104653
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.ijdrr.2024.104653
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
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched on OpenAlex: title, authors, year, volume and pages match; no retraction flag. 293 disasters, 1989 to 2021 and nine clusters are in the abstract."
    - "Frontiers in Public Health doi 10.3389/fpubh.2025.1555735 opened on OpenAlex: 209 cases, clustering by organisational pattern."
    - "OpenAlex citing-works search for comment, reply, replication, critique, correction and retraction run on 2026-12-13. Nothing found."
librarian_wording_r6b:
  date: 2026-12-19
  agent: librarian
  check: "Each pair rewords one sentence that shared a run of 7 or more tokens with the OpenAlex abstract. No number, name, scope or meaning was changed. Abstract re-fetched from OpenAlex on 2026-12-19 and the run check re-run."
  changed:
    - before: "- 293 crowd disasters from 1989 to 2021."
      after: "- 293 crowd disasters, dated 1989 to 2021."
---
## Thesis
Crowd disasters fall into a small number of recurring types, each a combination of setting and crowd-movement features. Knowing the type tells an organiser which causes to target.

## Method
The authors built a database with strict inclusion rules and defined characteristics, drawn from earlier reviews and a case study of the 2014 Shanghai crush. The main source was the Factiva news archive plus internet sources. A data-quality procedure was applied. K-Modes cluster analysis grouped the events. Abstract read on OpenAlex.

## Key findings
- 293 crowd disasters, dated 1989 to 2021.
- Nine clusters, each treated as a distinct type of disaster.
- The abstract does not list the clusters or the share of events with each causal factor.

## Replication and critique
No retraction on the record. The team is at Imperial College London, outside the groups already cited. This is the nearest match found to the systematic coding of many disasters that the grading note asks for. It does not close the gap, for three reasons visible in the abstract: the source is news, not primary records; the output is a typology, not a rating of density against behaviour; and no dominance finding is reported. The full text may hold per-factor counts and should be read. A 2025 study in Frontiers in Public Health coded 209 overcrowding cases by organisational pattern (doi 10.3389/fpubh.2025.1555735, abstract read on OpenAlex); it also clusters and does not rank causes.

## What it changes in the map
Third independent press-based database, after [[hsieh-2009-human-stampedes-epidemiology]] and [[feliciani-2023-crowd-accident-trends]]. Shows the field is converging on systematic coding. No pooled test of panic against density yet.

## Cards that depend on it
Crowd crushes from density. Base rates of crowd disasters. Forecasting crowd risk.
