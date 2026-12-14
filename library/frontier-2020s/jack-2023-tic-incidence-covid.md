---
id: jack-2023-tic-incidence-covid
type: source-note
title: "Impact of the COVID-19 pandemic on incidence of tics in children and young people: a population-based cohort study"
authors: ["Jack, Ruth H.", "Joseph, Rebecca M.", "Coupland, Carol A. C.", "Hall, Charlotte L.", "Hollis, Chris"]
year: 2023
venue: "eClinicalMedicine, 57, 101857"
doi_or_url: 10.1016/j.eclinm.2023.101857
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.eclinm.2023.101857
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
  notes:
    - "Record re-opened 2026-12-13 at OpenAlex (abstract) and Crossref (eClinicalMedicine 57, 101857, five authors). 3,867,709 people, 14,734,062 person-years, 11,245 first records; girls 12-18 2.5, 10.3, 13.1 with rate ratios 4.2 and 5.3; boys 12-18, girls 4-11 and boys 4-11 rates all match. Minor: the Thesis says rates rose in every group; boys 4-11 dipped in 2020 (13.4 to 13.2) before rising in 2021, as the Key findings show. The authors' own interpretation says all groups increased, so left as is."
redteam_round2:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 2, part B, from scratch"
  checked:
    - "Crossref (eClinicalMedicine 57, 101857, March 2023, five authors; no update-to or updated-by) and OpenAlex (verified_via; is_retracted false) re-opened. All numbers checked against the OpenAlex abstract: 3,867,709; 14,734,062; 11,245; girls 12-18 2.5, 10.3, 13.1 with intervals; rate ratios 4.2 (3.6-4.8) and 5.3 (4.7-6.0); boys 12-18 4.6, 4.7, 6.2; girls 4-11 4.9, 5.7, 7.6; boys 4-11 13.4, 13.2, 15.1; rising share with anxiety. All match. evidence_type primary-study is right."
    - "Critique search: OpenAlex citing works filtered to letters, errata, comments and replications (none); Crossref title search (no comment or correction). Linked notes pringsheim-2021, martino-2022 and conelea-2022 exist and say what the note claims."
    - "Wording: 7-word runs with the abstract are only the dataset's proper name (UK Clinical Practice Research Datalink (CPRD) Aurum); accepted."
  fixes:
    - "Thesis said rates rose in every age and sex group during the pandemic; boys aged 4 to 11 dipped in 2020 (13.4 to 13.2). Narrowed to 'by 2021, above the 2015-2019 level in every group', with the 2020 dip stated."
redteam_round3:
  date: 2026-12-14
  verdict: pass
  auditor: skeptic
  scope: "gate 5 red-team round 3, part B (seed 20261219), from scratch"
  checked:
    - "Crossref (eClinicalMedicine 57, 101857, March 2023, five authors, no update-to or updated-by) and OpenAlex (verified_via; online 16 February 2023; is_retracted false) re-opened. Every number matches the abstract: 3,867,709 people, 14,734,062 person-years, 11,245 first records; girls 12-18 2.5 (2.3-2.7), 10.3 (9.5-11.3), 13.1 (12.1-14.1); rate ratios 4.2 (3.6-4.8) and 5.3 (4.7-6.0); boys 12-18 4.6, 4.7, 6.2; girls 4-11 4.9, 5.7, 7.6; boys 4-11 13.4, 13.2, 15.1; rising share with anxiety. The Thesis wording (above baseline by 2021 in every group, with the 2020 dip in boys 4-11) matches. evidence_type primary-study is right."
    - "Version and critique search: OpenAlex lists OSF preprint copies, earlier versions of the same work. All 18 OpenAlex citing works read by title, abstracts opened for the two with later trend data in their titles (a Korean claims study of mental-disorder visits, no tic series); Europe PMC (PMID 36820099) lists no comment or correction. No critique found. Linked notes pringsheim-2021, martino-2022 and conelea-2022 exist and are verified."
    - "Wording: 7-word runs with the abstract are only the dataset's proper name."
---
## Thesis
By 2021, new tic diagnoses in English primary care were above the 2015-2019 level in every age and sex group; boys aged 4 to 11 first dipped slightly in 2020. The rise was far larger in girls aged 12 to 18 than in anyone else.

## Method
Population-based cohort from the UK Clinical Practice Research Datalink (CPRD) Aurum, covering England. People aged 4-11 and 12-18, 1 January 2015 to 31 December 2021. First recorded motor or vocal tic. Years 2015-2019 pooled as baseline; 2020 and 2021 reported separately. Incidence rates per 10,000 person-years and negative binomial incidence rate ratios. Abstract read in OpenAlex; metadata cross-checked at https://api.crossref.org/works/10.1016/j.eclinm.2023.101857. Full text not read.

## Key findings
All from the abstract.
- 3,867,709 children and young people, 14,734,062 person-years, 11,245 first tic records.
- Girls 12-18, incidence per 10,000 person-years: 2.5 (95% CI 2.3-2.7) in 2015-2019, 10.3 (9.5-11.3) in 2020, 13.1 (12.1-14.1) in 2021.
- Their rate ratios against baseline: 4.2 (3.6-4.8) in 2020 and 5.3 (4.7-6.0) in 2021, the highest of any group.
- Boys 12-18: 4.6, 4.7, 6.2. Girls 4-11: 4.9, 5.7, 7.6. Boys 4-11 stayed highest in absolute terms: 13.4, 13.2, 15.1.
- Among people with tics, the share with mental health conditions such as anxiety rose during the pandemic.

## Replication and critique
No retraction or correction in Crossref or OpenAlex (checked 2026-12-13). Coded primary-care records do not separate classic tic disorders from functional tic-like behaviour, and coding practice may have shifted. The design shows timing, not cause: pandemic stress, social media and changed help-seeking all fit. The authors call for research on social and contextual drivers. It gives population rates that complement clinic series such as [[pringsheim-2021-functional-tic-like-behaviors]] and [[martino-2022-functional-tic-registry]]; [[conelea-2022-call-for-caution]] warns against labelling these presentations mass sociogenic illness.

## What it changes in the map
It is the population denominator the tic-outbreak story lacked. It confirms a sharp, sex- and age-specific rise in recorded tics in England.

## Cards that depend on it
Mass psychogenic illness. Social media contagion of symptoms. Adolescent girls as a high-risk group.
