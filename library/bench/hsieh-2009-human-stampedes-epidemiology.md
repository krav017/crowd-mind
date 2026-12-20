---
id: hsieh-2009-human-stampedes-epidemiology
type: source-note
title: "Epidemiological Characteristics of Human Stampedes"
authors: ["Hsieh, Yu-Hsiang", "Ngai, Ka Ming", "Burkle, Frederick M.", "Hsu, Edbert B."]
year: 2009
venue: "Disaster Medicine and Public Health Preparedness, 3(4), 217-223"
doi_or_url: 10.1097/dmp.0b013e3181c5b4ba
verified: true
verified_via: https://api.openalex.org/works/doi:10.1097/dmp.0b013e3181c5b4ba
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: dataset
independence_group: 
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched on OpenAlex: title, authors, year, volume and pages match; no retraction flag. 215 events, 7,069 deaths in 213 events and at least 14,078 injuries in 179 events are in the abstract."
    - "Companion review doi 10.1097/dmp.0b013e3181c5b494 exists on OpenAlex with no abstract, as the note says."
    - "OpenAlex citing-works search for comment, reply, replication, critique, correction and retraction run on 2026-12-13. Nothing found."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "- Higher median deaths in the Middle East, in developing countries, outdoors"
      after: "- Higher median deaths outdoors, in developing countries, in the Middle East"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_fix_r6y:
  date: 2026-12-20
  agent: librarian
  answers: "Coordinator brief r6y: Yang 2024 wrongly called press-based"
  basis: "Source split read in yang-2024-crowd-disaster-database, Method, Sources paragraph (paper section 4.1, pp. 5 to 6). This note's own Method (LexisNexis and English-language news sites) is unchanged."
  changes:
    - old_gist: "One of three press-based databases from different teams (counting Yang 2024)."
      new_gist: "One of three databases that rest wholly or mainly on news; Yang 2024 is mainly news (246 of 293 incidents), with 47 from Wikipedia and a crowd-safety website."
      location: "What it changes in the map, last sentence (body line 58 before this fix)"
  wording_check: "New text written in own words; numbers only from the Yang note's Sources paragraph."
---
## Thesis
Deadly crowd incidents can be studied like a disease: counted from news sources and regressed on setting. Place and setting predict the death toll.

## Method
LexisNexis search followed by searches of English-language news sites for events from 1980 to 2007. Recorded: date, country, region, time, event type, location, mechanism, crowd size, injuries, deaths. Rank tests and multivariate regression on the number of deaths. Abstract read on OpenAlex.

## Key findings
- 215 events from 1980 to 2007.
- 7,069 deaths across 213 events with death data; at least 14,078 injuries across 179 events.
- Higher median deaths outdoors, in developing countries, in the Middle East and at religious events.
- In the multivariate model, developing-country setting and outdoor location went with more deaths.
- Sport, religious, music and political events, and one-directional crowd movement, also went with more deaths.

## Replication and critique
No retraction on the record. A companion systematic review by the same team (doi 10.1097/dmp.0b013e3181c5b494) is on Crossref and OpenAlex without an abstract and was not read. News-based counts miss small and remote events, and English-only sources add bias. The study predicts how many die, not why a crush starts, and it did not code crowd emotion or panic. So it cannot test panic against density. What it does show is that setting variables carry signal, which fits a design and management account. [[feliciani-2023-crowd-accident-trends]] and [[yang-2024-crowd-disaster-database]] are later databases by other teams with similar patterns.

## What it changes in the map
An early, independent, counted dataset. Structural setting predicts severity. Useful for base rates and as one of three databases from different teams that rest wholly or mainly on news. This one and [[feliciani-2023-crowd-accident-trends]] are drawn from news reports; [[yang-2024-crowd-disaster-database]] took 246 of its 293 incidents from a news archive and 47 from Wikipedia and a crowd-safety website.

## Cards that depend on it
Crowd crushes from density. Base rates of crowd disasters.
