---
id: maier-2022-nudging-publication-bias
type: source-note
title: "No evidence for nudging after adjusting for publication bias"
authors: ["Maier, Maximilian", "Bartoš, František", "Stanley, T. D.", "Shanks, David R.", "Harris, Adam J. L.", "Wagenmakers, Eric-Jan"]
year: 2022
venue: "Proceedings of the National Academy of Sciences, 119(31), e2200300119"
doi_or_url: 10.1073/pnas.2200300119
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2200300119
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: critique
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
---
## Thesis
The average nudge effect reported in the largest meta-analysis of nudging mostly disappears once publication bias is corrected. Some individual nudges may still work, because effects vary a lot between studies.

## Method
A published letter that reanalyses the dataset of Mertens and colleagues (2021, PNAS, doi 10.1073/pnas.2107346118). That meta-analysis pooled more than 200 studies and reported an average effect of d = 0.45 (Mertens abstract, read at OpenAlex). It later received a publisher correction (doi 10.1073/pnas.2204059119, Crossref listing seen); the letter states that it analyses the corrected dataset. The letter applies robust Bayesian meta-analysis, which averages over selection models and regression-based bias corrections, and reports Bayes factors for the absence of an effect. The record was opened at Crossref. The full open-access text was read at Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9351501/fullTextXML).

## Key findings
Numbers are from the letter's text and Table 1.
- Unadjusted pooled effect in the reanalysis: d = 0.43. Bias-adjusted: d = 0.04, with an interval from 0.00 to 0.14.
- For the overall effect the evidence is undecided, not proof of zero. Using only each study's most precise estimate gives d = 0.11 and weak evidence for an effect.
- Evidence against an average effect is clear for the information category and moderate for the assistance category. It is undecided for structure nudges such as defaults.
- Strong evidence of publication bias in nearly every subset; the food domain is the exception when only the most precise estimates are used.
- Heterogeneity is present almost everywhere.

## Replication and critique
No retraction is listed. Two other letters criticised the same meta-analysis in the same issue: one by Szaszi and colleagues, and one by Bakdash and Marusich on left-truncated effects. The original authors replied (PNAS, e2202928119, listed in the Europe PMC record; not opened). The title overstates the result: the letter's own text reports undecided evidence overall and stresses heterogeneity. Bias-correction methods also rest on assumptions and can over-correct when studies differ widely. Independent evidence points the same way without relying on those corrections: DellaVigna and Linos (2022, Econometrica, doi 10.3982/ECTA18709, abstract read at OpenAlex) compared 126 trials run by two US nudge units with published academic trials. The average effect was 1.4 percentage points in the nudge units against 8.7 in the journals, and they attribute most of the gap to selective publication and low power. That supports a small, non-zero average effect.

## What it changes in the map
It cuts the expected size of a generic nudge from small-to-medium to near zero on average. The useful question becomes which nudge, where, for whom.

## Cards that depend on it
Nudges and choice architecture. Defaults. Social norm messaging. Publication bias in behavioural science. Effect size shrinkage from lab to field.
