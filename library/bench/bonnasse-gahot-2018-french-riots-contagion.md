---
id: bonnasse-gahot-2018-french-riots-contagion
type: source-note
title: "Epidemiological modelling of the 2005 French riots: a spreading wave and the role of contagion"
authors: ["Bonnasse-Gahot, Laurent", "Berestycki, Henri", "Depuiset, Marie-Aude", "Gordon, Mirta B.", "Roché, Sebastian", "Rodríguez, Nancy", "Nadal, Jean-Pierre"]
year: 2018
venue: "Scientific Reports, 8(1), 107"
doi_or_url: 10.1038/s41598-017-18093-4
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41598-017-18093-4
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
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
    - "Re-fetched https://api.openalex.org/works/doi:10.1038/s41598-017-18093-4: title, seven authors, year, journal, volume 8, article 107 match; open access; not retracted. Abstract supports every finding. The only quantity, about three weeks, is in the abstract."
    - "evidence_type primary-study is honest: one model fitted to one riot wave. No published failed replication or formal critique found; the note already states the single-wave fit, the police-record data and the missing police-interaction term."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "... inside each city and between cities, through geographic proximity or media."
      after: "... inside each city and, through media or geographic proximity, between cities."
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
The 2005 French riots spread like an epidemic. A contagion model with few parameters and one measure of neighbourhood deprivation reproduces where and when rioting occurred.

## Method
The authors obtained daily national police data on riot events. They fitted an epidemic-type model with contagion inside each city and, through media or geographic proximity, between cities. The riots lasted about three weeks and began in a poor suburb of Paris. Counts of events and municipalities are not in the abstract and are not verified here.

## Key findings
- The model matches the full pattern of the riots in space and time, day by day.
- Riot activity moved as a wave outward from Paris although rioters themselves did not travel.
- Geographic closeness drove the spread strongly, even though news was available everywhere at once.
- Deprivation set how susceptible each place was.

## Replication and critique
OpenAlex flags no retraction. The fit is to a single riot wave, and no out-of-sample forecast is reported in the abstract. The data are police records, so they count what police logged. The model has no term for police action or for the meaning of events to participants. [[drury-2020-riot-diffusion]] studies spread in the 2011 English riots and argues that identity and empowerment explain who joins, which a bare contagion term leaves out. [[tiratelli-2021-riot-patterns]] finds police intervention a frequent starting point across hundreds of British riots.

## What it changes in the map
It is the strongest quantitative rival to interaction accounts of escalation. Escalation between places can be predicted from proximity and deprivation alone. Escalation inside one event, between crowd and police, is not addressed.

## Cards that depend on it
Riot escalation. Riot diffusion.
