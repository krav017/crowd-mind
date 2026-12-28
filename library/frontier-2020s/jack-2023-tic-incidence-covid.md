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
last_checked: 2026-12-19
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
librarian_fix_r6:
  date: 2026-12-19
  answers: gate 5 red-team round 6 request to read the full text
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9932691 (HTTP 200): full text with Tables 1 to 3, PMC9932691."
    - "https://ars.els-cdn.com/content/image/1-s2.0-S2589537023000342-gr1_lrg.jpg (HTTP 200): Fig. 1 image, read by eye. The same image answered 404 at the PMC address and 403 at Europe PMC."
    - "https://api.crossref.org/works/10.1016/j.eclinm.2023.101857 (HTTP 200): five authors, volume 57, article 101857, no update notice."
    - "https://api.openalex.org/works/doi:10.1016/j.eclinm.2023.101857 (HTTP 200): not retracted."
  confirmed_against_text:
    - "Monthly rates for girls 12 to 18 (Results, Incidence rates of tics): 2.0 May 2020, 4.5 June 2020, 11.5 July 2020, about 20 September to December 2020, peak 24.7 March 2021, then decline, above the pre-pandemic level in December 2021. Each value also agrees with Fig. 1 read by eye."
    - "Table 2 first records and person-years for 2015-2019, 2020 and 2021; Table 3 rate ratios; Table 1 shares."
    - "Peak in March 2021, close to when the third national lockdown ended (Discussion); July 2020 jump as the first lockdown eased (Results); restrictions in force until April 2021 (Introduction); follow-up ends 31 December 2021 (Methods)."
  changes:
    - "Method rewritten to state what was read; 'Full text not read' removed. Dataset build, follow-up rules, outcome definition and exclusions added."
    - "Key findings extended with Table 2 counts, Table 3 ratios for all groups, the monthly series, the timing statements, and Table 1 comorbidity shares."
    - "Thesis: 'tic diagnoses' corrected to 'tic records', since the outcome is a coded record of tic symptoms; one sentence on the monthly shape added."
    - "Replication and critique now lists the authors' stated limits and marks the coding-practice caution as the librarian's own."
  seen_in_figure_only:
    - "A drop to roughly 9 per 10,000 person-years in January 2021 for girls 12 to 18. The text does not mention it. Reported as a by-eye reading."
  not_confirmed:
    - "Supplementary Tables S1 to S5 (code list, comorbidity by group, single-year rates, full and adjusted models) not opened."
    - "The exact dates of the three shaded periods in Fig. 1 are not printed in the text or caption."
  wording_check: "No run of 7 or more tokens shared with the full text or the abstract (script check, body and this block)."
review_r6_fix:
  date: 2026-12-19
  reviewer: skeptic
  verdict: pass
  answers: "librarian_fix_r6"
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9932691 (HTTP 200): full text with Tables 1 to 3, PMC9932691, read whole."
    - "https://ars.els-cdn.com/content/image/1-s2.0-S2589537023000342-gr1_lrg.jpg (HTTP 200, 2159 by 1308 pixels): Fig. 1, read by eye."
    - "https://api.crossref.org/works/10.1016/j.eclinm.2023.101857 and https://api.openalex.org/works/doi:10.1016/j.eclinm.2023.101857 (both HTTP 200): five authors, volume 57, 101857, no update-to, not retracted."
    - "OpenAlex cites filter for W4321132555 (HTTP 200): 18 works, titles screened."
  checked:
    - "Every body statement at its stated place. Methods: Aurum, March 2022 build; ages 4 to 18; 1 January 2015 to 31 December 2021; the four end-of-follow-up rules; code list reviewed by one co-author. Results: 1,788 and 170 excluded; 3,867,709; 14,734,062; 11,245 (7,113, 1,861, 2,271). Table 2: every event count, person-year total and rate in the note. Table 3: 0.99, 1.03, 1.18, 4.16; 1.13, 1.35, 1.55, 5.32. Table 1: 7.5%, 26.3%, 27.7%; anxiety 5.7%, 12.1%, 13.0%; depression 0.8%, 2.0%, 2.6%; self-harm 1.0%, 2.9%, 3.4%; eating disorders 0.5%, 0.9%, 1.5%; ADHD 9.6%, 7.8%, 8.6%, P = 0.048; girls 12 to 18 with ADHD 6.2%, 2.9%, 4.9%."
    - "Monthly series for girls 12 to 18 (Results, Incidence rates of tics): 2.0 May 2020, 4.5 June 2020, 11.5 July 2020 as the first lockdown eased, around 20 from September to December 2020, peak 24.7 in March 2021, then decline, with December 2021 still higher than before the pandemic. Restrictions until April 2021 and schools closed March to May 2020: Introduction. Peak late in the third national lockdown, and no rise at the first: Discussion. All match."
    - "By-eye values against the image: about 8.6 in January 2021 (note: roughly 9); about 15.5, 16.4 and 15.2 in April to June 2021 (note: roughly 15 to 16); about 9.0 to 11.2 from August to December 2021 (note: roughly 9 to 11); pooled 2015-2019 months about 1.5 to 3.5; the March 2021 point lies just inside the right edge of the third shaded band. The January 2021 value is not in the text; the note labels it and the other figure readings as read by eye and approximate, in the body and in seen_in_figure_only."
    - "Wording: no run of 7 tokens shared with the full text or the abstract. No quote."
    - "Critique check: Crossref update-to empty; OpenAlex not retracted; 18 citing titles screened, no comment, reply, correction or replication."
  fixes: []
  not_checked:
    - "Supplementary Tables S1 to S5."
---
## Thesis
By 2021, new tic records in English primary care were above the 2015-2019 level in every age and sex group; boys aged 4 to 11 first dipped slightly in 2020. The rise was far larger in girls aged 12 to 18 than in anyone else. Monthly data show that their rise began in summer 2020, not at the first lockdown, peaked in March 2021 and then fell, without returning to baseline by December 2021, when the data stop.

## Method
Population-based cohort built on CPRD Aurum (the Aurum database of the UK Clinical Practice Research Datalink), March 2022 build: coded primary-care records from general practices in England (Methods, Study design and participants).

- Who and when. People aged 4 to 18, in two bands (4-11 and 12-18), followed between 1 January 2015 and 31 December 2021. A person's follow-up stopped at the 19th birthday, on leaving the practice, at the practice's last data collection, or on 31 December 2021, whichever came first (same section). The data therefore end on 31 December 2021.
- Outcome. A person's first coded record of tic symptoms, motor or vocal, picked out with a code list that one co-author, a child and adolescent psychiatrist, reviewed (Methods, Outcome; abstract).
- Exclusions. 1,788 people with a tic record before entry and 170 with missing or unclassified sex (Results, first paragraph).
- Analysis. Years 2015-2019 pooled as baseline; 2020 and 2021 reported separately. Incidence per 10,000 person-years overall, by month and in four age-sex groups; negative binomial incidence rate ratios; a sensitivity model adds deprivation and region (Methods, Statistical analysis). The monthly plot shades the periods of lockdown and school closure in England (Fig. 1).

Read on 2026-12-19: the full text with Tables 1 to 3, PMC9932691, through https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9932691; the Fig. 1 image from the publisher's image server, https://ars.els-cdn.com/content/image/1-s2.0-S2589537023000342-gr1_lrg.jpg; and the Crossref record, https://api.crossref.org/works/10.1016/j.eclinm.2023.101857. The abstract was read earlier in OpenAlex. Supplementary Tables S1 to S5 were not opened.

## Key findings
From the full text unless marked. Rates are per 10,000 person-years.
- 3,867,709 children and young people, 14,734,062 person-years, 11,245 first tic records: 7,113 in 2015-2019, 1,861 in 2020 and 2,271 in 2021 (Results, first paragraph).
- Girls 12-18, incidence per 10,000 person-years with 95% CI. 2015-2019: 2.5 (2.3-2.7). 2020: 10.3 (9.5-11.3). 2021: 13.1 (12.1-14.1) (abstract; Table 2 prints 2.50, 10.32 and 13.07).
- Table 2, the first records and person-years behind the rates. Girls 12-18: 533 records over 2,128,279 person-years in 2015-2019; 489 over 473,712 in 2020; 628 over 480,430 in 2021. For 2020 and then 2021, the other groups: boys 12-18, 234 over 500,118 and 311 over 504,897; girls 4-11, 334 over 583,440 and 433 over 570,444; boys 4-11, 804 over 609,478 and 899 over 595,815.
- Their rate ratios against baseline were the highest of any group. 2020: 4.2 (3.6-4.8). 2021: 5.3 (4.7-6.0) (abstract; Table 3 prints 4.16 and 5.32). In 2020 neither male group changed significantly (0.99 and 1.03) and girls 4-11 rose a little (1.18). In 2021 every group was above baseline: 1.13 for boys 4-11, 1.35 for boys 12-18 and 1.55 for girls 4-11 (Table 3).
- Boys 12-18: 4.6, 4.7, 6.2. Girls 4-11: 4.9, 5.7, 7.6. Boys 4-11 stayed highest in absolute terms: 13.4, 13.2, 15.1 (abstract; Table 2).
- Girls 12-18 as a share of all first tic records: 7.5% (2015-2019), 26.3% (2020), 27.7% (2021) (Table 1).
- Monthly rates for girls 12-18 (Results, Incidence rates of tics): 2.0 in May 2020, 4.5 in June 2020 and 11.5 in July 2020; about 20 from September to December 2020; a peak of 24.7 in March 2021; then a decline, with the rate still above the pre-pandemic level in December 2021.
- Fig. 1, read by eye, agrees with each of those values and adds detail the text leaves out. The line for girls 12-18 drops sharply to roughly 9 in January 2021, between the autumn plateau and the March peak. It sits at roughly 15 to 16 from April to June 2021 and at roughly 9 to 11 from August to December 2021. The pooled 2015-2019 months for this group lie between roughly 1.5 and 3.5. These by-eye values are approximate.
- Timing against restrictions, as the authors describe it. Rates fell in all four groups at the start of the pandemic, in March and April 2020, and then rose (Results, Incidence rates of tics). No rise appeared at the start of the first national lockdown; the authors suggest that poor access to health services in those weeks may be part of the reason (Discussion, paragraph on monthly rates). The jump in July 2020 came as the first lockdown was eased (Results). The peak for teenage girls came in March 2021, close to when the third national lockdown ended (Discussion, first paragraph and paragraph on monthly rates). In Fig. 1 the March 2021 point sits at the right-hand edge of the third shaded period.
- When restrictions ended. The Introduction says lockdown restrictions began in March 2020 and, with periodic relaxations, stayed in force until April 2021, and that schools were closed from March to May 2020. On those dates the decline after the peak runs through the months after restrictions ended (my reading of the dates), and the series stops on 31 December 2021 with the rate still raised.
- Among people with a first tic record, recorded anxiety rose: 5.7% (2015-2019), 12.1% (2020), 13.0% (2021). Depression went from 0.8% to 2.0% and 2.6%, self-harm from 1.0% to 2.9% and 3.4%, and eating disorders from 0.5% to 0.9% and 1.5% (Table 1). ADHD overall: 9.6%, 7.8%, 8.6% (Table 1, P = 0.048; the Results text describes this as no significant change); among girls 12-18 with tics it fell from 6.2% to 2.9% and then 4.9% (Results, paragraph on characteristics).

## Replication and critique
No retraction or correction in Crossref or OpenAlex (checked 2026-12-13; Crossref re-opened 2026-12-19, no update notice; OpenAlex re-opened 2026-12-19, not retracted). Limits the authors state (Discussion, limitations paragraph): the accuracy and completeness of tic codes in primary care are uncertain and were not checked by independent clinical assessment; the records cannot separate tic disorders from functional tic-like symptoms; there were no data on family disruption, schooling at home or online and social media activity; some subgroups were too small to analyse; the design is observational and cannot show cause. The study measured no social media exposure at all. The Introduction notes that media coverage stressed social media, and the authors ask for research on it and on reduced contact with peers (Discussion, paragraph on monthly rates). Librarian's caution, not from the paper: coding practice and help-seeking may have shifted during the pandemic. The design shows timing, not cause: pandemic stress, social media and changed help-seeking all fit. It gives population rates that complement clinic series such as [[pringsheim-2021-functional-tic-like-behaviors]] and [[martino-2022-functional-tic-registry]]; [[conelea-2022-call-for-caution]] warns against labelling these presentations mass sociogenic illness.

## What it changes in the map
It is the population denominator the tic-outbreak story lacked. It confirms a sharp, sex- and age-specific rise in recorded tics in England. The monthly series gives the shape: no rise at the first lockdown, a climb from June 2020, a peak in March 2021, then a fall that had not reached baseline when the data stop in December 2021. The paper holds no exposure data, so it cannot test a social media route; it can only date the rise.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[social-media-induced-illness]]`; claims: `[[mass-social-media-induced-illness]]`; cases: `[[tiktok-tics-2021]]`; frontier: `[[frontier-pandemic-collective-behaviour]]`, `[[hypothesis-tic-wave-recedes-with-restrictions]]`, `[[review]]`.

Mass psychogenic illness. Social media contagion of symptoms. Adolescent girls as a high-risk group.
