---
id: ni-2014-ice-bucket-transmissibility
type: source-note
title: "Transmissibility of the Ice Bucket Challenge among globally influential celebrities: retrospective cohort study"
authors: ["Ni, Michael Yuxuan", "Chan, Brandford H. Y.", "Leung, Gabriel Matthew", "Lau, Eric H. Y.", "Pang, Herbert"]
year: 2014
venue: "BMJ, 349, g7185"
doi_or_url: 10.1136/bmj.g7185
verified: true
verified_via: https://api.openalex.org/works/doi:10.1136/bmj.g7185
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
  notes:
    - "OpenAlex, Crossref and PubMed records re-fetched. R0 1.43 (1.23-1.65), serial interval 2.1 days (median 1), OR 1.63 (1.06-2.50), 8 index cases, 99 participants, five generations all traced to the abstract."
    - "Added the publication date and an unverified flag about the issue type."
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
The nomination chain of the Ice Bucket Challenge can be measured like an infection. Among famous participants it spread at a moderate rate, and richer people passed it on more.

## Method
A retrospective cohort built from public posts on YouTube, Facebook, Twitter and Instagram. Eight famous participants, two of them fictional characters, served as index cases. The authors followed nominations for up to five generations and enrolled 99 participants. They fitted a branching process to fully observed chains. Record and abstract opened on OpenAlex.

## Key findings
All from the opened abstract.
- Mean reproduction number 1.43 (95% CI 1.23 to 1.65): each participant produced about 1.4 new participants.
- Mean time from one person's video to the next person's: 2.1 days; the median was 1 day.
- With age and sex adjusted for, higher net worth predicted transmission: odds ratio 1.63 per tenfold increase (95% CI 1.06 to 2.50).
- The authors place the spread rate in the range of the 2009 pandemic influenza.

## Replication and critique
No replication found in OpenAlex searches on 2026-12-13; no retraction flag. PubMed lists no comment or erratum. The paper is dated 16 December 2014; whether it ran in the journal's light-hearted Christmas section was not verified. The cohort is 99 celebrities picked from eight seeds, so it says nothing about ordinary users. The abstract does not report how many people each participant nominated. Net worth may stand in for follower count. Donations were not measured. For lasting effects see [[fazio-2023-ice-bucket-prosocial]].

## What it changes in the map
It gives a rare measured reproduction number for a named-nomination cascade. A value just above 1 fits a fast rise and a fast burnout.

## Cards that depend on it
Cited, as of 2026-12-27, by: cases [[ice-bucket-challenge-2014]].
Earlier plan: Intended for the Ice Bucket Challenge case autopsy: mechanism of spread, role of high-status nodes.
