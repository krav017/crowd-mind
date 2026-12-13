---
id: allen-2024-vaccine-skeptical-facebook
type: source-note
title: "Quantifying the impact of misinformation and vaccine-skeptical content on Facebook"
authors: ["Allen, Jennifer", "Watts, Duncan J.", "Rand, David G."]
year: 2024
venue: "Science, 384(6699), eadk3451"
doi_or_url: 10.1126/science.adk3451
verified: true
verified_via: https://api.crossref.org/works/10.1126/science.adk3451
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: primary-study
independence_group:
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-13
---
## Thesis
During the 2021 COVID-19 vaccine rollout, content flagged by fact-checkers did less total harm to vaccination intentions on Facebook than unflagged, mostly mainstream stories that raised doubts about vaccines. Flagged items were more persuasive per view but were seen far less.

## Method
Record opened at Crossref (https://api.crossref.org/works/10.1126/science.adk3451): Allen, Watts and Rand; Science volume 384 issue 6699, article eadk3451, 31 May 2024; no update or retraction notice. OpenAlex (https://api.openalex.org/works/doi:10.1126/science.adk3451, W4399167792) agrees, is_retracted false; PubMed ID 38815040 (Europe PMC search). Abstract read on Crossref and OpenAlex. The Science version of record was not opened (paywalled). Located details below come from the authors' open working paper on OSF (https://osf.io/nwsqa/download, the green copy OpenAlex lists, marked last updated 20 May 2024). That copy may differ in places from the published article.

Design, from the abstract. Two lab survey experiments (total N = 18,725) measured how single vaccine-related items changed stated willingness to be vaccinated. Crowd ratings and machine learning then predicted the effect of each of 13,206 vaccine-related URLs, and these predictions were weighted by how often each URL was viewed by US Facebook users (about 233 million).

## Key findings
From the abstract:
- Unflagged vaccine-skeptical content is estimated to have done 46 times the harm of fact-checker-flagged misinformation.
- Per view, a flagged item cut intentions by significantly more than an unflagged one, but few people saw flagged items.
- Unflagged stories about rare deaths after vaccination were among the most-viewed stories on Facebook.

From the OSF working paper (not the published version):
- Study 1 (section on persuasive effects of COVID-19 vaccine (mis)information): 8,603 US participants; seeing one debunked misinformation item lowered stated willingness to vaccinate by 1.5 percentage points on average. Effects varied widely by item.
- Study 2 (same section): 10,122 participants rated 90 high-engagement vaccine articles from Facebook.
- Exposure (section Exposure to COVID-19 vaccine (mis)information on Facebook): URLs posted in the first three months of 2021 drew 2.7 billion views; flagged misinformation drew 8.7 million, about 0.3%; domains rated low-credibility drew 5.1%. The single most-viewed URL, a mainstream newspaper story about a doctor who died after vaccination, reached 54.9 million people.
- Total impact (Discussion): all vaccine-skeptical and flagged content together is estimated to have lowered intentions by 2.3 percentage points per US Facebook user. The authors translate this into roughly 3 million fewer vaccinated people, under an assumption that real uptake moves at 60% of the change in stated intention.

## Replication and critique
OpenAlex is_retracted false. No formal comment or reanalysis was found (OpenAlex search of citing works, queries "comment", "critique", "reanalysis", 2026-12-13). No replication found.

Limits. The impact estimate is a model chain: lab effects on stated intention, generalised to unseen URLs by crowd ratings and machine learning, then multiplied by view counts that carry differential-privacy noise. Each link adds error. Intentions are not vaccinations. The exposure data count URL views only, not posts, videos or groups without links. The 3 million figure depends on an assumed 60% pass-through. The study does not separate persuasion from selection: people already hesitant may have sought out the stories.

## What it changes in the map
It moves attention from false content to true-but-misleading content from mainstream outlets, and it shows why exposure must be multiplied by per-view effect. It fits [[budak-2024-misinformation-harms]] on low average exposure to false content, and it supports [[hypothesis-fact-check-selection-spread-gap]] in the narrow sense that what fact-checkers flag is not what carries most impact.

## Cards that depend on it
None yet. Candidate: [[misinformation-spread]].
