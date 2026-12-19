---
id: wolfowicz-2021-radicalization-risk-factors
type: source-note
title: "Cognitive and behavioral radicalization: A systematic review of the putative risk and protective factors"
authors: ["Wolfowicz, Michael", "Litmanovitz, Yael", "Weisburd, David", "Hasisi, Badi"]
year: 2021
venue: "Campbell Systematic Reviews, 17(3), e1174"
doi_or_url: 10.1002/cl2.1174
verified: true
verified_via: https://api.openalex.org/works/doi:10.1002/cl2.1174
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
  verdict: pass
  date: 2026-12-13
  checks:
    - "Re-fetched https://api.openalex.org/works/doi:10.1002/cl2.1174 on 2026-12-13: title, authors, year, venue, volume and pages match; not retracted. 127 studies, 206 samples, 1,302 effect sizes, more than 100 factors, over 20 databases and 20 OECD countries are in the abstract."
    - "Evidence type meta-analysis is honest. Cross-sectional limit stated."
  fixes:
    - "Removed \"such as age or income\": the abstract names no specific sociodemographic factors."
    - "\"Deprivation markers predict weakly\" went beyond the abstract; reworded to what it reports."
librarian_fix:
  date: 2026-12-14
  agent: librarian
  reason: "Full text read (Europe PMC fullTextXML, PMC10121227, CC BY). Replaced the abstract-only statement. Added the outcome counts (section 6.1.2), the behaviour meta-analysis (section 6.3.3, Table 7) with its tiers, the moderate tiers for attitudes and intentions (6.3.1, 6.3.2), and the design limit (6.2.7, 7.4.1, 8.2.3). Flagged small text-table mismatches in Table 7. Status set to draft for skeptic re-check."
review_gate5_recheck:
  verdict: minor
  date: 2026-12-19
  reviewer: skeptic
  scope: "Full skeptic check from scratch on the full-text version of this note. The 2026-12-13 review block above covers the abstract-only version and does not count for this text."
  checks:
    - "Sources opened 2026-12-19: Crossref https://api.crossref.org/works/10.1002/cl2.1174 (4 authors, vol. 17 issue 3, 20 July 2021, CC BY 4.0, no update-to, updated-by or relation); OpenAlex (verified_via; W4205813396, is_retracted false, PMC10121227); full text at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10121227/fullTextXML (1.2 MB, read as text)."
    - "Section 6.1.2 confirmed: 127 studies, 2003 to 2020, 206 samples; attitudes N = 108 (one clinician-rated), intentions N = 61, behaviours N = 12 (5 against the general population, 7 against non-violent radicals); designs 186, 9 and 10."
    - "Section 6.3 tiers confirmed (.00-.10, .10-.30, .30-.50, .50-.70) with the authors' caution on small effects."
    - "Section 6.3.3 and Table 7 confirmed row by row: 33 factors, 137 effect sizes (26 risk, k = 98; 7 protective, k = 39 in the text); risk r = .01 to .63; protective r = -.03 to -.22; every value the note prints (.30, .30, .31, .33, .35, .37, .39, .63 with N = 7,110 and k = 2, .19, .19, .28, .16, -.22, -.17) matches. The three mismatches the librarian flagged are real: past military service r = .33 with a dagger and CI -0.01 to 0.60 yet listed as moderate; anger r = .20, CI -0.06 to 0.43, named both as non-significant and in the small tier; protective k sums to 40 in the table (6+13+4+8+4+2+3) against 39 in the text. Risk k sums to 98. Male gender I-squared 99.68, CI 0.10 to 0.61."
    - "Sections 6.3.1 and 6.3.2 confirmed: 838 effect sizes over 100 factors, risk r = .00 to .43, 11 moderate factors as listed; 338 effect sizes over 45 factors, risk r = .05 to .52, ten moderate entries with perceived discrimination also called non-significant, obsessive passion and identity fusion large."
    - "Design-limit statements checked at 6.2.7, 7.3.1, 7.4.1 and 8.2.3. The note's version was narrower than the text on two points; see fixes."
    - "Earlier version confirmed at Crossref: Journal of Quantitative Criminology 36(3), 407-447, doi 10.1007/s10940-019-09439-4, same four authors; section 7.5.1 compares the two (57 studies then; 13 behaviour risk factors then, 26 now)."
    - "Critique search: all 268 OpenAlex works citing W4205813396 fetched and titles screened for comment, reply, correction, erratum, retraction, replication, reanalysis and critique; no comment on or correction of this review. Crossref shows no update."
    - "Copying: no 7-word run shared with the full text or the abstract (script check). One quoted word (putative), from the title."
    - "evidence_type meta-analysis is right. independence_group left empty: no other library note is by these authors or reuses this dataset (library grep for the four surnames; the Kruglanski notes only cite it)."
  fixes:
    - "Design limit rewritten. The note said the behaviour evidence comes from case comparisons only. Table 3 marks 12 behaviour-only samples (the case comparisons) and 9 survey samples that also carry self-reported radical violence (7 A/B, 2 I/B), and section 6.1.2 lists them; the behaviour pool therefore mixes both. The note also left out that the authors say many factors in the case-control studies were recorded as present before the offence (6.2.7) and that time order can be assumed for some factors (7.3.1). Both added; 7.3.1 added to the locator."
    - "The thin-pool bullet no longer says the behaviour pool rests on 12 studies alone."
    - "Method now records the abstract's 1,302 effect sizes and that the three outcome sections sum to 1,313 (838 + 338 + 137); files that cite 1,302 can trace it to the note again."
    - "The past-military-service flag now says where the dagger is defined (p < .10 in the 6.3.1 text and the moderator tables; the Table 7 note does not define it)."
---
## Thesis
No single trait marks the person who radicalizes. Many risk and protective factors each add a little, and the factors most often studied are among the weakest. Factors tied to ordinary crime carry the largest estimates.

## Method
A systematic review with random-effects meta-analyses, one per factor and outcome. The authors searched more than 20 databases, plus German and Dutch sources and grey literature. They included observational studies from OECD countries that measured radical attitudes, intentions or behaviours.

Records opened on 2026-12-14: OpenAlex (verified_via; W4205813396, volume 17, issue 3, e1174, is_retracted false) and the full text at Europe PMC, https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10121227/fullTextXML (licence CC BY). Everything below was read in that full text; locations are section and table numbers, since the article has no page numbers.

Sample (section 6.1.2):
- 127 included studies, published 2003 to 2020, giving 206 separate samples.
- Effect sizes: the abstract gives 1,302 over more than 100 factors. The three outcome sections give 838, 338 and 137 (6.3.1 to 6.3.3), which sum to 1,313; the paper does not explain the gap of 11.
- Outcomes: radical attitudes in 108 samples (all self-report except one clinician-rated study); radical intentions in 61 samples; radical behaviours in 12 studies: 5 set terrorists against the general population, and 7 set them against radicals who stayed non-violent. Some samples carried more than one outcome: 7 measured attitudes and self-reported radical violence, 2 measured intentions and self-reported radical violence, and 1 measured all three. Table 3 marks these survey samples A/B or I/B, so the behaviour outcome is not case comparisons alone.
- Designs: 186 samples cross-sectional, 9 longitudinal, 10 case-control.

Tiers (section 6.3): the authors sort pooled correlations into very small (r = .00 to .10), small (.10 to .30), moderate (.30 to .50) and large (.50 to .70), and warn that small effects can still matter in practice.

## Key findings
Radical behaviour (section 6.3.3, Table 7):
- 33 factors pooled from 137 effect sizes: 26 risk factors (k = 98) and 7 protective factors (k = 39).
- Risk factors ranged from r = .01 to .63. Protective factors ranged from r = -.03 to -.22; law abidance (-.22) and law legitimacy (-.17) were the largest.
- Moderate tier, as listed in the text: deviant or radical peers (.30), radical attitudes (.30), online contact with extremists (.31), past military service (.33), criminal history (.35), recent job loss (.37) and male gender (.39).
- Large tier: prior incarcerations, r = .63, from 2 effect sizes (combined N = 7,110).
- Not significant: current military service, anger, religious upbringing, religious conversion, immigrant status and relationship problems.
- Small tier includes unemployment (.19), thrill-seeking (.19), low self-control (.28) and mental health (.16).

Radical attitudes (section 6.3.1, Table 5): 838 effect sizes across 100 factors; risk factors ran from r = .00 to .43. The 11 moderate factors were dehumanization, machismo, low life attachment, political extremism, police contact, thrill-seeking, similar peers, moral neutralizations, symbolic and realistic threat, and in-group superiority. Sociodemographic factors filled most of the very small tier.

Radical intentions (section 6.3.2, Table 6): 338 effect sizes across 45 factors; risk factors ran from r = .05 to .52. Its moderate tier lists ten entries, among them radical attitudes, moral neutralizations, anger, negative affect, past activism, activist intentions, in-group superiority, collective relative deprivation and commitment to a cause (perceived discrimination is also listed there, though the text calls it non-significant). Obsessive passion and identity fusion were large.

Small mismatches between the text and Table 7, noted so readers do not over-read single values:
- Past military service is listed in the moderate tier, but Table 7 marks it only with a dagger (CI -.01 to .60). The Table 7 note does not define the dagger; the text of 6.3.1 and the moderator tables use it for p < .10. Current military service (.35) sits in the moderate band of the table but is non-significant, so the text leaves it out.
- Anger (.20, CI -.06 to .43) is named in the text both as non-significant and in the small tier. Summing k in Table 7 gives 40 protective effect sizes, not the 39 stated in the text.

## Replication and critique
- No retraction; OpenAlex marks the record as not retracted.
- An earlier journal version by the same team appeared in the Journal of Quantitative Criminology (DOI 10.1007/s10940-019-09439-4). Section 7.5.1 compares the two; this note rests on the Campbell version.
- Design limit, stated by the authors (sections 6.2.7, 7.3.1, 7.4.1, 8.2.3). These are correlations, mostly cross-sectional. The authors say the data do not support causal inference and do not show that changing a factor would change the outcome (6.2.7, 7.4.1). The behaviour evidence mixes two designs: case comparisons that set known terrorists against the general population or against non-violent radicals, and survey samples in which people report their own radical violence (6.1.2, Table 3). Neither follows people forward, so the figures show how groups differ, not prospective prediction. In fairness to the authors: they note that in the case-control studies many factors were recorded as present before the offence (6.2.7), and that time order can be assumed for some factors, such as abuse in childhood (7.3.1). They still call the factors "putative", because with few exceptions time order is not established (7.3.1, 8.2.3).
- The behaviour pool is thin. Table 3 lists 12 behaviour-only studies and 9 survey samples with self-reported violence, several factors have only 2 effect sizes, and heterogeneity is high for many of them (for male gender, I-squared is about 99.7% and the CI runs from .10 to .61).
- No comment, correction or direct critique was found (searched: Crossref update fields for the DOI; titles of all 268 OpenAlex works citing W4205813396, 2026-12-19).

## What it changes in the map
It is the quantitative test of [[hoffer-1951-true-believer]]. Hoffer drew one portrait: the frustrated, poor or displaced misfit. The pooled data say that sociodemographic markers carry the smallest estimates, while prior incarceration, criminal history, deviant peers and recent job loss stand out for violent behaviour. Unemployment is small for behaviour (.19) and very small for attitudes. A card on the true believer should be graded with this in view, and should treat the behaviour figures as group differences, not forecasts.

## Cards that depend on it
Hoffer true believer; Arendt mass atomization.
