---
id: gric-2023-sentiment-meta-analysis
type: source-note
title: "Does sentiment affect stock returns? A meta-analysis across survey-based measures"
authors: ["Gric, Zuzana", "Bajzík, Josef", "Badura, Ondřej"]
year: 2023
venue: "International Review of Financial Analysis, 89, 102773"
doi_or_url: 10.1016/j.irfa.2023.102773
verified: true
verified_via: https://econpapers.repec.org/article/eeefinana/v_3a89_3ay_3a2023_3ai_3ac_3as1057521923002892.htm
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: meta-analysis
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
    - "1311 estimates and 30 studies confirmed in the EconPapers abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Across the published literature, higher sentiment is followed by lower stock returns. The effect is real but smaller than the typical paper reports, because of publication bias.

## Method
A meta-analysis. The authors drew on 30 primary studies that relate survey-based sentiment to later stock returns and took 1311 point estimates from them. They ran linear and non-linear tests for publication bias, estimated the effect net of bias, and used Bayesian model averaging to explain why estimates differ. Only the abstract was read.

## Key findings
- The bias-corrected effect of improved sentiment on later returns is negative and not negligible.
- In most specifications the literature reports an effect much stronger than the corrected one.
- The effect is stronger for individual investors' sentiment than for large institutions'.
- It is stronger in United States markets than in European ones.
- It also varies with data and model choices.
- The size of the corrected effect was not read on an opened page. Not verified.

## Replication and critique
- No retraction (OpenAlex record).
- Scope limit: it covers survey measures of sentiment. It does not cover the market-based index of [[baker-2006-investor-sentiment]], and the abstract does not mention hard-to-value stocks. It supports the direction of the claim, not its cross-sectional form.
- The authors describe it as the first meta-analysis on the topic. No second meta-analysis was found in the search for this note.

## What it changes in the map
It is the only pooled estimate in the library for sentiment and returns. It supports a negative link and at the same time warns that published sizes are inflated. Use it to shrink any single-study estimate.

## Cards that depend on it
Investor sentiment; publication bias; individual versus institutional investors; effect-size shrinkage.
