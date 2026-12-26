---
id: bol-2018-matthew-effect-funding
type: source-note
title: "The Matthew effect in science funding"
authors: ["Bol, Thijs", "de Vaan, Mathijs", "van de Rijt, Arnout"]
year: 2018
venue: "Proceedings of the National Academy of Sciences, 115(19), 4887-4890"
doi_or_url: 10.1073/pnas.1719557115
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.1719557115
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: van-de-rijt-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added the major counter-finding of Wang, Jones and Wang 2019, abstract opened on OpenAlex"
    - "added program scale, the 180,000 euro figure and the null result on grant-enabled achievements from the OpenAlex abstract"
    - "changed 'stopped applying' to 'applied less often' to match the abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
An early grant causes later funding success, even between applicants of nearly equal rated quality. Part of the gap comes from the losers dropping out of later competitions.

## Method
A comparison around a funding threshold in a large academic grant program. Applicants whose review scores fell just above the cutoff are compared with applicants just below it. Because the scores are almost identical, the two groups should differ mainly in having won or lost. This is a natural experiment, not a randomized trial. The significance statement in the Crossref record is the main source; it does not name the program or give the sample size. The authors' abstract on OpenAlex (https://api.openalex.org/works/doi:10.1073/pnas.1719557115, opened by the skeptic on 2026-12-13) adds that the data are all review scores and funding decisions for proposals that recent PhDs submitted to a granting program worth 2 billion euros. It still gives no count of applicants.

## Key findings
- Narrow winners gathered more than twice as much funding over the following 8 years as narrow losers.
- The OpenAlex abstract puts the winners' extra funding at 180,000 euros.
- Part of the effect is a participation effect: narrow losers applied for other funding less often.
- The authors found no evidence that the winners' later edge came from achievements the first grant paid for. They read early funding itself as the asset.
- The authors read this as a measured Matthew effect with an identified mechanism.

## Replication and critique
OpenAlex shows no retraction. The design gives causal leverage only near the cutoff, in one program. The outcome is money won, not research quality, so the study does not show that winners did better science. A study of a different funder points the other way on quality. Wang, Jones and Wang (2019, Nature Communications, doi 10.1038/s41467-019-12189-3; abstract opened by the skeptic at https://api.openalex.org/works/doi:10.1038/s41467-019-12189-3) compared junior applicants just below and just above the threshold for a US National Institutes of Health grant. Near-misses were more likely to leave the system, but those who stayed outperformed the narrow winners in the longer run. That study has no note in this library yet. So an early loss can thin the field and still leave stronger survivors. It shares its last author with [[van-de-rijt-2014-success-breeds-success]] and [[van-de-rijt-2019-self-correcting]], so these three are not independent sources. The 2014 experiments found that bigger initial gifts did not bring much bigger gains, which limits how far the effect compounds. Independent support for the general mechanism comes from [[salganik-2006-music-lab]] and [[muchnik-2013-social-influence-bias]].

## What it changes in the map
It gives the claim in [[merton-1968-matthew-effect]] a causal estimate in its home field. It adds a mechanism the card should name: discouragement of near-winners, separate from any extra credit given to winners.

## Cards that depend on it
Cumulative advantage. Matthew effect.
