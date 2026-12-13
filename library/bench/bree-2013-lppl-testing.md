---
id: bree-2013-lppl-testing
type: source-note
title: "Testing for financial crashes using the Log Periodic Power Law model"
authors: ["Brée, David S.", "Joseph, Nathan Lael"]
year: 2013
venue: "International Review of Financial Analysis, 30, 287-297"
doi_or_url: 10.1016/j.irfa.2013.05.005
verified: true
verified_via: https://econpapers.repec.org/article/eeefinana/v_3a30_3ay_3a2013_3ai_3ac_3ap_3a287-297.htm
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: critique
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "7 of 11 crashes and 1970-2008 confirmed in the EconPapers abstract"
  redteam:
    - "red-team 2026-12-13: access corrected to open (OpenAlex oa_status green, arXiv copy); '2008 global downturn' was an inferred year, now stated as the abstract has it"
---
## Thesis
The log-periodic power law model is said to fit pre-crash bubbles with parameters in fixed ranges, and to rest on a specific mechanism. Tested on a fresh market, the fit is only partly supported and the mechanism is not.

## Method
The authors examine large falls in the Hang Seng stock index from 1970 to 2008. They fit the model before each of 11 crashes and check whether the fitted parameters land inside the ranges published by Johansen and Sornette. They also examine the derivation of the model. Only the abstract was read. The journal version is paywalled; OpenAlex lists a green open copy at arXiv (1002.1010).

## Key findings
- For only 7 of the 11 crashes do the fitted parameters fall inside the stated ranges.
- Those ranges were specified after the fact by the model's authors.
- The fit could have predicted the large fall in the index during what the abstract calls the recent global downturn. The abstract gives no year for it; the sample ends in 2008.
- The proposed underlying mechanism is not supported.
- The data support the model's fit to bubbles only partially.

## Replication and critique
- No retraction (OpenAlex record).
- It is an out-of-group test of the method in [[sornette-2003-stock-markets-crash]], whose supporting papers come from one research group.
- [[chang-2006-bayesian-log-periodic]] reaches a similar verdict with Bayesian methods on the 1987 crash.
- The study covers one index. It reports how many crashes fit, not how many fitted patterns were followed by no crash. The false-alarm rate is the missing number.

## What it changes in the map
It is the nearest thing in the library to an independent replication of log-periodic crash prediction, and the result is mixed. Treat the method as contested, with a hit rate well short of reliable.

## Cards that depend on it
Log-periodic power law; crash predictability; bubble identification; post hoc parameter ranges.
