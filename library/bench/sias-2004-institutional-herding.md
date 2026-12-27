---
id: sias-2004-institutional-herding
type: source-note
title: "Institutional Herding"
authors: ["Sias, Richard W."]
year: 2004
venue: "Review of Financial Studies, 17(1), 165-206"
doi_or_url: 10.1093/rfs/hhg035
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/rfs/hhg035
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: sias-institutional-demand
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
librarian_twin_r1: {date: 2026-12-27, changed: "independence_group set to sias-institutional-demand, the label choi-2009 already carries, so the two count as one unit (Sias is an author of both; OpenAlex author lists opened today); the tie is stated in Replication and critique; deps line lists citing files"}
skeptic_twin_r1: {date: 2026-12-27, checked: "git diff HEAD read. OpenAlex author lists of 10.1093/rfs/hhg035 (Sias) and 10.1016/j.jfineco.2008.12.009 (Choi, Sias) opened: one shared author, so the shared group label is right. The cross-quarter, whole-industry description matches the signed choi-2009 note. Unit counts run with the validator's functions on HEAD and on the working tree: card institutional-herding 14 to 13; claim institutional-herding-is-modest unchanged; no solid grade involved. Deps line matches a grep.", verdict: pass}
---
## Thesis
Institutions tend to buy the stocks that other institutions bought the quarter before, and to sell what they sold. The likeliest reason is that they read information from each other's trades.

## Method
The author measures the link between institutional demand for a stock in one quarter and in the previous quarter. He splits that link into institutions following their own earlier trades and institutions following other institutions. He then checks how much is explained by momentum trading on past returns. Record note: Crossref dates online publication to August 2003; volume 17, issue 1 is the 2004 volume. Only the abstract was read.

## Key findings
- Institutional demand this quarter is positively correlated with institutional demand last quarter.
- Part of this is institutions following others, and part is institutions continuing their own trades.
- Institutions are momentum traders, but momentum explains little of the herding.
- Demand is tied more strongly to past institutional demand than to past returns.
- No correlation values were read on an opened page. Not verified.

## Replication and critique
- No retraction (OpenAlex record).
- The result contrasts with the weak herding in [[lakonishok-1992-institutional-trading]] and [[wermers-1999-mutual-fund-herding]]. The difference is the measure: same-quarter clustering there, cross-quarter following here.
- Correlated demand over time can also come from slow reaction to the same news or from similar mandates. The paper favours inference from trades; it cannot observe intent.
- [[dasgupta-2011-trade-persistence]] builds on the persistence found here and links it to later return reversal.
- [[choi-2009-industry-herding]] carries the cross-quarter method to whole industries. Sias is an author of both papers, so it is not a separate check. The two notes share one independence group and count as one unit.

## What it changes in the map
How large institutional herding looks depends on how it is measured. With a dynamic measure it is clearly present. So a fair statement of the claim says the same-quarter effect is modest and the persistence is real.

## Cards that depend on it
As of 2026-12-27 these files cite the note: cards [[institutional-herding]], [[positioning-and-crowding]]; claim [[institutional-herding-is-modest]].
