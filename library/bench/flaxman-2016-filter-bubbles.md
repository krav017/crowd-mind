---
id: flaxman-2016-filter-bubbles
type: source-note
title: "Filter Bubbles, Echo Chambers, and Online News Consumption"
authors: ["Flaxman, Seth", "Goel, Sharad", "Rao, Justin M."]
year: 2016
venue: "Public Opinion Quarterly, 80(S1), 298-320"
doi_or_url: 10.1093/poq/nfw006
verified: true
verified_via: https://api.openalex.org/works?search=Filter%20bubbles%2C%20echo%20chambers%2C%20and%20online%20news%20consumption&per-page=1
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
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "- The vast majority of online news consumption was direct visits to"
      after: "- Direct visits to the home pages of favoured, typically mainstream, outlets"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
Social networks and search engines push readers slightly apart ideologically and, at the same time, show them more of the other side. Both effects are modest, because most news reading is direct visits to mainstream sites.

## Method
Observational study of web-browsing histories for 50,000 United States users who regularly read online news. The authors compared articles reached through social networks and search with articles reached directly. Record and abstract opened on OpenAlex.

## Key findings
- Social and search channels were associated with greater mean ideological distance between individuals.
- The same channels were associated with more exposure to material from a reader's less preferred side.
- Direct visits to the home pages of favoured, typically mainstream, outlets made up the vast majority of news consumption online.
- The effects in both directions were modest.

## Replication and critique
No retraction (OpenAlex). The sample is regular online news readers, not all internet users. The associations are not causal. A later independent browsing study, [[guess-2021-online-media-diets]], found the same moderate diets. Platform data in [[gonzalez-bailon-2023-ideological-segregation]] show stronger segregation inside Facebook.

## What it changes in the map
It gives evidence for both sides in one dataset and sizes them as small. It is a core source for grading the echo chamber claim as contested or weaker.

## Cards that depend on it
Echo chambers and selective exposure. Algorithms versus self-selection, see also [[bakshy-2015-ideologically-diverse-news]].
