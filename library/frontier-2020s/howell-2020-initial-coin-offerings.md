---
id: howell-2020-initial-coin-offerings
type: source-note
title: "Initial Coin Offerings: Financing Growth with Cryptocurrency Token Sales"
authors: ["Howell, Sabrina T.", "Niessner, Marina", "Yermack, David"]
year: 2020
venue: "The Review of Financial Studies, 33(9), 3925-3974"
doi_or_url: 10.1093/rfs/hhz131
verified_via: https://api.openalex.org/works/doi:10.1093/rfs/hhz131
access: open
tier: frontier
evidence_type: primary-study
independence_group:
verified: true
verified_on: 2026-12-13
unverified_reason:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Skeptic re-fetched OpenAlex and Crossref for DOI 10.1093/rfs/hhz131: title, three authors, volume 33(9), pages 3925-3974, online 11 November 2019, print September 2020 all match; is_retracted false. More than 1,500 offerings and 12.9 billion dollars are in the abstract. evidence_type primary-study is right."
    - "No failure rate or buyer return is in the abstract and none is recorded. Later fraud studies are named as unopened, not cited as support."
  fixes:
    - "Reworded the three-part success finding, which tracked the abstract's phrasing."
    - "Removed 'even at the peak': the abstract gives no timing split."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Token sales were a real financing channel, not only a mania. Which issuers survived and grew can be predicted from what they disclosed and committed to before the sale.

## Method
Archival study of token sales. The abstract opened on OpenAlex reports that the sample holds over 1,500 offerings, which together raised 12.9 billion US dollars. Outcomes are real ones: later employment at the issuer and whether the venture failed. An instrumental-variables design tests the effect of a token being listed on an exchange. Crossref gives online publication on 11 November 2019 and print in September 2020.

## Key findings
- Issuers did better when they disclosed more, bound themselves to the project in ways outsiders could believe, and showed markers of quality.
- Exchange listing raises later employment at the issuer. The authors read this as a causal effect of token liquidity.
- The abstract gives no failure rate and no investor returns; none are recorded here.

## Replication and critique
OpenAlex marks the paper as not retracted. The outcome measures cover issuers, not buyers, so the paper does not show that token buyers did well. Returns to buyers are in [[benedetti-2021-digital-tulips]]. An OpenAlex search on 2026-12-13 listed later work on fraud in token sales (for example DOI 10.1007/s11187-021-00471-y); those records were not opened and have no notes.

## What it changes in the map
It contests the popular account that the 2017 token boom was pure herding into worthless paper. Quality signals sorted outcomes. The abstract does not say whether this held at the December 2017 peak. A case autopsy should separate two crowds: buyers chasing price, and issuers whose results tracked disclosure.

## Cards that depend on it
Cited, as of 2026-12-27, by: cases [[bitcoin-bubble-2017]].
Earlier plan: Candidate use: the 2017 Bitcoin and token-sale case, and cards on signalling and social proof in new markets.
