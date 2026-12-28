---
id: rebechi-2024-loneliness-five-countries
type: source-note
title: "Loneliness during the COVID-19 pandemic: Evidence from five European countries"
authors: ["Rebechi, Alessio", "Lepinteur, Anthony", "Clark, Andrew E.", "Rohde, Nicholas", "Vögele, Claus", "D'Ambrosio, Conchita"]
year: 2024
venue: "Economics & Human Biology"
doi_or_url: 10.1016/j.ehb.2024.101427
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.ehb.2024.101427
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
redteam_round5:
  date: 2026-12-14
  verdict: pass
  auditor: skeptic
  checked:
    - "Gate 5 red-team round 5, part B (seed 20261221), from scratch. Crossref (https://api.crossref.org/works/10.1016/j.ehb.2024.101427): title, six authors, volume 55, article 101427, December 2024 issue, no update-to, updated-by or relation. OpenAlex (verified_via): online 2024-08-20, is_retracted false, earlier versions IZA DP 17223 and SSRN 4926541 (submitted versions; no later revision)."
    - "Abstract re-read: every Thesis and Key findings line matches. evidence_type primary-study is right."
    - "IZA DP 17223 opened (https://docs.iza.org/dp17223.pdf, 40 pages, submitted version, author order differs): COME-HERE started in April 2020, so 'no measurement from before the pandemic' holds; the age profile by wave is shown only in appendix figures, so the note's caution that the abstract does not say whether the age gap held in each year stands."
    - "Critique search: OpenAlex cites:W4401794226 (27 works listed, all titles read): no comment, reply, correction or replication. Europe PMC record for PMID 39167991: no comment or correction list. No 7-word run shared with the abstract or the IZA text."
    - "Citing files checked: frontier/review.md and frontier-pandemic-collective-behaviour (youngest loneliest, no pre-2020 baseline) and orben-2020 note match. Mismatch outside this unit, reported: ledger/claims/lasting-isolation-residue.md says the youngest were the loneliest 'through 2022', which this note says the abstract does not support."
redteam_round3:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 3, part A (seed 20261219), from scratch"
  checked:
    - "OpenAlex (verified_via) re-opened: title, six authors, Economics and Human Biology 55, 101427, online 20 August 2024, is_retracted false, open access (hybrid), 28 citing works; earlier versions listed as IZA DP 17223 and SSRN 4926541. Crossref re-opened: same title and six authors, volume 55, article 101427, December 2024 issue, no update-to or updated-by."
    - "Every Thesis and Key findings claim checked against the abstract: April 2020 peak, U-shape in 2020, stable in 2021 and 2022; women lonelier; partner, education, income and work protective; age profile shifted to the youngest; containment raised and economic support lowered loneliness; recent deaths minor. All supported. evidence_type primary-study is right."
    - "Critique search: all 27 OpenAlex citing works (cites:W4401794226) listed by title; none is a comment, reply, critique or replication. PubMed 39167991 has no CommentsCorrections entry. Full text not reachable (IZA 403; EconStor and HAL served HTML), so sample size and countries stay unverified, as the note says."
  fixes:
    - "Method shared a 7-word run with the abstract (the opening phrase on the survey data); reworded."
    - "What it changes said young adults carried the largest burden through 2022. The abstract reports the shifted age profile for the panel as a whole, not by year; narrowed."
librarian_fix:
  date: 2026-12-14
  agent: librarian
  reason: "Added countries, waves and sample size from IZA DP 17223 (https://docs.iza.org/dp17223.pdf, submitted version, opened 2026-12-14), with printed pages. Answered the age-gap question: the adjusted age gap is estimated on pooled waves (Table 2, p. 9); wave-by-wave raw means by age group are plotted in Appendix Figure A4 (p. 31). Status set to draft for skeptic re-check."
review:
  verdict: minor
  date: 2026-12-19
  reviewer: skeptic
  scope: "Full skeptic check from scratch on the version that cites IZA DP 17223. The red-team blocks above cover the abstract-only text and do not count for the IZA details."
  checks:
    - "Sources opened 2026-12-19: Crossref https://api.crossref.org/works/10.1016/j.ehb.2024.101427 (six authors, volume 55, article 101427, no update-to, updated-by or relation); OpenAlex (verified_via; W4401794226, is_retracted false); IZA DP 17223 at https://docs.iza.org/dp17223.pdf (40 pages; printed page = PDF page minus 3), read as text, with Appendix Figure A4 (printed p. 31, PDF p. 34) rendered and read as an image."
    - "Every IZA detail traced: five countries (p. 1); ten waves (pp. 2, 5, 13); December 2022 in the introduction (p. 1) against late November 2022 in the data section and conclusion (pp. 5, 13); Qualtrics, adults 18 or over, first wave nationally representative (pp. 4-5); 70% of observations from people aged 40 or over (p. 6); 8-item scale scored 8 to 32 (p. 5); peak 16.75 in April 2020, about 16.3 from 2021, attrition reweighting (p. 7); OLS then fixed effects (pp. 7-8)."
    - "Sample size, checked at the coordinator's request for the librarian: the text (p. 6) and Table 1 (p. 24) give 52,987 observations on 11,059 respondents. Table 2 (p. 25), Table 3 (p. 26) and Appendix Tables A3 (p. 34), A4 (p. 35) and A6 (p. 37) print 10,316 individuals for the same 52,987 observations. The gap is 743. The paper does not explain it. The note recorded only 11,059; both are now recorded."
    - "Age gap: the 23.4% and 44.8% figures are in the text on p. 9, which reports column (3) of Table 2. Table 2 itself is on printed p. 25, with coefficients -0.234 (ages 40 to 64) and -0.448 (65 and over) against the 18 to 39 reference group. The negative signs mean the older groups are less lonely, so the word 'lower' on p. 9 is a slip, as the note says."
    - "Appendix Figure A4 (p. 31), read as an image: three lines of raw mean scores by age group over ten waves, April 2020 to November 2022; the 18 to 39 line is the highest at every wave. The paper has two figures labelled A4 (age histograms on p. 27 and this one on p. 31)."
    - "Abstract statements (Thesis, Key findings) re-checked against the OpenAlex abstract: all supported."
    - "Critique search: 27 OpenAlex citing works (cites:W4401794226) re-listed and titles read; no comment, reply, correction or replication. Crossref shows no update."
    - "evidence_type primary-study is right (one observational panel, no preregistration stated). independence_group left empty: no other library note uses COME-HERE data (library grep for COME-HERE and for the six surnames)."
    - "Not checked: the journal version's tables. The journal article is open access, but only the IZA submitted version was read in full, so page numbers and counts are the IZA ones."
  fixes:
    - "Sample line now gives both respondent counts (11,059 in the text and Table 1; 10,316 in the regression tables) with pages, and says the paper does not explain the difference."
    - "Age-gap locator changed from 'Table 2, p. 9' to text p. 9 with Table 2 on p. 25; coefficients added."
    - "Added two facts the note left out that bear on the age finding: who left the panel (p. 5) and that the attrition-weighted regressions keep the age pattern (p. 12, Table A4)."
    - "Two 7-word runs shared with the IZA text (the country list and the sample-size phrase) reworded."
---
## Thesis
Loneliness during the pandemic followed policy. It rose when governments tightened containment and fell when they gave economic support. The pandemic also changed who is loneliest.

## Method
COME-HERE, a survey that re-interviewed the same people every quarter in five European countries, from 2020 to 2022. Published in volume 55, article 101427. The authors chart prevalence over time, model individual predictors of loneliness, and relate loneliness to containment rules, economic support and recent deaths. Abstract read on OpenAlex.

Details below come from the submitted version, IZA Discussion Paper 17223 (https://docs.iza.org/dp17223.pdf, 40 pages, opened 2026-12-14; OpenAlex lists it as an earlier version of the journal article). Page numbers are printed pages. Whether the journal version changed any figure was not checked.
- Five countries (p. 1): Germany, France, Spain, Italy, Sweden.
- Waves: 10, about three months apart, April 2020 to November 2022 (pp. 2, 5, 13). The introduction says December 2022 (p. 1); the data section and conclusion say the last wave was in late November 2022 (pp. 5, 13).
- Sample: adults aged 18 or over, recruited through Qualtrics; the first wave was drawn to be nationally representative by age, gender and region (pp. 4-5). The estimation sample has 52,987 observations. The paper gives two counts of the people behind them: 11,059 in the text (p. 6) and in Table 1 (p. 24), and 10,316 in the regression tables (Table 2, p. 25; Table 3, p. 26; Appendix Tables A3, A4 and A6, pp. 34, 35, 37). The difference is 743 and the paper does not explain it. Cite the count together with the table it comes from. About 70% of observations come from people aged 40 or over (p. 6).
- Attrition: the people who dropped out were more often young, male, less educated or on lower incomes (p. 5). A refresher sample of about 3,000 joined in November 2021 (p. 5).
- Measure: the 8-item UCLA Loneliness Scale, scored 8 to 32 (p. 5). The mean peaked at 16.75 in April 2020 and settled near 16.3 from 2021 (p. 7).
- Models: OLS with wave and country dummies, then individual fixed effects (pp. 7-8). The lonelier respondents were more likely to drop out; reweighting for attrition raises levels but leaves the time pattern unchanged (p. 7).

## Key findings
- Loneliness peaked in April 2020.
- It followed a U-shape through the rest of 2020, then stayed fairly stable through 2021 and 2022.
- Women were lonelier. A partner, education, income and work were protective, as before the pandemic.
- The age profile shifted: the youngest became the loneliest group.
- Containment policy raised loneliness. Government economic support lowered it.
- The number of recent deaths had only a minor effect.

## Replication and critique
- No retraction on the OpenAlex record. No replication found.
- The panel starts in 2020, so it has no measurement from before the pandemic. The claim that the age profile shifted rests on comparison with earlier literature.
- How the age gap is shown (IZA DP 17223). The adjusted estimate is pooled across all ten waves: the text on p. 9 reports column (3) of Table 2, where people aged 18 to 39 differ from those aged 40 to 64 by 23.4% of a standard deviation and from those 65 and over by 44.8%. Table 2 itself is printed on p. 25; its coefficients are -0.234 and -0.448 for the two older groups, with ages 18 to 39 as the reference. The attrition-weighted version (Table A4, p. 35) keeps the pattern (p. 12). No year-by-year regression of the age gap is reported. The only wave-by-wave view is Appendix Figure A4 (p. 31), which plots raw mean scores for the three age groups in each wave; in that figure the 18 to 39 line sits above the other two in all ten waves. So the age gap appears in every wave as an unadjusted average, and only as a pooled figure once controls are added.
- A wording slip in the IZA text: p. 9 says the youngest group scores "lower", while the negative coefficients for the older groups in Table 2 (p. 25) and the rest of the paper say loneliness falls with age. The sentence reads as a typo; the direction used here is the one the paper states everywhere else.
- Younger respondents left the panel at a higher rate (p. 5), so the young people who stayed may differ from those who left. The authors' reweighting addresses this only for the traits they observe.
- The data stop in 2022. Lasting effects after that are not covered.
- Pooled before-and-after evidence shows a small average rise: [[ernst-2022-loneliness-meta-analysis]].

## What it changes in the map
It supports the cohort part of the residue claim: in this 2020 to 2022 panel the youngest were the loneliest age group, a shift from the age profile in work before the pandemic. The submitted version shows the youngest group above the others in the raw means of every wave to November 2022 (Appendix Figure A4), but the adjusted age gap is a pooled estimate, not a per-year one. It ties the effect to policy stringency, which gives the hypothesis a dose-response test across countries. The mechanism for an age effect is argued in [[orben-2020-social-deprivation-adolescence]].

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[need-to-belong]]`; claims: `[[lasting-isolation-residue]]`; frontier: `[[frontier-pandemic-collective-behaviour]]`, `[[review]]`; other notes: `[[orben-2020-social-deprivation-adolescence]]`.

Isolation residue; loneliness; cohort effects; policy effects on social behaviour.
