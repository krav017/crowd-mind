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
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Table 1 opened at PMC9351501: information category 0.00 with a Bayes factor of 33.84 for no effect, and the other rows given: match. Mertens and colleagues opened in full at PMC8740589: norm messages sit in the information category: match. Neither paper is marked retracted at OpenAlex. Deps line equals a fresh grep. wording_check offline and a 7-word run test against both texts: 0 hits.", verdict: pass}
last_checked: 2026-12-27
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0240 (L-B, link only); Appendix A'
  opened:
  - 'library notes mertens-2021-effectiveness-of-nudging (d = 0.45, more than 200 studies), szaszi-2022-no-large-consistent-nudge-effects and dellavigna-2022-rcts-to-scale (126 trials, 1.4 and 8.7 points); DOIs and figures compared with this note.'
  changed:
  - 'Method and Replication and critique: the meta-analysis, the companion letter and the nudge-unit study are now links to their notes. No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line. Links that replace a DOI or record address: doi_or_url of each linked note matches the DOI removed; the sentences about those studies are otherwise unchanged. Checked: 10.1073/pnas.2107346118 and 10.3982/ECTA18709; the new link for the companion letter points at the note for PNAS e2200732119. Figures 0.45, 126, 1.4 and 8.7 unchanged. wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "The original authors' reply, which the note left unopened, was opened today in full text and is now summarised with its two sensitivity figures; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. Full text of the reply opened today at Europe PMC (PMC9351449): four authors, PNAS 119(31) e2202928119, one answer to three letters; publication bias accepted as a problem; 0.31 under moderate and 0.08 under severe bias; true effect likely smaller than the model's estimate; heterogeneity needs explaining; the letters' smaller estimates are reported and not disputed. Every new sentence agrees. Crossref records of the letter and the reply opened; no update notice. Minor fixes in place: the clause with the two figures shared a run of seven words with the reply and is reworded, no figure changed; the deps line now lists the cards social-proof and cialdini-principles, which cite the note since commit 26f4990.", verdict: minor}
librarian_twin_r6: {date: 2026-12-27, changed: "Key findings: figures for the information category added from Table 1, and the place of norm messages in that category from the full text of Mertens and colleagues, both opened today; deps line lists the citing files"}
librarian_twin_r8: {date: 2026-12-27, changed: "Method and Key findings: the Mertens average and the figure for norm messages now follow the publisher correction (notice opened today, PMC9171817), with the first-version figures beside them, and the figures Maier and colleagues used are named; deps line regenerated"}
skeptic_twin_r8: {date: 2026-12-27, checked: "Correction notice (PMC9171817), first version (PMC8740589) and the letter (PMC9351501) opened: 0.43 (0.38 to 0.48) against 0.45 (0.39 to 0.52), severe bias 0.08 against 0.03, social reference 0.36 (0.27 to 0.46) against 0.40 (0.29 to 0.51), 49 of 130 effects, corrected dataset in the letter's footnote. Dependents list checked by script. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
The average nudge effect reported in the largest meta-analysis of nudging mostly disappears once publication bias is corrected. Some individual nudges may still work, because effects vary a lot between studies.

## Method
A published letter that reanalyses the dataset of [[mertens-2021-effectiveness-of-nudging]]. That meta-analysis pooled more than 200 studies. Its average effect is d = 0.43 (0.38 to 0.48) after the publisher correction and was 0.45 (0.39 to 0.52) before it (doi 10.1073/pnas.2204059119; notice read through NCBI, PMC9171817, 2026-12-27). Maier and colleagues used the corrected dataset. Their unadjusted 0.43 equals the corrected average, and the 0.08 they cite from Mertens and colleagues for severe bias is the corrected value too (0.03 before). The letter applies robust Bayesian meta-analysis, which averages over selection models and regression-based bias corrections, and reports Bayes factors for the absence of an effect. The record was opened at Crossref. The full open-access text was read at Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9351501/fullTextXML).

## Key findings
Numbers are from the letter's text and Table 1.
- Unadjusted pooled effect in the reanalysis: d = 0.43. Bias-adjusted: d = 0.04, with an interval from 0.00 to 0.14.
- For the overall effect the evidence is undecided, not proof of zero. Using only each study's most precise estimate gives d = 0.11 and weak evidence for an effect.
- Evidence against an average effect is clear for the information category. Its adjusted estimate is 0.00 (interval 0.00 to 0.00), with BF01 = 33.84, against 0.25 (0.19 to 0.30) before adjustment. With only the most precise estimate per study it is 0.00 (0.00 to 0.07), BF01 = 10.57. The evidence is moderate for the assistance category (BF01 = 9.05) and undecided for structure nudges such as defaults (BF01 = 1.12).
- Norm messages belong to the information category. Mertens and colleagues list the social reference point, telling people what is normal, among its three techniques (their Table 1; full text PMC8740589, read through NCBI efetch on 2026-12-27). It supplies 49 of the category's 130 effect sizes. Its average before any bias adjustment is d = 0.36 (0.27 to 0.46) in the corrected Table 2 (PMC9171817); the first version, still served as PMC8740589, has 0.40 (0.29 to 0.51). The letter gives no separate figure for it. The near-zero average is for the whole category, not for norm messages alone.
- Strong evidence of publication bias in nearly every subset; the food domain is the exception when only the most precise estimates are used.
- Heterogeneity is present almost everywhere.

## Replication and critique
No retraction is listed. Two other letters criticised the same meta-analysis in the same issue: one by Szaszi and colleagues ([[szaszi-2022-no-large-consistent-nudge-effects]]), and one by Bakdash and Marusich on left-truncated effects. The original authors replied to all three letters (Mertens, Herberz, Hahnel and Brosch 2022, PNAS 119(31), e2202928119, doi 10.1073/pnas.2202928119; full text opened at Europe PMC, PMC9351449, on 2026-12-26). They agree that publication bias in this literature is a problem. They point to their own sensitivity analyses, which put the average effect at d = 0.31 if publication bias is moderate and at d = 0.08 if it is severe, and to their statement that the true effect is likely smaller than their model's estimate. They also agree that the wide spread of effects needs explaining. The reply does not dispute the letter's reanalysis. The title overstates the result: the letter's own text reports undecided evidence overall and stresses heterogeneity. Bias-correction methods also rest on assumptions and can over-correct when studies differ widely. Independent evidence points the same way without relying on those corrections: [[dellavigna-2022-rcts-to-scale]] compared 126 trials run by two US nudge units with published academic trials. The average effect was 1.4 percentage points in the nudge units against 8.7 in the journals, and its authors attribute most of the gap to selective publication and low power. That supports a small, non-zero average effect.

## What it changes in the map
It cuts the expected size of a generic nudge from small-to-medium to near zero on average. The useful question becomes which nudge, where, for whom.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[cialdini-principles]]`, `[[descriptive-and-injunctive-norms]]`, `[[social-proof]]`; claims: `[[nudges-reliably-change-behaviour]]`, `[[social-proof-messaging-effects]]`; frontier: `[[frontier-pandemic-collective-behaviour]]`, `[[review]]`; methods: `[[evidence-literacy]]`; other notes: `[[barton-2022-scarcity-meta]]`, `[[bergquist-2019-social-norms-field-meta]]`, `[[dellavigna-2022-rcts-to-scale]]`, `[[jachimowicz-2019-default-effects-meta-analysis]]`, `[[mertens-2021-effectiveness-of-nudging]]`, `[[rhodes-2020-changing-norms]]`, `[[szaszi-2022-no-large-consistent-nudge-effects]]`.
