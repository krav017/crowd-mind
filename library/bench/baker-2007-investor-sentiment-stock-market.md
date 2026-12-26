---
id: baker-2007-investor-sentiment-stock-market
type: source-note
title: "Investor Sentiment in the Stock Market"
authors: ["Baker, Malcolm", "Wurgler, Jeffrey"]
year: 2007
venue: "Journal of Economic Perspectives, 21(2), 129-151"
doi_or_url: 10.1257/jep.21.2.129
verified: true
verified_via: https://api.openalex.org/works/doi:10.1257/jep.21.2.129
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: review
independence_group: baker-wurgler-sentiment-index
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
    - "added to Replication and critique: Leong and colleagues 2025 replication and extension of Baker and Wurgler 2006"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text and with the abstract of another library source; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 L-C; Appendix A; wording-flags-4 (stale line)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1111/ecin.13290 (200): Leong and colleagues, abstract read; samples 1963 to 2002 and 2002 to 2023.'
  changed:
  - 'Replication and critique: the Leong 2025 replication is now linked to its note; the stale no-note sentence is cut. No fact changed.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Leong link: DOI equals doi_or_url of leong-2025-sentiment-replication; abstract re-fetched at OpenAlex today: replication confirmed in 1963 to 2002 and 2002 to 2023; indicator strength can shift or invert; effect absent in China when conditions are not met.", verdict: pass}
---
## Thesis
Sentiment means holding views on future cash flows and risk that the available facts do not justify. The authors argue the live question is how to measure it and size its effects, not whether it exists. Their answer is a top-down, market-wide index. Stocks that are hard to value or hard to arbitrage should react most.

## Method
A review essay by the authors of [[baker-2006-investor-sentiment]]. It treats the source of sentiment as given and studies its effects on firms and on the whole market. It rests on two assumptions: sentiment exists, and arbitrage is limited. Only the abstract was read for this note.

## Key findings
- Sentiment can be measured with market proxies combined into one index.
- Waves of sentiment have regular, visible effects, both for single firms and for the market in aggregate.
- The stocks most affected are those that are difficult to value or difficult to arbitrage.
- No coefficients or return figures were read on an opened page. Not verified.

## Replication and critique
- No retraction (OpenAlex record).
- Same authors and same index as [[baker-2006-investor-sentiment]]. Count the two as one source.
- [[sibley-2016-information-content-sentiment]] finds most of the index's variation tracks business-cycle and risk variables, and that this part carries the predictive power.
- [[stambaugh-2012-short-of-it]] and [[baker-2012-global-local-sentiment]] extend the result. [[huang-2015-sentiment-aligned]] rebuilds the index to cut noise.
- Skeptic addition: [[leong-2025-sentiment-replication]] replicates the 2006 study. It confirms the cross-sectional effect in the original sample (1963 to 2002) and in a new sample (2002 to 2023). It also reports that, over time, sentiment indicators can change in strength or invert, and that the effect is absent in China when its preconditions are not met.

## What it changes in the map
It states the standard account: sentiment plus limits to arbitrage, with the cross-section as the test. It is the authors' own summary, so it adds clarity and no independent evidence.

## Cards that depend on it
Investor sentiment; hard-to-value stocks; limits to arbitrage; sentiment measurement.
