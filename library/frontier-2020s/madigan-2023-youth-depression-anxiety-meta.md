---
id: madigan-2023-youth-depression-anxiety-meta
type: source-note
title: "Changes in Depression and Anxiety Among Children and Adolescents From Before to During the COVID-19 Pandemic: A Systematic Review and Meta-analysis"
authors: ["Madigan, Sheri", "Racine, Nicole", "Vaillancourt, Tracy", "Korczak, Daphne J.", "Hewitt, Jackson M. A.", "Pador, Paolo", "Park, Joanne L.", "McArthur, Brae Anne", "Holy, Celeste", "Neville, Ross D."]
year: 2023
venue: "JAMA Pediatrics, 177(6), 567-581"
doi_or_url: 10.1001/jamapediatrics.2023.0846
verified: true
verified_via: https://api.crossref.org/works/10.1001/jamapediatrics.2023.0846
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record re-opened 2026-12-13 at Crossref (JAMA Pediatrics 177(6), from page 567, ten authors) and OpenAlex abstract: 53 cohorts, 12 countries, 87 estimates, 40,807 and 33,682; depression SMC 0.26 (0.19-0.33), female 0.32 (0.21-0.42), mid to high income 0.35, Europe 0.35, North America 0.25; anxiety 0.10 (0.04-0.16). All match."
redteam_round2:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 2, part B, from scratch"
  checked:
    - "Crossref (verified_via; JAMA Pediatrics 177(6), p. 567, 1 June 2023, ten authors; no update-to or updated-by) and OpenAlex (is_retracted false) re-opened. Every number checked against the abstract: 53 cohorts, 12 countries, 87 estimates, 40,807 and 33,682; depression 0.26 (0.19-0.33); female 0.32 (0.21-0.42); mid to high income 0.35 (0.07-0.63); Europe 0.35; North America 0.25; anxiety 0.10 (0.04-0.16); search dates 1 January 2020 to 17 May 2022. All match. evidence_type meta-analysis is right. Linked notes sun-2023 and prati-2021 say what the note claims."
  fixes:
    - "Method: 'systematic review and meta-analysis of longitudinal' shared a 7-word run with the abstract; reworded. 'Measured the same young people' narrowed, since the pre and during samples differ in size."
    - "Replication and critique: a published letter (Daly 2023, doi 10.1001/jamapediatrics.2023.3046) and the authors' reply (doi 10.1001/jamapediatrics.2023.3043), both listed by PubMed as comments on this paper, were missing. Added with their bibliographic data; their text has no abstract and was not opened, so their content is marked not verified."
  requests:
    - "Librarian (not blocking): open the Daly letter and reply if a readable copy exists and record what they dispute."
---
## Thesis
Depression symptoms in children and adolescents rose during the pandemic, most clearly in girls and in better-off families. Anxiety rose only slightly.

## Method
A meta-analysis, with a systematic review, of longitudinal cohorts of young people under 19, each measured before and during the pandemic. Medline, Embase and PsycInfo searched for studies published 1 January 2020 to 17 May 2022. Outcome: standardized mean change (SMC) in depression and anxiety symptoms. Abstract read in the Crossref record and in OpenAlex (https://api.openalex.org/works/doi:10.1001/jamapediatrics.2023.0846). Full text not read. Crossref lists the venue as JAMA Pediatrics; OpenAlex uses the journal's former name.

## Key findings
All from the abstract.
- 53 cohort studies from 12 countries, 87 estimates, 40,807 young people before and 33,682 during the pandemic.
- Depression: SMC 0.26 (95% CI 0.19-0.33).
- Larger in girls: 0.32 (0.21-0.42). Mid to high income: 0.35 (0.07-0.63). Europe 0.35, North America 0.25.
- Anxiety: SMC 0.10 (0.04-0.16), a slight rise.

## Replication and critique
No retraction or correction in Crossref or OpenAlex (checked 2026-12-13). A published letter by Daly (JAMA Pediatrics 177(11), pp. 1237-1238, doi 10.1001/jamapediatrics.2023.3046) and a reply by Neville and Madigan (p. 1238, doi 10.1001/jamapediatrics.2023.3043) are listed by PubMed as comments on this paper (PMIDs 37603357 and 37603362). The letter's title says it re-examines quality assessment and effect size reporting among the studies showing major changes in depressive symptoms. Neither item has an abstract and their text was not opened, so what they dispute is not verified. Pre-post cohort designs cannot separate the pandemic from normal age-related rises in symptoms or from a pre-existing upward trend in youth depression. The all-age synthesis [[sun-2023-mental-health-134-cohorts]] found minimal change on average but worse outcomes in women; this paper finds the youth signal stronger. [[prati-2021-lockdown-meta-analysis]] found small effects across ages.

## What it changes in the map
Young people, and girls in particular, are the subgroup where a pandemic mental health effect is clearest. That matters for any claim about a cohort that carries a residue.

## Cards that depend on it
Pandemic social effects. Adolescent mental health trends. Isolation residue.
