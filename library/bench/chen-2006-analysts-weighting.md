---
id: chen-2006-analysts-weighting
type: source-note
title: "Analysts' Weighting of Private and Public Information"
authors: ["Chen, Qi", "Jiang, Wei"]
year: 2006
venue: "Review of Financial Studies, 19(1), 319-355"
doi_or_url: 10.1093/rfs/hhj007
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/rfs/hhj007
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "Red-team re-audit 2026-12-13: OpenAlex and Crossref re-fetched. Metadata match (Crossref online date 2005-10-28, print 2006). All findings are in the abstract. Minor fix: three finding bullets shadowed the abstract's sentence structure; reworded."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
On average, analysts put too much weight on their own private information when forecasting earnings, not too little. That is the opposite of herding. The pattern follows incentives more than psychological bias.

## Method
The authors compare the weight analysts place on private information with the weight that would make forecasts most accurate. They use two methods, one built on regression and one built on probabilities. They then test how the misweighting varies with the direction of the forecast and with the costs and benefits of deviating. Record note: Crossref dates online publication to October 2005; volume 19, issue 1 is the 2006 volume. Only the abstract was read.

## Key findings
- Analysts overweight private information on average.
- The tilt toward private information is largest for optimistic forecasts, those above what other analysts expect.
- For pessimistic forecasts, below what others expect, the tilt shrinks and can flip, so that the analyst leans on public information instead.
- Misweighting follows the payoff: analysts stray further from the accuracy-maximizing weight when straying pays more or costs less.
- The authors conclude incentives matter more than behavioural bias.
- No sample size or weight estimate was read on an opened page. Not verified.

## Replication and critique
- No retraction (OpenAlex record).
- It points the same way as [[bernhardt-2006-who-herds]]: in earnings forecasts the average bias is away from consensus.
- It does not refute herding in recommendations, as found by [[welch-2000-herding-security-analysts]] and [[jegadeesh-2010-do-analysts-herd]].
- The asymmetry matters. Underweighting on the unfavourable side is a form of holding back bad news. So herding-like behaviour appears in one direction only.

## What it changes in the map
It is the strongest opened opposing source for the analyst herding claim. It keeps the incentive logic of the claim and reverses the predicted behaviour: incentives can reward standing out as well as blending in.

## Cards that depend on it
Analyst herding; anti-herding; incentives of analysts; optimism in forecasts.
