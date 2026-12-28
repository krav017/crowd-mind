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
independence_group: allen-watts-misinformation
shares_authors_with: [allen-2020-fake-news-ecosystem]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: minor
  date: 2026-12-13
  checks:
    - "Record re-fetched at Crossref (Allen, Watts, Rand; Science 384(6699) eadk3451, 31 May 2024, no update notice) and OpenAlex (W4399167792, is_retracted false). Abstract matches: N = 18,725, 13,206 URLs, about 233 million users, 46-fold, flagged content more harmful per view but little seen, rare-death stories among the most viewed."
    - "OSF working paper re-opened (https://osf.io/nwsqa/download, 'Last Updated: 5/20/24'). Checked at location: Study 1 N = 8,603, 1.5 points (p = .00004); Study 2 N = 10,122 and 90 articles; 13,206 URLs from the first 3 months of 2021; 8.7 million views, 0.3% of 2.7 billion, 5.1% for low-credibility domains; 54.9 million for the Chicago Tribune story; 2.3 points per user (Discussion; -2.28 points in the harm section); about 3 million people under the 60% assumption; differential-privacy noise."
    - "Retraction and comment search: all 247 citing works in OpenAlex screened by title (two pages); no comment, reanalysis or failed replication."
    - "Close wording: 7-word runs shared with the working paper are section titles used as locators."
  fixes:
    - "The selection limit was stated as an unsourced speculation. Reworded as the gap between assigned and chosen exposure, with the paper's own test that the Study 1 effect did not vary by prior intention."
    - "Added the time gap the authors list as their first limitation: view data from early 2021, experiments in mid-2022."
librarian_wording_p8: {date: 2026-12-20, runs: 4, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. The two reworded section labels were checked against the cached OSF working paper: both sections sit under its heading Method and Results.", verdict: pass}
librarian_twin_r8: {date: 2026-12-27, changed: "author rule of 2026-12-27 (DECISIONS.md): link set to allen-2020 (Allen and Watts on both), stated in the text; own group label added, because the bare surname tied this note to a paper by Franklin Allen; author lists and author IDs opened today at OpenAlex"}
skeptic_twin_r8: {date: 2026-12-27, checked: "Author lists opened at OpenAlex: Jennifer Allen first and Watts on both; the join to Franklin Allen's paper is gone. Citing files name no wrong count. wording_check offline: 0 prose hits", verdict: pass}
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
- Study 1 (the results section on how persuasive vaccine (mis)information is): 8,603 US participants; seeing one debunked misinformation item lowered stated willingness to vaccinate, on average by 1.5 percentage points. Effects varied widely by item.
- Study 2 (same section): 10,122 participants rated 90 high-engagement vaccine articles from Facebook.
- Exposure (the results section on what Facebook users saw of vaccine (mis)information): URLs posted in the first three months of 2021 drew 2.7 billion views; flagged misinformation drew 8.7 million, about 0.3%; domains rated low-credibility drew 5.1%. The single most-viewed URL, a mainstream newspaper story about a doctor who died after vaccination, reached 54.9 million people.
- Total impact (Discussion): all vaccine-skeptical and flagged content together is estimated to have lowered intentions, per US Facebook user, by 2.3 percentage points. The authors translate this into roughly 3 million fewer vaccinated people, under an assumption that real uptake moves at 60% of the change in stated intention.

## Replication and critique
OpenAlex is_retracted false. No formal comment or reanalysis was found (OpenAlex search of citing works, queries "comment", "critique", "reanalysis", 2026-12-13). No replication found. Allen and Watts also wrote [[allen-2020-fake-news-ecosystem]], so the two notes are linked and count as one independent unit.

Limits. The impact estimate is a model chain: lab effects on stated intention, generalised to unseen URLs by crowd ratings and machine learning, then multiplied by view counts that carry differential-privacy noise. Each link adds error. Intentions are not vaccinations. The exposure data count URL views only, not posts, videos or groups without links. The 3 million figure depends on an assumed 60% pass-through. The per-view effects come from randomly assigned exposure in the lab, while real viewers chose what they saw; if real viewers differed from lab participants, the effect per real view could differ. The working paper reports that the Study 1 effect did not vary significantly by prior intention, party, age, gender or vaccine status (persuasive effects section). The authors also note a time gap: view data are from the first quarter of 2021, the experiments from mid-2022 (Limitations, in the Discussion).

## What it changes in the map
It moves attention from false content to true-but-misleading content from mainstream outlets, and it shows why exposure must be multiplied by per-view effect. It fits [[budak-2024-misinformation-harms]] on low average exposure to false content, and it supports [[hypothesis-fact-check-selection-spread-gap]] in the narrow sense that what fact-checkers flag is not what carries most impact.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[misinformation-spread]]`; cases: `[[covid-infodemic-2020]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[frontier-pandemic-collective-behaviour]]`, `[[hypothesis-fact-check-selection-spread-gap]]`, `[[review]]`; other notes: `[[horta-ribeiro-2020-youtube-radicalization]]`, `[[hosseinmardi-2021-radical-content-youtube]]`.

Earlier plan: Candidate: [[misinformation-spread]].
