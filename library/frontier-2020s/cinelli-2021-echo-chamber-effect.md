---
id: cinelli-2021-echo-chamber-effect
type: source-note
title: "The echo chamber effect on social media"
authors: ["Cinelli, Matteo", "De Francisci Morales, Gianmarco", "Galeazzi, Alessandro", "Quattrociocchi, Walter", "Starnini, Michele"]
year: 2021
venue: "Proceedings of the National Academy of Sciences, 118(9), e2023301118"
doi_or_url: 10.1073/pnas.2023301118
verified: true
verified_via: https://api.openalex.org/works?search=The%20echo%20chamber%20effect%20on%20social%20media&per-page=1
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: quattrociocchi-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
    - "red-team 2026-12-13: one finding reworded (it tracked the abstract word for word); the algorithm finding softened, because the abstract presents platform design as a likely influence, not as a tested cause"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "Comparative observational analysis of more than 100 million pieces of content on"
      after: "Comparative observational analysis. The data are over 100 million pieces of content"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
On controversial topics, users of Facebook and Twitter sort into like-minded clusters and pass information mostly within them. The degree of sorting depends on the platform.

## Method
Comparative observational analysis. The data are over 100 million pieces of content on controversial topics, such as gun control, abortion and vaccination, taken from Reddit, Twitter, Facebook and Gab. Echo chambers were measured by homophily in interaction networks and by bias in diffusion toward like-minded peers. Record and abstract opened on OpenAlex.

## Key findings
- On Facebook and Twitter, most interaction took place inside clusters of like-minded users.
- News consumption was more segregated on Facebook than on Reddit.
- The paper frames platform differences in interaction design and feed algorithms as likely influences on echo chambers. The abstract does not report a test that isolates them as the cause.
- The abstract gives no segregation scores.

## Replication and critique
No retraction (OpenAlex). This is the strongest supporting source for the echo chamber claim, with a clear scope limit. The sample is content on contested topics, so it describes people who engage with those topics, not the typical user. That is the librarian's reading of the design. It measures who interacts with whom, not what a typical user reads. Browsing and survey studies of whole populations find far less enclosure: [[guess-2021-online-media-diets]], [[dubois-2018-echo-chamber-overstated]], [[eady-2019-political-bubbles]]. Same lab as [[cinelli-2020-covid-infodemic]].

## What it changes in the map
It shows echo chambers are real among active participants in controversial debates. It does not show that most users are in one.

## Cards that depend on it
Echo chambers and selective exposure. Homophily and clustering, see also [[weng-2013-virality-community]].
