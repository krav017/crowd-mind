---
id: kim-2025-correlated-llm-errors
type: source-note
title: "Correlated Errors in Large Language Models"
authors: ["Kim, Elliot", "Garg, Avi", "Peng, Kenny", "Garg, Nikhil"]
year: 2025
venue: "arXiv 2506.07962; accepted to ICML 2025 (arXiv comment)"
doi_or_url: https://arxiv.org/abs/2506.07962
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2506.07962
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: minor
  date: 2026-12-13
  signoff:
    - verdict: minor
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "arXiv API re-fetched (HTTPS): four authors, posted 9 June 2025, comment 'Accepted to ICML 2025'. OpenAlex lists ICML 2025. 350+ models, two leaderboards plus resume screening, 60% agreement when both err, shared architecture and provider, LLM-as-judge and hiring: all match the abstract."
      fixes:
        - "Thesis said the most accurate models share errors 'most'. The abstract describes the errors of the larger, more accurate models as highly correlated, without ranking them as the most correlated. Reworded."
redteam_r7:
  verdict: fail
  date: '2026-12-20'
  reviewer: skeptic
  opened:
  - 'http://export.arxiv.org/api/query?id_list=2506.07962 (200): one version, v1 of 9 June 2025, comment Accepted to ICML 2025, four authors.'
  - 'https://arxiv.org/abs/2506.07962 (200): submission history shows v1 only.'
  - 'https://api.openalex.org/works/doi:10.48550/arxiv.2506.07962 (200): ICML, pages 30038-30066, is_retracted false; abstract rebuilt.'
  - 'Title screen of all 306 works citing it on OpenAlex for comment, reply, critique, replication or correlation: no reply or correction; the human-AI forecasting paper (doi 10.1098/rstb.2024.0456) measures human-model correlation, not model-model, and is already in hypothesis-model-ensembles-share-errors.'
  reasons:
  - 'Copied wording. Key findings, third bullet (old wording in git history): it shared an 8-word run with the abstract, in the clause on larger and more accurate models. Fix: rewrite in own words, for example ''The bigger and better models erred alike, even when they came from different makers and designs.'''
  - All numbers and claims otherwise match the abstract (350+ models, two leaderboards and resume screening, 60% agreement when both err, shared architecture and provider, LLM-as-judge and hiring).
  not_changed: Body not edited.
librarian_fix_r7:
  date: '2026-12-20'
  agent: librarian
  opened:
  - 'http://export.arxiv.org/api/query?id_list=2506.07962 (200): abstract re-read.'
  changed:
  - location: Key findings, third bullet
    old_gist: 'Larger, more accurate models share errors across architectures and providers, worded with an 8-word run from the abstract.'
    new_gist: 'Same finding in own words: bigger, better-scoring models tended to make the same mistakes, even across companies and designs.'
  - location: Method, first sentence
    old_gist: 'Over 350 models, two public leaderboards and a resume-screening task (6-word run with the abstract).'
    new_gist: 'Same content reworded: two public leaderboards plus a task in which models screened resumes.'
  run_check: 'Whole body (frontmatter excluded) against the arXiv abstract re-fetched 2026-12-20, lowercase word tokens: no shared run of 7 words; after the Method rewording, no shared run of 6 words.'
recheck_r7:
  date: '2026-12-20'
  agent: skeptic
  verdict: pass
  scope: librarian_fix_r7 (Key findings bullet 3, Method sentence 1) and the whole note
  opened:
  - 'https://export.arxiv.org/api/query?id_list=2506.07962 (200): abstract re-read; four authors; comment Accepted to ICML 2025.'
  - 'https://api.openalex.org/works/doi:10.48550/arxiv.2506.07962 (200): ICML 2025 and arXiv locations, is_retracted false, 308 citing works.'
  checked:
  - 'Every Key findings bullet against the abstract: 350+ models, two leaderboards and resume screening, 60% agreement when both err, shared architecture and provider, larger and more accurate models share errors across makers, LLM-as-judge and hiring with algorithmic monoculture. All match.'
  - 'Twins agree: frontier-collective-intelligence-and-forecasting Unknown kim sub-bullet; hypothesis-model-ensembles-share-errors Error overlap bullet and Rival explanations.'
  - 'Copied-run check, body against the arXiv abstract, lower-case letter-and-digit tokens, quoted spans exempt: no shared run of 7 words, and none of 6.'
  - 'Strict YAML loader: no duplicate keys.'
  fixes: []
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; quoted source spans cut to at most one; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Language models from different makers are less different than assumed. When two models are wrong, they are often wrong in the same way, and larger, more accurate models share errors heavily even across makers.

## Method
Large-scale comparison of more than 350 language models, drawing on two public leaderboards plus a task in which models screened resumes. The authors measured how often pairs of models agree when both err, and what predicts that agreement (shared architecture, shared provider, accuracy). They then traced the effect on two uses: models judging other models, and hiring. Abstract read on the arXiv API record above, first posted 9 June 2025. OpenAlex lists it under ICML 2025 (DOI 10.48550/arxiv.2506.07962).

## Key findings
From the abstract.
- On one leaderboard dataset, two models that both erred gave the same wrong answer 60% of the time.
- Shared architecture and shared provider raise error correlation.
- The bigger, better-scoring models tended to make the same mistakes as each other, even when they came from different companies and used different designs.
- In hiring, this produces the uniform outcomes predicted by theory on algorithmic monoculture.

## Replication and critique
- No comment or retraction found. Published as a conference paper; no independent replication found in this session.
- The tasks are multiple-choice benchmarks and resume screening, not forecasts of future events. Whether the same correlation holds for forecasting is what [[khiani-2026-correlated-minds-prereg]] sets out to measure.
- Pulls against the hopeful reading of [[schoenegger-2024-silicon-crowd]]: if errors are shared, averaging many models buys less than averaging as many independent people.

## What it changes in the map
Direct evidence for the premise that model ensembles are not independent crowds. The diversity condition of the wisdom of crowds cannot be assumed for machines.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-model-ensembles-share-errors]]`, `[[review]]`; other notes: `[[abels-2025-hybrid-human-llm-crowds]]`, `[[khiani-2026-correlated-minds-prereg]]`, `[[schoenegger-2024-silicon-crowd]]`, `[[spiro-2026-oracles-fingerprint]]`.

Wisdom of crowds (diversity and independence condition). Frontier file hypothesis-model-ensembles-share-errors.
