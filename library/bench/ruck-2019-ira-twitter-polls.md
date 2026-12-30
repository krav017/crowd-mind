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
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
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
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  trigger: 'New library note dutta-2021-ira-contact-behavior (phase 8, the one new note the owner allowed; HANDOFF.md W57). Lines that called the study an outside find with no note, or counted the library''s individual-level studies as two, are brought in line with it.'
  opened:
  - 'https://api.crossref.org/works/10.1145/3449164 (200): Dutta and colleagues, record.'
  - 'https://arxiv.org/pdf/2008.01273v2 (200, 5,933,487 bytes): Dutta and colleagues, full text read; page labels 90:1 to 90:22.'
  changed:
  - location: 'Replication and critique, last four sentences'
    old_gist: 'Two individual-level studies with notes; Dutta as an outside find read from its abstract, no comparison group described.'
    new_gist: 'Two studies that measured attitudes; dutta-2021-ira-contact-behavior cited with full-text locators: six months each side, change tested inside contacted users, baseline of 8,023 compared on calendar-span levels (p. 90:9), no causal claim (p. 90:21), behaviour not attitudes or votes.'
  - location: 'What it changes in the map, last sentence'
    old_gist: 'Behaviour less settled, given an outside find the library has not reviewed.'
    new_gist: 'Behaviour less settled: dutta-2021-ira-contact-behavior reports a before-and-after rise in posting with no control for the election calendar.'
  run_check: 'Whole body, lower-case letter-and-digit tokens, against the arXiv v2 full text and the OpenAlex abstract of doi 10.1145/3449164: no shared run of 7 words.'
  status_change: 'verified to draft, reviewer_agent cleared (was skeptic); the skeptic re-signs.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Dutta sentences checked against the note dutta-2021-ira-contact-behavior and the arXiv v2 full text (pdftotext copy read today): six months each side (p. 90:10), 8,023 baseline users with no before-and-after values, compared by KS test (p. 90:9), larger change among users who engaged back on most count measures (p. 90:20), no claim of cause and effect (Limitations, p. 90:21). Fixed in place: the calendar spans are stated on p. 90:17, not p. 90:9, so that locator was added. Stored old wording replaced by a pointer: not checked, as the brief allows.", verdict: minor}
redteam_fix_r2: {date: 2026-12-30, changed: "the less settled behaviour is narrowed to posting, from one uncontrolled association; the null on whom users follow is added"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "PMC6955293 full text: two of six outcomes come from the political accounts users follow, no significant effect on any of the six; dutta-2021 note, Thesis and Results: a rise in posting, no control for the calendar; wording_check --offline --cross: 0 prose hits", verdict: pass}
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
No correction found. This is the main quantitative support for the popular claim, and it is weak support. Prediction in a time series is not causation: campaign events can drive both troll engagement and polls, and the authors note the tweets tracked major political events. The data are aggregate, so nothing shows that the people who saw the tweets were the people who changed. The two individual-level studies in this library that measured attitudes found no meaningful effect: [[eady-2023-ira-exposure-2016]] linked 2016 feed exposure to attitudes, polarization and vote, and [[bail-2020-ira-twitter-attitudes]] linked late-2017 interaction to six measures of attitudes and behaviour. A third, [[dutta-2021-ira-contact-behavior]], tracked heavily contacted users' own tweeting. It reports more tweets and more candidate tags in the six months after first IRA contact than in the six months before, larger on most count measures among users who engaged back (Results, pp. 90:10 to 90:13; RQ2, p. 90:20). It tests that change inside contacted users only. Its baseline of 8,023 users is compared on levels over calendar spans, not on change around contact, and the authors claim no cause and effect (Method, p. 90:9; baseline results, p. 90:17; Limitations, p. 90:21). Its outcomes are on-platform behaviour, not attitudes or votes.

## What it changes in the map
It shows what supportive evidence for troll influence looks like: aggregate and correlational. Hold it against the individual-level nulls on attitudes and vote in the library's notes. On the platform, whom users follow showed no significant change either: two of the six outcomes in [[bail-2020-ira-twitter-attitudes]] measure it (full text, PMC6955293). Posting is less settled. [[dutta-2021-ira-contact-behavior]] reports a before-and-after rise among heavily contacted users. That is one association, with no control for the election calendar.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[propaganda]]`, `[[synthetic-consensus]]`; claims: `[[mass-persuasion-is-easy]]`, `[[troll-farms-shift-opinion]]`; cases: `[[ira-troll-farm-2016]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; other notes: `[[bail-2020-ira-twitter-attitudes]]`, `[[dutta-2021-ira-contact-behavior]]`, `[[eady-2023-ira-exposure-2016]]`, `[[mueller-2019-russian-interference-report]]`.

Troll farms and opinion change. Correlation versus causation in time series.
