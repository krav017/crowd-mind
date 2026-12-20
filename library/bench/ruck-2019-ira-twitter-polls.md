---
id: ruck-2019-ira-twitter-polls
type: source-note
title: "Internet Research Agency Twitter activity predicted 2016 U.S. election polls"
authors: ["Ruck, Damian J.", "Rice, Natalie M.", "Borycz, Joshua", "Bentley, R. Alexander"]
year: 2019
venue: "First Monday"
doi_or_url: 10.5210/fm.v24i7.10107
verified: true
verified_via: https://api.openalex.org/works/doi:10.5210/fm.v24i7.10107
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "- About every 25,000 extra IRA re-tweets predicted a one percent rise"
      after: "- A one percent rise in that candidate's polls was predicted by"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_fix_r7:
  date: '2026-12-20'
  agent: librarian
  opened:
  - 'https://api.openalex.org/works/doi:10.5210/fm.v24i7.10107 (200): Ruck abstract rebuilt and re-read; is_retracted false.'
  - 'https://api.openalex.org/works/doi:10.1145/3449164 (200): title, seven authors, 2021, is_retracted false; abstract rebuilt and read.'
  - 'https://api.crossref.org/works/10.1145/3449164 (200): Proceedings of the ACM on Human-Computer Interaction 5(CSCW1) 1-24, published 13 April 2021, seven authors.'
  changed:
  - location: Replication and critique, last sentence
    old_gist: 'Individual-level studies with linked feeds (eady-2023, bail-2020) found no effect.'
    new_gist: 'Scoped to the two studies with notes in the library, each with its outcomes (Eady: attitudes, polarization, vote; Bail: six attitude and behaviour measures). Dutta et al. 2021 named as an outside find with no note and not support: before-and-after behaviour change in contacted users, larger for those who engaged; no comparison group described; behaviour, not attitudes or votes. Matches the bail-2020 librarian_fix_r7.'
  - location: What it changes in the map, last sentence
    old_gist: 'Hold it against the individual-level nulls.'
    new_gist: 'Nulls scoped to the library notes on attitudes and vote; on-platform behaviour flagged as less settled because of the outside find.'
  scope_note: 'The brief described the library nulls as attitudes and vote. Bail 2020 also measured behaviour (its abstract: political attitudes and behaviors), so its outcomes are stated as six attitude and behaviour measures.'
  run_check: 'Whole body (frontmatter excluded) against the Ruck and Dutta OpenAlex abstracts, fetched 2026-12-20, lowercase word tokens: no shared run of 7 or more words.'
recheck_r7:
  date: '2026-12-20'
  agent: skeptic
  verdict: pass
  scope: librarian_fix_r7 (Replication and critique last sentences, What it changes in the map) and the whole note
  opened:
  - 'https://api.openalex.org/works/doi:10.5210/fm.v24i7.10107 (200): four authors, 2019, is_retracted false; abstract rebuilt.'
  - 'https://api.openalex.org/works/doi:10.1145/3449164 (200) and https://api.crossref.org/works/10.1145/3449164 (200): Dutta and colleagues, seven authors, 5(CSCW1) 1-24, 13 April 2021.'
  checked:
  - 'Key findings against the abstract: one candidate, re-tweet changes preceding poll changes at a one-week optimum, no reverse prediction, about 25,000 re-tweets per one percent, tweets parallel political events, influence judged plausible. Match.'
  - 'Library nulls scoped to the two notes with their outcomes (Eady: attitudes, polarization, vote; Bail: six attitude and behaviour measures); Dutta named as an outside find, not support, with the abstract-level limits. Agrees with bail-2020 and the other twins.'
  - 'Copied-run check, body against the Ruck and Dutta abstracts: no shared run of 7 words.'
  - 'Strict YAML loader: no duplicate keys.'
  fixes: []
---
## Thesis
Week-to-week success of Russian troll tweets came before matching moves in one candidate's poll numbers in 2016, which the authors take as a sign of possible influence.

## Method
A time-series study. Vector autoregression compared 2016 election opinion polls with the weekly volume of re-tweets and likes received by Internet Research Agency (IRA) tweets. The test asks whether one series helps predict the other at various lags. The record was confirmed at Crossref and the abstract read at OpenAlex. Crossref lists no volume or issue.

## Key findings
- Changes in one candidate's poll numbers were preceded by changes in IRA re-tweet volume, best at a lag of one week.
- Poll numbers did not predict later re-tweets or likes.
- A one percent rise in that candidate's polls was predicted by about every 25,000 extra IRA re-tweets.
- The authors conclude influence is plausible, noting the tweets were one part of a wider campaign.

## Replication and critique
No correction found. This is the main quantitative support for the popular claim, and it is weak support. Prediction in a time series is not causation: campaign events can drive both troll engagement and polls, and the authors note the tweets tracked major political events. The data are aggregate, so nothing shows that the people who saw the tweets were the people who changed. The two individual-level studies with notes in this library found no meaningful effect: [[eady-2023-ira-exposure-2016]] linked 2016 feed exposure to attitudes, polarization and vote, and [[bail-2020-ira-twitter-attitudes]] linked late-2017 interaction to six measures of attitudes and behaviour. Outside find, no note, not cited as support: Dutta, Hanscom, Zhang, Han, Lehman, Lv and Mishra 2021, Proceedings of the ACM on Human-Computer Interaction 5(CSCW1), doi 10.1145/3449164. Per its OpenAlex abstract, it compared the Twitter behaviour of contacted users in the year before and the year after an IRA account first reached them, and reports statistically significant changes on most measures, larger among users who engaged with the IRA. The abstract describes no comparison group, and its outcomes are on-platform behaviour, not attitudes or votes.

## What it changes in the map
It shows what supportive evidence for troll influence looks like: aggregate and correlational. Hold it against the individual-level nulls on attitudes and vote in the library's notes. On-platform behaviour is less settled, given the outside find above, which the library has not reviewed.

## Cards that depend on it
Troll farms and opinion change. Correlation versus causation in time series.
