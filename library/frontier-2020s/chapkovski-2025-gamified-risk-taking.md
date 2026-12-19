---
id: chapkovski-2025-gamified-risk-taking
type: source-note
title: "Gamified risk-taking"
authors: ["Chapkovski, Philipp", "Khapko, Mariana", "Zoican, Marius"]
year: 2025
venue: "Journal of Behavioral and Experimental Finance, 46, 101049"
doi_or_url: 10.1016/j.jbef.2025.101049
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.jbef.2025.101049
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched by the skeptic on OpenAlex; title, authors, year, venue, volume and pages match; is_retracted false; every statement and number in the note is in the abstract; wording is the note's own."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "605 participants from four countries traded a virtual asset on an experimental"
      after: "A virtual asset was traded on an experimental platform by 605 participants"
    - before: "The treatment platform added digital nudges, such as achievement badges and motivational"
      after: "The treatment platform added digital nudges (motivational prompts and achievement badges, for"
    - before: "- It was strongest among inexperienced traders with lower financial literacy."
      after: "- It was strongest among traders who were inexperienced and had lower"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
Game-style prompts on a trading screen raise risk-taking. The people most affected are the least experienced and least financially literate.

## Method
Randomized online experiment. A virtual asset was traded on an experimental platform by 605 participants from four countries. The treatment platform added digital nudges (motivational prompts and achievement badges, for example) built to encourage holding the volatile asset. The control platform had none. Record and abstract opened via OpenAlex; volume and article number confirmed on Crossref. Preregistration status was not confirmed from the pages opened, so the note is filed as a primary study.

## Key findings
- Nudges significantly increased risk-taking.
- The effect was larger when the asset was more volatile.
- It was strongest among traders who were inexperienced and had lower financial literacy.
- One standard deviation more financial literacy cut the effect of the nudges by 56%.

## Replication and critique
No retraction (OpenAlex). No independent replication was found. Limits: the asset was virtual and the stakes were experimental, so real-money behavior may differ. The nudges were designed to promote holding; commercial apps use many other features, such as confetti, push alerts and lists of popular stocks, which this study does not test. One session per person says nothing about habit over months. The field study [[kalda-2021-smartphone-investing]] reports that nudges do not mechanically explain phone effects, which points the other way. [[barber-2022-attention-induced-trading]] covers the attention features of one real app.

## What it changes in the map
It gives causal, not correlational, evidence that gamified design can move risk-taking, and it names the moderator: financial literacy. One experiment with 605 people supports a contested grade at best. Descriptive; not advice.

## Cards that depend on it
Trading apps and gamification.
