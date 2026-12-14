---
id: altay-2026-misinformation-prevalence-review
type: source-note
title: "Rare on screens but on everyone's mind: a systematic review of misinformation prevalence, exposure, and concentration"
authors: ["Altay, Sacha"]
year: 2026
venue: "PsyArXiv preprint (Center for Open Science), version 1, posted 2026-09-19; also listed on SSRN as 10.2139/ssrn.7489220"
doi_or_url: 10.31234/osf.io/sgvr8_v1
verified: true
verified_via: https://api.osf.io/v2/preprints/sgvr8_v1/
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: review
independence_group:
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-14
---
## Thesis
Published figures for how much misinformation people meet differ by orders of magnitude, and most of that spread comes from how each study counted, not from what it studied. Measured in behaviour, false or unreliable content is a small slice of what people see online. It is a much larger slice of what people say they see. A tiny group of heavy users accounts for most of the exposure and sharing that does occur.

## Method
Single-author systematic review following PRISMA 2020, not prospectively registered (p. 13). The author is at the University of Zurich (p. 1).

- Sources: Scopus (searched 2026-06-20), OpenAlex and PubMed (2026-06-24), a further OpenAlex query aimed at web-tracking and donated-data designs (2026-09-07), and citation snowballing. The database streams gave 30,958 records (p. 15). Only reports written in English were included (p. 14), though the corpus spans 66 countries (p. 15).
- Corpus: 443 studies with 1,048 estimates (p. 1). Each estimate is sorted into one of six constructs: content prevalence, audience exposure, reach, self-reported recall, sharing and concentration (Table 1, p. 2).
- Analysis: study-level medians per construct, plus a meta-regression reported only as variance explained (pp. 12-13). Risk of bias was appraised for every study but reported descriptively; certainty was rated with GRADE (p. 10).
- Screening and extraction were AI-assisted at every stage, checked against gold sets, a second model family, a blind re-extraction and two human coders (pp. 12-13).
- Data and code are public: a GitHub replication package and a Zenodo dataset record (p. 1; OpenAlex lists the dataset as doi 10.5281/zenodo.23978949).

Record checks: OSF preprint API (title, sole contributor, posted 2026-09-19, licence CC BY 4.0 per Crossref), Crossref for both DOIs, OpenAlex work W7213673615, which merges the PsyArXiv and SSRN DOIs into one record. Full text read in the 44-page PDF at https://osf.io/download/6aad58a2b9bb74b5ddebb275/.

## Key findings
Page numbers are PDF pages of version 1.

- In behavioural studies, false or unreliable material makes up a median 1.3% of people's online diet. At least one contact reaches a median 12.0% of people, and 13.0% of shares carry it (p. 1).
- Surveys give much higher figures: 57.7% of respondents report having seen misinformation and 19.8% report sharing it. Content analyses classify a median 23.0% of sampled items as misinformation (p. 1).
- How a study identified misinformation (fact-checkers, domain lists, coders or classifiers) and whether it rated whole sources or single items accounted for a larger share of the spread between estimates than topic or platform did (p. 1). Larger studies report lower figures (p. 9).
- **Concentration.** Of 19 concentration studies, 5 report a figure for exactly the top 1% of users. Their study-level median is 70% of all exposure to, or sharing of, misinformation, with a range of 37% to 80% (pp. 1, 9; Figure 5). For general news in 4 panels that report both, the top 1% median is lower, with a range of 30% to 43% (p. 9). The discussion repeats the 70% figure and says it rests on 19 studies (p. 12).
- **Video and messaging platforms.** Almost all behavioural studies come from browsing panels and Twitter/X. Behavioural exposure on YouTube, TikTok, WhatsApp and Telegram is described as essentially unmeasured (p. 11). No study in the corpus gives a behavioural exposure or reach estimate for TikTok, and only a handful do for YouTube, WhatsApp and Telegram (p. 12). YouTube and TikTok appear often in content analyses (67 and 50 of 274) but in at most 5 studies of any other construct (p. 4).
- Twitter/X supplies 13 of the 19 concentration studies (p. 4). So the 70% figure says little about video or closed messaging apps.
- Coverage is skewed. 134 of 443 studies include the United States, 120 of them as the only country, and 44% cover Western countries only. About two thirds concern health topics, and 314 of 443 studies collected data in 2020 or later (pp. 3-4).
- GRADE certainty is moderate for exposure, reach, recall, concentration and sharing, and very low for content prevalence (p. 10).

## Replication and critique
No retraction: OpenAlex marks the work as not retracted. Version check on 2026-12-14: the OSF versions endpoint lists only sgvr8_v1, Crossref and OpenAlex show no journal version, and the SSRN DOI is merged into the same OpenAlex record. A cites search (OpenAlex `cites:W7213673615`) returned 0 citing works, and OpenAlex searches for comments or replies from September 2026 found none. It is too new for replication.

Known limits, most stated by the author (pp. 12-13): English-language reports only; an AI-assisted pipeline; no preregistration; a meta-regression whose independence assumption the large behavioural studies break. Further limits:

- The concentration median rests on 5 studies, mostly Twitter/X and browsing panels.
- Most behavioural estimates classify whole sources by domain lists, not single claims (p. 11), so the low figures depend on that instrument.
- Its Table 1 examples and introduction draw on studies already in the library: [[grinberg-2019-fake-news-twitter]], [[guess-2020-untrustworthy-websites]] and [[allen-2020-fake-news-ecosystem]] (pp. 2-3; references 15, 12 and 3). It is not independent of that line of work.
- The author is a party to the debate. He led [[altay-2023-misinformation-on-misinformation]] and [[altay-2022-quantifying-infodemic]], which argue that alarm runs ahead of the evidence. The review cites the opposing view, Ecker and colleagues 2025 in American Psychologist (reference 4, doi 10.1037/amp0001448, pp. 1 and 13), and a reply to it co-written by the author (reference 36). Neither has a library note; only the reference list entries were read. A related 2024 Nature comment by Ecker and colleagues is recorded under [[budak-2024-misinformation-harms]].

## What it changes in the map
It gives a pooled, systematic figure for exposure concentration (top 1%, median 70%). Before this, the library had single studies such as [[grinberg-2019-fake-news-twitter]] and [[baribi-bartov-2024-supersharers]], and the narrative review [[budak-2024-misinformation-harms]]. It also documents the gap left open in the frontier: behavioural exposure on video and messaging platforms is almost unmeasured. The pooled figure should not be read as covering those platforms.

## Cards that depend on it
None yet. Candidate users: the misinformation-spread card in branch 7 and the frontier note on misinformation and correction, both owned by the theorist.
