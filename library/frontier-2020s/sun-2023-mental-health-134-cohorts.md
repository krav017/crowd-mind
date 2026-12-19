---
id: sun-2023-mental-health-134-cohorts
type: source-note
title: "Comparison of mental health symptoms before and during the covid-19 pandemic: evidence from a systematic review and meta-analysis of 134 cohorts"
authors: ["Sun, Ying", "Wu, Yin", "Fan, Suiqiong", "Dal Santo, Tiffany", "Li, Letong", "Jiang, Xiaowen", "Li, Kexin", "Wang, Yutong", "Tasleem, Amina", "Krishnan, Ankur"]
year: 2023
venue: "BMJ"
doi_or_url: 10.1136/bmj-2022-074224
verified: true
verified_via: https://api.openalex.org/works/doi:10.1136/bmj-2022-074224
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: minor
  date: 2026-12-13
  signoff:
    - verdict: minor
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "OpenAlex abstract re-fetched: 94,411 titles, 137 studies, 134 cohorts, 11 April 2022, SMDs 0.11, 0.05, 0.12 with their intervals, women 0.20 to 0.22, three two-timepoint studies, 77% high income. All match; Crossref confirms volume 380, e074224."
        - "Correction record https://api.crossref.org/works/10.1136/bmj.r2427 re-fetched: BMJ 391:r2427, 19 November 2025, update-to correction of this DOI. Notice text retried at bmj.com by web fetch: HTTP 403. Signed because the note says plainly that the correction was not read and that its numbers are those of the 2023 version."
      fixes:
        - "Thesis said the crisis does not appear in 'the best longitudinal data'; the abstract warns of high risk of bias and heterogeneity. Narrowed to 'these cohort data'."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "though the authors warn of high risk of bias in many studies."
      after: "though the authors warn that many studies carry a high risk of"
    - before: "- The authors report high risk of bias in many studies and"
      after: "- The authors report substantial heterogeneity and, in many studies, a high"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
Across cohorts measured before and during the pandemic, mental health in the general population barely moved. The widely reported mental health crisis does not appear in these cohort data, though the authors warn that many studies carry a high risk of bias.

## Method
A systematic review and meta-analysis in volume 380, article e074224. It includes 137 studies from 134 cohorts, found among 94,411 titles screened up to 11 April 2022. Eligible studies compared 2018 to 2019 with 2020 or later in largely the same people. Random-effects models pooled changes in general mental health, anxiety and depression. Abstract read on OpenAlex. Only the first ten authors of a longer list are recorded here.

## Key findings
- General population, general mental health: standardized mean difference 0.11, 95% interval -0.00 to 0.22. No clear change.
- Anxiety: 0.05, interval -0.04 to 0.13. No change.
- Depression: 0.12, interval 0.01 to 0.24. Minimal worsening.
- Women: all three outcomes worsened by small amounts, 0.20 to 0.22.
- In three studies with two pandemic time points, symptoms were unchanged or rose and then returned to earlier levels.
- 77% of studies came from high-income countries.

## Replication and critique
- Not retracted. Correction: the Crossref record https://api.crossref.org/works/10.1136/bmj.r2427 was opened on 2026-12-13. It is a BMJ correction notice, BMJ 391:r2427, dated 19 November 2025, with the same title as the article and an update-to link of type correction pointing at 10.1136/bmj-2022-074224. The record has no abstract and no authors. The notice text could not be read: bmj.com returned 403 to both curl and a web fetch, the PMC copy (PMC9992728) returned a bot check, and Europe PMC and PubMed do not index the notice. What the correction changes is therefore not verified. Until someone reads it, treat the numbers above as those of the original 2023 version.
- The authors report substantial heterogeneity and, in many studies, a high risk of bias.
- Most data come from 2020. Later years are thin.
- Loneliness itself did rise slightly: [[ernst-2022-loneliness-meta-analysis]].
- The outcomes are symptoms, not social behaviour such as time spent with others.

## What it changes in the map
It is the main opposing source for the residue claim. The average person shows resilience and return to baseline. A residue claim can survive only in the narrow form: specific cohorts, and social behaviour not symptoms. The result for women shows that subgroup effects exist.

## Cards that depend on it
Isolation residue; resilience after shocks; pandemic social effects; mental health crisis narrative.
