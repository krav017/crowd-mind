---
id: gargano-2018-pay-attention
type: source-note
title: "Does It Pay to Pay Attention?"
authors: ["Gargano, Antonio", "Rossi, Alberto G."]
year: 2018
venue: "The Review of Financial Studies, 31(12), 4595-4649"
doi_or_url: 10.1093/rfs/hhy050
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/rfs/hhy050
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record and abstract re-fetched by the skeptic on 2026-12-13; title, authors, venue, volume and pages match. No retraction flag in OpenAlex; no update notice in Crossref. Abstract read on OpenAlex; 'up to six months' matches."
    - "Fix: removed the statements that the data record time on the platform and come from one broker. The abstract says neither."
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the weak-returns finding is credited to barber-2022 only, since the barber-2008 note holds no return result; deps line lists citing files"}
---
## Thesis
Among individual investors, more attention goes with better results. Buying attention-grabbing stocks helped the attentive investors in this sample.

## Method
The authors use a brokerage account data set that lets them measure investor attention directly, not only trades. The abstract does not say how attention is recorded. They measure which investors pay the most attention and to what. They relate attention to returns at the level of whole portfolios and of single trades. Only the abstract was read; the number of accounts and the years were not read on an opened page.

## Key findings
- Attention is positively related to performance, for portfolios and for individual trades.
- The edge comes from buying attention-grabbing stocks whose gains persist for up to six months.
- Attention pays most in stocks with high uncertainty and plenty of public information.
- No return figures were read. Not verified.

## Replication and critique
- No retraction (Crossref and OpenAlex records).
- This runs against [[barber-2022-attention-induced-trading]], where heavy attention-driven buying is followed by poor returns. [[barber-2008-all-that-glitters]] shows the buying pattern; its abstract reports no later returns.
- The two can both hold. This paper measures the attention an investor chooses to spend. The Barber papers measure stocks that seize attention from many people at once. Effortful research and crowded impulse buying are different things.
- Attentive investors may differ in skill or wealth. The link is a correlation, not a causal effect of attention.
- One data set and one period. The persistence of up to six months sits beside the reversal within a year in [[da-2011-in-search-of-attention]]; horizons differ.

## What it changes in the map
Attention is not a bias in itself. A card on attention-driven trading must separate attention as effort from attention as a shared trigger, and must state the horizon.

## Cards that depend on it
As of 2026-12-26 these files cite the note: card [[attention-driven-trading]].
