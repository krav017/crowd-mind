---
id: da-2020-harnessing-wisdom-crowds
type: source-note
title: "Harnessing the Wisdom of Crowds"
authors: ["Da, Zhi", "Huang, Xing"]
year: 2020
venue: "Management Science, 66(5), 1847-1867"
doi_or_url: 10.1287/mnsc.2019.3294
verified: true
verified_via: https://api.openalex.org/works/doi:10.1287/mnsc.2019.3294
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref and OpenAlex re-fetched: metadata and dates match; no retraction flag. Every finding, including the November 2015 switch, is in the abstract; no sample or effect sizes used."
  redteam:
    - "red-team 2026-12-13 (second pass): FAIL, fixed in place: the first finding repeated a 17-word abstract sentence almost word for word (rule 3); rewritten in own words. Metadata, findings and the November 2015 date re-checked on OpenAlex and Crossref"
redteam_round3:
  date: 2026-12-14
  verdict: pass
  auditor: skeptic
  scope: "gate 5 red-team round 3, part B (seed 20261219), from scratch"
  checked:
    - "Crossref (Management Science 66(5), 1847-1867, May 2020, two authors, no update-to or updated-by) and OpenAlex (verified_via; online 1 August 2019; is_retracted false; green open access through the SSRN copy) re-opened. Every finding is in the abstract: more public information viewed, less weight on private information; better individual forecasts, worse consensus; randomized restriction by stock and user gave a better consensus; blind platform from November 2015. No numbers are used. evidence_type primary-study is right."
    - "Version and critique search: the SSRN copy is the earlier working paper of the same work. All 192 OpenAlex citing works read by title, with abstracts opened for the nine that touch Estimize or herding (for example Yan and colleagues 2026, an observational study of opinion leaders on an investment platform); none is a comment, reply, reanalysis or replication. Linked notes frey-2021 and becker-2019 exist and are verified; the statements about them match."
    - "Wording: no 6-word run shared with the abstract beyond two short design phrases; no quote."
---
## Thesis
Seeing others' forecasts first makes each forecaster better and the crowd worse. People lean on the public numbers, so their private information never reaches the average.

## Method
Field data and field experiments on Estimize.com, a platform where users post corporate earnings forecasts. The authors tracked how much public information each user viewed before forecasting. Because viewing is a choice, they then ran experiments with the platform that withheld others' forecasts for randomly selected stocks and users. Record and abstract opened via OpenAlex; volume, issue and pages cross-checked at https://api.crossref.org/works/10.1287/mnsc.2019.3294. OpenAlex dates online release August 2019; the issue is May 2020. Sample sizes and effect sizes are not in the abstract, so none are given here.

## Key findings
- Users who looked at more of the public forecasts leaned less on what they knew privately.
- That raised the accuracy of individual forecasts and lowered the accuracy of the consensus.
- In the randomized experiments, forecasts made without sight of others gave a more accurate consensus.
- The platform switched to a blind design from November 2015.

## Replication and critique
No retraction in OpenAlex or Crossref. No replication or critique found. The task is one domain, quarterly earnings, with a skilled and self-selected crowd. The paper does not test evenly connected networks or discussion; it tests seeing the running public record before one's own first answer. That is the sequential setting of [[frey-2021-sequential-wisdom]], from an unrelated team and with a different method, and both find the aggregate suffers. It does not conflict with [[becker-2019-wisdom-partisan-crowds]], where influence came only after an independent first estimate. This is market mechanism evidence, not guidance on any security.

## What it changes in the map
It is randomized field evidence for the harmful case: exposure before the first judgment. Together with the sequential voting experiments it locates the damage in the order of events.

## Cards that depend on it
Wisdom of crowds. Herding among forecasters. Information cascades.
