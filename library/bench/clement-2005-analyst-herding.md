---
id: clement-2005-analyst-herding
type: source-note
title: "Financial Analyst Characteristics and Herding Behavior in Forecasting"
authors: ["Clement, Michael B.", "Tse, Senyo Y."]
year: 2005
venue: "The Journal of Finance, 60(1), 307-341"
doi_or_url: 10.1111/j.1540-6261.2005.00731.x
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2005.00731.x
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7: one bullet and the deps line changed. OpenAlex abstracts opened for this paper (boldness rises with brokerage size, read as fitting career concerns and ability) and for jegadeesh-2010 (10.1093/rfs/hhp093: analysts at larger brokerages more likely to herd in recommendations). Direction, outcome and the hedge hold. Deps line matches a grep of the repo. wording_check offline 0 hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: jegadeesh-2010-do-analysts-herd added as an opposite-sign result on brokerage size for a different outcome; deps line lists citing files"}
---
## Thesis
Earnings forecast revisions can be sorted into bold ones and herding ones. Who issues bold forecasts follows the pattern that career-concern theory predicts, and the bold forecasts are the better ones.

## Method
The authors classify each analyst forecast revision as bold or herding by where it lands relative to the consensus and the analyst's own prior forecast. They relate the chance of a bold forecast to analyst traits, then compare the accuracy of bold and herding forecasts. Only the abstract was read.

## Key findings
- Boldness is more likely for analysts with better past accuracy, at larger brokerages, and with more experience.
- Boldness is less likely for analysts who cover more industries.
- Bold forecasts land closer to actual earnings than herding forecasts do.
- Herding revisions are more strongly tied to the analyst's remaining forecast error than bold revisions are.
- The authors conclude bold forecasts carry more of the analyst's private information.
- No sample size or accuracy gap was read on an opened page. Not verified.

## Replication and critique
- No retraction (OpenAlex record).
- It agrees with [[hong-2000-analysts-career-concerns]] on experience and boldness.
- The traits that predict boldness also mark ability and resources. The abstract itself names both career concerns and ability, so the design does not isolate the career motive.
- [[bernhardt-2006-who-herds]] disputes classifications built on distance from consensus.
- [[jegadeesh-2010-do-analysts-herd]] finds that analysts at larger brokerages herd more in their recommendations. Here brokerage size goes with boldness in earnings forecasts. The sign differs and so does the outcome, so the two do not test the same thing, but the career-concern story does not predict both.

## What it changes in the map
It adds a second, independent data pattern for the analyst herding claim and shows a cost of herding: less information reaches investors. The career interpretation remains one of two that fit.

## Cards that depend on it
As of 2026-12-26 these files cite the note: cards [[reputational-herding]], [[analyst-herding]]; claim [[analysts-herd-for-career-reasons]].
