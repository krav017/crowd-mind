---
id: kontalexi-2026-mean-vs-median
type: source-note
title: "Social influence and collective wisdom in sequential estimation"
authors: ["Kontalexi, Marina", "Gelastopoulos, Alexandros", "Analytis, Pantelis P."]
year: 2026
venue: "arXiv 2612.17048 (preprint)"
doi_or_url: https://arxiv.org/abs/2612.17048
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2612.17048
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: theory
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "arXiv API re-fetched (HTTPS): three authors, posted 10 December 2026, no journal reference. Mean-display convergence, median path dependence set by the copier share, 399 tasks, fast convergence with accuracy loss, and the exclusion fix all match the abstract. evidence_type theory accepted: the main results are proofs; the empirical test is stated as median-only."
---
## Thesis
Whether showing people earlier answers harms a crowd depends on which summary they see. Showing the running mean is safe; showing the running median can lock the crowd onto a poor answer when many people copy it.

## Method
Mathematical model of sequential estimation: each person combines a private belief with a displayed summary of earlier answers, under any continuous combining rule. The authors prove results for mean and median displays, then test predictions for the median case on data from a large crowd-wisdom experiment with 399 estimation tasks. Abstract read on the arXiv API record, first posted 10 December 2026. The source of the experimental data is not named in the abstract.

## Key findings
From the abstract.
- With a mean display, the system converges to one equilibrium and the crowd does no worse than independent answers.
- With a median display, the outcome is path-dependent, with a range of possible equilibria whose width depends only on the share of people who copy the signal.
- In the data, where many people copied the median, answers converged fast and crowd accuracy dropped substantially compared with independent answers.
- Proposed fix: leave out of the displayed median the answers of people who simply copied it.

## Replication and critique
- Preprint, three days old at checking; not peer reviewed. No comment found.
- The empirical test covers the median case only; the mean result is a proof.
- Offers a mechanism for the harm reported in [[frey-2021-sequential-wisdom]] and the mixed results of [[lorenz-2011-social-influence-wisdom]] versus [[jayles-2017-social-information]] and [[becker-2017-network-dynamics-wisdom]].

## What it changes in the map
The design choice "which statistic to show" matters as much as "whether to show". A displayed median plus heavy copying is a specific failure condition to check for.

## Cards that depend on it
Wisdom of crowds. Social influence on estimates. Frontier file hypothesis-exchange-helps-mean-hurts-vote.
