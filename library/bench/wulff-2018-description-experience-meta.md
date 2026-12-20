---
id: wulff-2018-description-experience-meta
type: source-note
title: "A meta-analytic review of two modes of learning and the description-experience gap"
authors: ["Wulff, Dirk U.", "Mergenthaler-Canseco, Max", "Hertwig, Ralph"]
year: 2018
venue: "Psychological Bulletin, 144(2), 140-176"
doi_or_url: 10.1037/bul0000115
verified: true
verified_via: https://api.openalex.org/works/doi:10.1037/bul0000115
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: meta-analysis
independence_group: hertwig-description-experience
status: verified
author_agent: librarian
reviewer_agent: skeptic
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "record re-fetched by the skeptic on Crossref and OpenAlex; title, authors, year, venue, pages and every number compared with the opened abstract; no retraction flag; wording is not close to the abstract; 70,000 choices and 6,000 participants match"
    - "the note states that it shares an author with the founding paper"
last_checked: 2026-12-20
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
Choices made from personal sampling differ in a systematic way from choices made from written odds. The difference is robust, but its size depends on the structure of the choice problem, and most of it comes from people sampling too little.

## Method
Meta-analysis restricted to decisions-from-experience studies that use the sampling paradigm. The abstract reports more than 70,000 choices by more than 6,000 participants. Record read on Crossref; abstract read on OpenAlex.

## Key findings
- A description-experience gap exists across the pooled data. Problem structure is a key moderator.
- The largest cause is reliance on small samples. People who may stop searching at will stop before they have seen every outcome.
- A gap remains when sampling error is nearly eliminated, so other causes exist.
- Recency effects appear only when people control when to stop sampling.
- There are signs of different probability weighting between the two formats when the choice is between a risky and a safe option.
- The abstract reports no pooled effect size, so none is given here.

## Replication and critique
No retraction (Crossref has no update record; OpenAlex `is_retracted` false). The last author also wrote the founding paper [[hertwig-2004-decisions-from-experience]], so this is not independent confirmation of that paper; both carry the same independence group. The pooled studies come from many labs, which is the real source of confidence. The open question is how much of the gap survives once samples are large; the paper says some does, without giving a size in the abstract.

## What it changes in the map
It turns a single famous experiment into a pooled finding and names the mechanism. For the prospect theory card it fixes the boundary: the four-fold pattern in [[kahneman-1979-prospect-theory]] is established for described prospects. For crowds that learn by experience, expect neglect of rare events until one occurs.

## Cards that depend on it
Prospect theory. Probability weighting. Risk perception after rare events.
