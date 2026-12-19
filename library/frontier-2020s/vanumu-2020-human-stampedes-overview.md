---
id: vanumu-2020-human-stampedes-overview
type: source-note
title: "Human stampedes at mass gatherings: An overview"
authors: ["Vanumu, Lakshmi Devi", "Laxmikant, Kumar", "Rao, K. Ramachandra"]
year: 2020
venue: "Collective Dynamics, 5, A83"
doi_or_url: 10.17815/cd.2020.83
verified: true
verified_via: https://api.openalex.org/works/doi:10.17815/cd.2020.83
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: dataset
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched on OpenAlex: title, authors, year, volume and pages match; no retraction flag. Crossref confirms the author names. 137 events, 1883 to 2017, 64%, 51%, 27%, 23%, 21% and 35% are in the abstract."
    - "OpenAlex citing-works search for comment, reply, replication, critique, correction and retraction run on 2026-12-13. Nothing found."
  redteam:
    - "2026-12-13 Phase 5 red-team, from scratch: minor. Crossref (CC BY 4.0, online 12 August 2020, no update-to) and OpenAlex (is_retracted false) re-fetched; title, three authors, Collective Dynamics 5, A83 and DOI match. Full text opened (collective-dynamics.eu, article A83): a three-page paper from the PED2018 conference proceedings. All six percentages and 137, 1883 and 2017 confirmed. Fixes: 'deadly' dropped from the Thesis (the paper does not say every listed event had deaths); 'sources are mostly reports' replaced by the paper's list (reports, journal papers, web searches); one trigger per event now located in Table 1; the fire share is not given as a number, so 'a large remainder' for rumours and fire narrowed to rumours at 21%; coding rules and second coder are absent from the full text, not only the abstract. frontier/review.md line 241 called all four databases press-based; this one is not, and the line was narrowed. OpenAlex citing works (11): nothing relevant."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "Each was assigned a triggering factor: rumours, fire, structural failure, narrow passage,"
      after: "Each was assigned a triggering factor: overcrowding, narrow passage, structural failure, fire,"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
A list of 137 crowd incidents over 134 years can be sorted by trigger. Physical squeeze points and overcrowding account for the largest shares of deaths, but rumours are a substantial trigger too, and fire appears among the triggers.

## Method
The authors compiled 137 incidents worldwide from 1883 to 2017 with event type, place, deaths, injuries, probable reason and type of source. Each was assigned a triggering factor: overcrowding, narrow passage, structural failure, fire, rumours or other. Shares of deaths and injuries were then tallied. Abstract read on OpenAlex; the full text was opened at collective-dynamics.eu. It is a three-page paper from the PED2018 conference proceedings. Data came from reports, journal papers and web searches. Table 1 lists one trigger per event.

## Key findings
- Religious gatherings: 64% of all deaths and 51% of injuries.
- Narrow passage: about 27% of deaths.
- Overcrowding: 23% of deaths and 35% of injuries.
- Rumours: 21% of deaths.
- Incidents have become more frequent since 1980.

## Replication and critique
No retraction on the record. This is a team in India outside the groups already in the library, and it is the only opened source that tallies deaths by trigger across many events. Read with care. Narrow passage plus overcrowding give about half of deaths; rumours, where a perceived threat sets people moving, give 21%. The share for fire is shown only in a chart, not as a number. A trigger is not a mechanism of death: a rumour can start movement and density can still do the killing, as [[barr-2023-bethnal-green]] argues for one case. The categories overlap, the coding rules are not given in the paper, and no second coder is mentioned. The authors use the word stampede throughout. Compare [[hsieh-2009-human-stampedes-epidemiology]] and [[feliciani-2023-crowd-accident-trends]].

## What it changes in the map
First counted shares by trigger. Supports density and layout as the largest single class. Also shows that threat-triggered rushes are not rare, so the claim should say what kills, not what starts the movement.

## Cards that depend on it
Crowd crushes from density. Base rates of crowd disasters. Rumour as trigger.
