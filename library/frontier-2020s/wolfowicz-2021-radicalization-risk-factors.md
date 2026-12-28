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
last_checked: 2026-12-27
skeptic_twin_r3: {date: 2026-12-27, checked: "git diff 0345544 read against the full text (PMC10121227): fusion row of Table 6 (.52, .45 to .57, k 3, N 650, Q, I squared), obsessive passion, Table 12 (.48, k 2, N 416), Table 13, no fusion row in Table 7, the dual identity rows, and the Kunst 2018 samples in Table 3 (201, 215, 234), whose sums give 650 and 416. Kunst abstract opened on OpenAlex (10.1371/journal.pone.0190639): out-group fusion, as the note says. wording_check --notes: 0 prose hits.", verdict: pass}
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
librarian_fix_2:
  date: 2026-12-19
  agent: librarian
  reason: "Two map cards need factor-level values. Full text re-opened (Europe PMC fullTextXML, PMC10121227; three HTTP 503 answers, then 200 with 1.2 MB) and Tables 4, 5, 6, 7, 9, 10, 12 and 13 parsed row by row. Added to Key findings a table of deprivation, migration and belonging factors for attitudes (Table 5), intentions (Table 6) and behaviour (Table 7) with r, interval, k and N; the Table 4 definitions; the region and ideology splits (6.3.4, Tables 9 and 10); the bias and leave-one-out checks (6.3.5, 6.3.6, Tables 12 and 13); and the authors' reading (6.3.2, 7.1.1, 8.2.2). Added four table-versus-text flags. What it changes in the map now states the isolation and deprivation estimates."
  skeptic_values_checked:
    - "unemployment .19 for behaviour: confirmed (Table 7; k = 7, N = 54,620, CI .06 to .31)."
    - "unemployment .05 for attitudes: confirmed (Table 5; k = 13, N = 52,596). For intentions it is .06 and not significant (Table 6; k = 2)."
    - "SES -.04: confirmed for attitudes (Table 5; k = 27). For intentions it is -.03 and not significant (Table 6; k = 11). Table 7 has no SES row."
    - "immigrant status not significant: confirmed for attitudes (.01, Table 5) and behaviour (.05, Table 7). Not true for intentions: Table 6 lists it as a protective factor, r = -.22, starred p < .001, and section 6.3.2 calls it the largest protective estimate."
    - "social support -.12: confirmed (Table 5; k = 7). Attitudes only; Tables 6 and 7 have no social support row."
    - "low integration .20 for attitudes and .11 for behaviour: both confirmed (Table 5, k = 21; Table 7, k = 2). Intentions: .18 (Table 6; k = 9)."
  status_change: "verified to draft, so that a skeptic re-checks the addition. No bibliographic field changed."
review_librarian_fix_2:
  verdict: minor
  date: 2026-12-19
  reviewer: skeptic
  scope: "Skeptic check of everything librarian_fix_2 added: the factor table, the Table 4 definitions, the region and ideology splits, the bias and leave-one-out lines, the six flags and both map paragraphs. Older text was covered by review_gate5_recheck on the same day."
  checks:
    - "Opened 2026-12-19: full text at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10121227/fullTextXML (HTTP 200 on the first request, 1,224,397 bytes; Tables 4 to 13 and sections 6.3 to 8.2.2 parsed from the XML); Crossref https://api.crossref.org/works/10.1002/cl2.1174 (no update-to, updated-by or relation); OpenAlex W4205813396 (is_retracted false)."
    - "Factor table: all 32 filled cells checked against Tables 5, 6 and 7 for r, stars, interval, k and N. Unemployment, recent job loss, welfare, SES, individual and collective relative deprivation, immigrant status, second-generation immigrant, social support, low integration, disconnectedness, anomia, in-group connectedness, out-group friends, general trust, school bonding, marital status and relationship problems all match. All 22 cells marked no row were confirmed absent from that table."
    - "The six values listed under librarian_fix_2.skeptic_values_checked all hold."
    - "Table 4 definitions match (SES, immigrant status, integration, disconnectedness, social support, anomia), in the note's own words."
    - "Table 9: unemployment for behaviour .29 (EU, k = 2, CI .27 to .31), .06 ns (US, k = 2), .19 ns (other, k = 3), Q = 15.737, p printed .000; low integration for attitudes .16, .22, .42 (k = 16, 3, 2), Q = 13.206, p = .001; SES for attitudes -.05, -.13, +.14 (k = 23, 2, 2), Q = 26.403. Table 10: low integration .20, .20, .19. All match. Section 6.3.4 text gives k = 2 for other democracies, as flagged."
    - "Table 13: immigrant status for behaviour, 2 imputed, adjusted .12 starred p < .05, CI .02 to .21, Egger p = .081; low integration for attitudes, 7 imputed, .26, CI .17 to .35, Egger 3.31; unemployment for attitudes, 5 imputed, .04, Egger p = .028; immigrant status for intentions, 1 imputed, -.23, Egger p = .037; social support, none imputed, Egger p = .098. All match."
    - "Table 12: social support -.13 (k = 6), disconnectedness .14 (k = 6), unemployment for attitudes .05 (k = 12), SES for intentions -.01, anomia for intentions .20. All match. Table 6 note b (-.04 without the two imputed zeros) matches."
    - "Authors' reading: almost four times (7.1.1); unemployment, gender and deviant peers larger for behaviour (7.1.1); immigrant status the largest protective estimate for intentions (6.3.2); integration at the middle of the attitudes ranking and relevant but not the most important (8.2.2). All match."
    - "Flags judged. Past military service and anger: real (kept from the earlier review). Out-group friendship for intentions: real; no star, text calls it non-significant, printed interval -.15 to -.05 excludes zero. Table 7 tier labels: real in the XML as served; 7 risk rows from .01 to .08 labelled small, 10 rows from .11 to .28 labelled very small, protective block headed radical attitudes. Region k: real."
    - "Stars against intervals: the arithmetic is correct. All 178 rows of Tables 5 to 7 (100, 45 and 33) were run through a script that works the p-value back from the printed r and 95% interval (Fisher z, normal approximation, bounds widened for rounding). Only two rows carry stars stronger than the interval allows: immigrant status for intentions (implied p about .008 to .018) and unemployment for behaviour (implied p about .002 to .007). The flag is kept, labelled as the note's own reading."
    - "Critique search repeated: OpenAlex filter cites:W4205813396 returns 268 works; all 268 titles screened for comment, reply, correction, erratum, retraction, replication, reanalysis and critique; none found."
    - "Copying: script check for 7-word runs against the whole full-text XML; the only shared run is the article title in the frontmatter. One quoted word (putative)."
  fixes:
    - "Stars flag: the advice to treat both estimates as significant at the 5% level only was too low for unemployment, whose printed interval implies p below .01. Reworded with the implied p ranges, and the label now says the arithmetic is the note's (librarian, re-computed by the skeptic), not the paper's."
    - "Individual relative deprivation for intentions: the cell printed p < .10 as if Table 6 defined its dagger. It now shows the dagger, and the legend says where the paper defines it (notes to Tables 9 and 10)."
    - "Immigrant status bullet: 'No table shows it as a significant risk' was too wide, since Table 13 stars the trim-and-fill estimate (.12) at p < .05. Narrowed to the pooled estimates in Tables 5 to 7; star and Egger p added."
    - "What it changes in the map, first paragraph: 'sociodemographic markers carry the smallest estimates' lacked the abstract's hedge (with some exceptions, tend to) and hid that for behaviour male gender (.39) and recent job loss (.37, k = 2) rank above criminal history (.35). Reworded with the Table 7 order. The displaced line now names the trim-and-fill exception."
    - "What it changes in the map, second paragraph: the comparison set an attitudes estimate (.20) against behaviour estimates (.63, .35). Now compared within each outcome, with k and the interval."
    - "Region flag: added that the Table 9 k values sum to 7, the k in Table 7."
librarian_fix_3:
  date: 2026-12-19
  agent: librarian
  reason: "The Thesis still said that factors tied to ordinary crime carry the largest estimates, which the note's own Table 7 order does not support. Full text opened again at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10121227/fullTextXML (two HTTP 500 answers, then 200 with 1,224,397 bytes). Section 7.1.1 read in full; the top rows of Table 7 re-read."
  changes:
    - "Thesis: last sentence replaced with the Table 7 order for behaviour: prior incarceration .63 (k = 2), male gender .39, recent job loss .37 (k = 2), criminal history .35."
    - "Key findings: new bullet on how section 7.1.1 reads the behaviour results. It names male gender, unemployment and recent job loss as salient risk factors for behaviour. Its list of factors that are considerably larger for behaviour than for attitudes and intentions is unemployment, gender and deviant or radical peers; recent job loss is not on that list."
  status_note: "Status set to draft and reviewer cleared for a skeptic re-check of the two changes."
review_2026_12_19b:
  verdict: minor
  date: 2026-12-19
  reviewer: skeptic
  scope: "The two changes of librarian_fix_3: the last sentences of the Thesis and the Key findings bullet on section 7.1.1. Older text was covered by review_gate5_recheck and review_librarian_fix_2 on the same day and was re-read only for agreement with the changes."
  checks:
    - "Sources opened 2026-12-19: full text at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10121227/fullTextXML (two HTTP 503 answers, then 200 with 1,224,397 bytes); OpenAlex W4205813396 (verified_via; volume 17, issue 3, e1174, is_retracted false); Crossref for 10.1002/cl2.1174 (four authors, no update-to or relation)."
    - "Table 7 read row by row (33 rows). Sorted by r, the top of the risk side is prior incarcerations .63*** (k = 2, N = 7,110), gender .39** (k = 7), job loss .37*** (k = 2, N = 8,516), criminal history .35** (k = 4), current military .35 with no star (CI -.23 to .75), past military .33 with a dagger (CI -.01 to .60). So the four largest significant estimates are as the Thesis says, and two are crime-history factors."
    - "Section 7.1.1, paragraph on radical behaviours: seven factors are named as most strongly related, and they are the seven the note lists (two crime-history factors, peers, attitudes, the radical-media factor, self-control and thrill-seeking), followed by the remark on criminogenic factors. Confirmed."
    - "Section 7.1.1, next paragraph: gender (male), unemployment and recent job loss named as salient risk factors for behaviour; current and previous military experience large but not significant; unemployment almost four times the estimate for attitudes and intentions. Confirmed. Table 5 gives unemployment .05 and Table 6 gives .06, against .19 in Table 7."
    - "Section 7.1.1, paragraph on consistencies across outcomes: unemployment, gender and deviant or radical peers named as considerably larger for behaviour than for the two cognitive outcomes. Recent job loss is not in that list. Tables 5 and 6 were searched for job loss and have no such row. Confirmed."
    - "Agreement inside the note: the Thesis, the factor table, the bullet on unemployment and What it changes in the map now give the same order and the same two lists."
    - "Copying: script check for 7-word runs against the full-text XML; the only shared run is the article title in the frontmatter. One quoted word (putative)."
  fixes:
    - "7.1.1 bullet: one of the seven factors, radical media with active engagement, has no row of that name in Table 7. The table has online contact with extremists (.31); Table 4 defines radical media as passive exposure, and it is pooled for attitudes only (.26, Table 5). Stated in the bullet."
    - "7.1.1 bullet: added the authors' own remark that recent job loss and unemployment can bring a loss of significance (citing Jasko and colleagues 2016). A card that depends on this note calls that reading its own, so the note should record that the review makes it too."
    - "What it changes in the map: 'the largest estimates' now reads 'the largest significant estimates', to match the Thesis; current military service (.35) is as large as criminal history and is not significant."
librarian_fix_4:
  date: 2026-12-19
  agent: librarian
  reason: "The review pools Significance quest by name, and the note did not record it, so the significance-quest card had to use a stand-in. Full text opened again. Europe PMC fullTextXML answered HTTP 200 but cut the file off at 307,364 bytes, so the article was read from NCBI: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10121227&retmode=xml (HTTP 200, 1,215,979 bytes). Tables 4 to 13 parsed row by row; sections 2.2.5, 6.3.1, 6.3.2, 6.3.5 and the Figure 9 passage of 7.1.1 read."
  changes:
    - "Key findings: new block on significance quest. Definition (section 2.2.5, Table 4); pooled estimates for attitudes (Table 5) and intentions (Table 6); no row for behaviour (Table 7); trim-and-fill (Table 13); leave-one-out (Table 12); region, ideology and meta-regression rows (Tables 9, 10, 8); the relative deprivation estimates already in the note set beside it; the authors' discussion near Figure 9 (7.1.1)."
    - "Small mismatches: one flag added, on the leave-one-out row for significance quest and intentions."
    - "What it changes in the map: one paragraph for a card on significance quest. Cards that depend on it: the card added."
  brief_versus_source:
    - "All reported values confirmed as printed: .14 (.08 to .21, k = 10, N = 2,165) for attitudes; .11 (.06 to .17, k = 4, N = 1,603) for intentions; no Table 7 row; trim-and-fill .09 for attitudes and .12 for intentions."
    - "The brief gave .34 as the relative deprivation figure to set beside them. Neither the note nor the review has a relative deprivation estimate of .34. The largest is collective relative deprivation for intentions, .36 (Table 6), which the note already held. The comparison uses .36."
  status_note: "Status set to draft and reviewer cleared for a skeptic re-check of this block."
review_2026_12_19c:
  verdict: pass
  date: '2026-12-19'
  reviewer: skeptic
  scope: 'Every statement added by librarian_fix_4: the significance quest block in Key findings, the new mismatch flag, the map paragraph and the card link. Older text was covered by earlier reviews and was re-read only for agreement.'
  opened:
  - Full text of PMC10121227 at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10121227&retmode=xml (HTTP 200, 1,215,979 bytes; DOI and PMID 37133261 match). All 13 tables parsed row by row; sections 2.2.5, 6.3.1, 6.3.2, 6.3.5 and 7.1.1 read.
  - OpenAlex W4205813396 (is_retracted false) and Crossref for the DOI (no update-to, no relation).
  checks:
  - 'Table 4 definition and the section 2.2.5 sub-section (integration, exclusion, discrimination and humiliation at person or group level, Jasko 2016, status): match, in the note''s own words.'
  - 'Table 5: .14, three stars, .08 to .21, Q 19.60 one star, I-squared 54.08, N 2,165, k 10, small tier, risk block. Table 6: .11, three stars, .06 to .17, Q 3.70 no star, I-squared 19.00, N 1,603, k 4, small tier. Both tiers also in the texts of 6.3.1 and 6.3.2.'
  - 'Table 7: 33 factor rows (7 protective, 26 risk); none for significance quest.'
  - 'Relative deprivation rows: individual .11 (k 15, N 62,987) and collective .16 (k 19, N 34,041) in Table 5; individual .14 with a dagger (-.00 to .28, k 4, N 1,558) and collective .36 (.26 to .44, k 17, N 3,641, moderate tier) in Table 6. The ratio of about three is correct arithmetic and is labelled as the librarian''s.'
  - 'Table 13: attitudes block, 4 imputed, .09 two stars, .02 to .16, Egger 2.54 (.107); intentions block, 1 imputed, .12 three stars, .07 to .17, Egger -0.964 (.332).'
  - 'Table 12: attitudes .17, .12 to .22, I-squared 5.82, N 1,630, k 8; intentions .12 two stars, .04 to .21, I-squared 30.37, N 827, k 3.'
  - 'Table 9 (EU .10, US .17, other .18; Q 1.649, p .438), Table 10 (.13, .18, .14; Q .676, p .713) and Table 8 (age p .932, share of men p .215, both k 10, no year row): match. The factor appears only in the attitudes blocks of all three.'
  - 'Section 7.1.1, attitudes sub-section, around Figure 9: the machismo argument, the mediating-role sentence with Kruglanski 2014 and 2015, and the excluded studies (Sri Lanka; willingness to self-sacrifice) match. The word mediate occurs nowhere in the methods or results, so the statement that the review runs no mediation test holds (searched: full article text outside the reference lists).'
  - 'Flag on 6.3.5 against Table 12: the text lists the factor among those reduced to a low level for intentions, while the table prints 19.00 before and 30.37 after; k 8 after removal against 10 before for attitudes. Both as printed.'
  - 'Copying: no 7-word run shared with the article text or tables.'
  fixes:
  - The header of the new block now says it was read in the NCBI copy of the PMC record.
  not_opened: Europe PMC copy (the librarian reports it was cut short today; other Europe PMC requests answered HTTP 503 for the skeptic on 2026-12-19). The NCBI copy is the same PMC record.
librarian_twin_r2: {date: 2026-12-27, changed: "identity fusion block added from Tables 3 to 13 of the full text (NCBI copy, PMC10121227): the intentions row, no behaviour row, the shifting label for attitudes and the likely single source of the three samples; map paragraph and deps line follow"}
---
## Thesis
No single trait marks the person who radicalizes. Many risk and protective factors each add a little, and the factors most often studied are among the weakest. For behaviour, the four largest significant estimates in Table 7 are prior incarceration (.63, k = 2), male gender (.39), recent job loss (.37, k = 2) and criminal history (.35). Two of the four are crime-history factors and two are background factors, so crime-linked factors do not hold the top of the ranking alone.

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
- How the authors read these results (section 7.1.1, paragraph on radical behaviours and the paragraph on consistencies across outcomes; read 2026-12-19):
  - As the factors most strongly tied to behaviour they list seven: criminal history, prior incarcerations, deviant or radical peers, radical attitudes, active engagement with radical media, low self-control and thrill-seeking or risk-taking. They say this echoes the attitudes results, where criminogenic factors rank among the leading risks. Two of the seven, thrill-seeking (.19) and low self-control (.28), are in the small tier of Table 7. One of the seven has no row of that name in Table 7: the table carries online contact with extremists (.31), and Table 4 defines radical media as passive exposure, a factor pooled for attitudes only (.26, Table 5).
  - As the point where behaviour departs from attitudes and intentions they name three background and experiential factors and call them salient risk factors for behaviour: male gender, unemployment and recent job loss. So recent job loss is among the factors section 7.1.1 calls salient. The same paragraph says that recent job loss, and unemployment more broadly, can act through other factors, and gives a loss of significance as its example, citing Jasko and colleagues (2016). That link is the authors' own remark, not a pooled estimate.
  - They add that current and previous military experience had large estimates without reaching significance.
  - Separately, they pick out three factors as considerably larger for behaviour than for both cognitive outcomes, and as candidates for explaining the step from radical views to radical acts: unemployment, gender and deviant or radical peers. Recent job loss is not on this second list. It could not be: Tables 5 and 6 have no row for it, so there is nothing to compare it with.
  - They put the unemployment estimate for behaviour at almost four times the estimate for attitudes and intentions.

Radical attitudes (section 6.3.1, Table 5): 838 effect sizes across 100 factors; risk factors ran from r = .00 to .43. The 11 moderate factors were dehumanization, machismo, low life attachment, political extremism, police contact, thrill-seeking, similar peers, moral neutralizations, symbolic and realistic threat, and in-group superiority. Sociodemographic factors filled most of the very small tier.

Radical intentions (section 6.3.2, Table 6): 338 effect sizes across 45 factors; risk factors ran from r = .05 to .52. Its moderate tier lists ten entries, among them radical attitudes, moral neutralizations, anger, negative affect, past activism, activist intentions, in-group superiority, collective relative deprivation and commitment to a cause (perceived discrimination is also listed there, though the text calls it non-significant). Obsessive passion and identity fusion were large. The fusion row rests on three samples; see the identity fusion block below before citing it.

Deprivation, migration and belonging factors, by outcome. Read on 2026-12-19 in Table 5 (attitudes, section 6.3.1), Table 6 (intentions, 6.3.2) and Table 7 (behaviour, 6.3.3). Each cell gives the pooled r, the 95% interval, k (number of effect sizes) and the combined N. Stars are the paper's own: *** for p < .001, ** for p < .01, * for p < .05. A dagger (†) is also the paper's mark; the notes to Tables 5 to 7 do not define it, and the notes to Tables 9 and 10 give it as p < .10. The label ns means not significant. The label no row means the table carries no pooled estimate for that factor and outcome.

| Factor | Attitudes (Table 5) | Intentions (Table 6) | Behaviour (Table 7) |
|---|---|---|---|
| Unemployed | .05***, .03 to .07, k = 13, N = 52,596 | .06 ns, -.02 to .14, k = 2, N = 647 | .19***, .06 to .31, k = 7, N = 54,620 |
| Recent job loss | no row | no row | .37***, .29 to .45, k = 2, N = 8,516 |
| Welfare recipient | .05***, .03 to .07, k = 9, N = 26,304 | no row | .06*, .01 to .10, k = 6, N = 15,082 |
| Socioeconomic status (SES) | -.04**, -.06 to -.01, k = 27, N = 110,617 | -.03 ns, -.09 to .02, k = 11, N = 3,147 | no row |
| Individual relative deprivation | .11***, .06 to .16, k = 15, N = 62,987 | .14†, -.00 to .28, k = 4, N = 1,558 | no row |
| Collective relative deprivation | .16***, .12 to .19, k = 19, N = 34,041 | .36***, .26 to .44, k = 17, N = 3,641 | no row |
| Immigrant status | .01 ns, -.02 to .04, k = 23, N = 63,157 | -.22***, -.38 to -.05, k = 8, N = 3,360 (protective) | .05 ns, -.07 to .17, k = 5, N = 13,290 |
| Second-generation immigrant | .01 ns, -.02 to .04, k = 11, N = 85,719 | no row | no row |
| Social support | -.12***, -.15 to -.08, k = 7, N = 12,223 | no row | no row |
| Low integration | .20***, .15 to .25, k = 21, N = 42,783 | .18***, .11 to .26, k = 9, N = 2,318 | .11***, .08 to .13, k = 2, N = 7,293 |
| Disconnectedness | .16***, .08 to .23, k = 7, N = 2,168 | no row | no row |
| Anomia | .19***, .14 to .24, k = 12, N = 19,938 | .25***, .13 to .37, k = 6, N = 2,425 | no row |
| In-group connectedness | no row | .23***, .14 to .32, k = 6, N = 1,118 | no row |
| Out-group friends | -.09**, -.14 to -.04, k = 3, N = 1,398 | -.10, no star, -.15 to -.05, k = 3, N = 1,398 | no row |
| General trust | -.06**, -.11 to -.02, k = 4, N = 32,546 | no row | no row |
| School bonding | -.13***, -.16 to -.10, k = 7, N = 22,174 | no row | -.11***, -.12 to -.09, k = 4, N = 13,069 |
| Marital status | -.04***, -.06 to -.02, k = 11, N = 37,105 | no row | -.03 ns, -.07 to .01, k = 6, N = 48,138 |
| Relationship problems | no row | no row | .08 ns, -.07 to .23, k = 2, N = 3,706 |

How the paper defines these factors (Table 4, paraphrased): SES is the income level of the person or household. Immigrant status covers the first and the second generation. Integration is how attached a person is to the society they live in; the tables score its lack as a risk. Disconnectedness is having few social contacts or little social activity. Social support is the feeling that other people give enough help. Anomia is glossed as social alienation.

What the tables say about these factors:
- Poverty markers are near zero for attitudes: SES -.04, unemployment .05, welfare receipt .05. All three are statistically significant, on pooled samples of about 26,000 to 111,000 people.
- Unemployment is the exception for behaviour: .19, with a wide interval (.06 to .31) and I-squared of 99.07%. The authors say this estimate is close to four times the one for attitudes and intentions, and they name unemployment, male gender and deviant peers as the factors that are larger for behaviour than for the two cognitive outcomes (section 7.1.1).
- The unemployment estimate for behaviour differs by region (section 6.3.4, Table 9): .29 in EU samples (k = 2, CI .27 to .31), .06 in US samples (k = 2, ns) and .19 in other democracies (ns; k = 3 in Table 9, 2 in the text). The between-group test is Q = 15.737, with p printed as .000. Only the EU sub-estimate is significant on its own.
- Immigrant status is null for attitudes and behaviour and is a protective factor for intentions (-.22; section 6.3.2 calls it the largest protective estimate for that outcome). No pooled estimate in Tables 5 to 7 shows it as a significant risk. One caveat: with two trim-and-fill effect sizes imputed, the behaviour estimate rises from .05 to .12, which Table 13 stars at p < .05 (CI .02 to .21; Egger p = .081).
- Isolation and belonging factors sit in the small tier for every outcome that has a row: low integration .20, .18 and .11; disconnectedness .16; anomia .19 and .25; social support -.12. The authors place low integration and disconnectedness at the midpoint of the attitudes ranking, note that the behaviour estimate for low integration concerns self-reported radical violence, and conclude that integration matters but is not among the strongest factors (section 8.2.2).
- Low integration for attitudes varies by region (Table 9): .16 in EU samples (k = 16), .22 in US samples (k = 3), .42 elsewhere (k = 2); Q = 13.206, p = .001. It does not vary by ideology (Table 10: .20 nonspecific, .20 Islamist, .19 right-wing). SES for attitudes flips sign outside the EU and US: -.05 (EU, k = 23), -.13 (US, k = 2), +.14 (other, k = 2); Q = 26.403.
- Bias checks (section 6.3.6, Table 13). Low integration for attitudes shows funnel asymmetry (Egger 3.31, p printed as .000); trim-and-fill imputes 7 effect sizes and moves the estimate up, to .26 (CI .17 to .35). Unemployment for attitudes: 5 imputed, adjusted .04, Egger p = .028. Immigrant status for intentions: 1 imputed, adjusted -.23, Egger p = .037. Social support: none imputed, Egger p = .098.
- Leave-one-out (section 6.3.5, Table 12): taking out the one study that added most heterogeneity leaves social support at -.13 (k = 6), disconnectedness at .14 (k = 6) and unemployment for attitudes at .05 (k = 12); SES for intentions moves to -.01 and anomia for intentions to .20.
- Imputed zeros. Two of the 11 SES effect sizes for intentions were entered as zero; without them the estimate is -.04 and still not significant (Table 6, note b).

Significance quest, as this review pools it (read 2026-12-19 in the NCBI copy of the same PMC record, since Europe PMC cut the file short that day; locations given line by line):
- Definition. Section 2.2.5 files the factor under psychological and personality traits, with its own sub-heading. In the authors' account, a search for identity or significance is widely seen as a risk for religious and non-religious radicalization alike. A person can lose significance through poor integration or felt exclusion, and through discrimination or humiliation aimed at the person or at the group. People trying to win it back can be pulled toward radical groups, identities and ideas. The section adds that such loss is reported as common among radical offenders (citing Jasko and colleagues 2016), and it treats a search for status as a related need. Table 4 gives a one-line version: trying to gain, or regain, personal significance that is missing or was lost.
- Pooled estimates. Cells give r, the 95% interval, k and combined N, with the paper's stars, as in the table above. Relative deprivation is repeated here from that table so the three can be read together.

| Factor | Attitudes (Table 5) | Intentions (Table 6) | Behaviour (Table 7) |
|---|---|---|---|
| Significance quest | .14***, .08 to .21, k = 10, N = 2,165 | .11***, .06 to .17, k = 4, N = 1,603 | no row |
| Individual relative deprivation | .11***, .06 to .16, k = 15, N = 62,987 | .14†, -.00 to .28, k = 4, N = 1,558 | no row |
| Collective relative deprivation | .16***, .12 to .19, k = 19, N = 34,041 | .36***, .26 to .44, k = 17, N = 3,641 | no row |

- Where the rows sit. Both significance quest rows are in the risk-factor block and the small tier (.10 to .30); the texts of 6.3.1 and 6.3.2 list the factor in that tier too. Heterogeneity: Q = 19.60 (starred p < .05) and I-squared 54.08 for attitudes; Q = 3.70 (no star) and I-squared 19.00 for intentions.
- Behaviour. Table 7 has 33 rows and none is for significance quest. The review has no pooled estimate linking this factor to radical behaviour.
- Read side by side. For attitudes the three estimates are close: .14 for significance quest against .11 and .16 for individual and collective relative deprivation. For intentions they part: significance quest is .11, individual relative deprivation .14 (not significant at 5%), and collective relative deprivation .36, in the moderate tier. The intervals for .36 and .11 do not overlap (.26 to .44 against .06 to .17). So on intentions, collective relative deprivation is about three times the significance quest estimate (librarian's arithmetic on the printed values). The significance quest pools are small: 10 effect sizes and 2,165 people, then 4 effect sizes and 1,603 people.
- Trim and fill (section 6.3.6, Table 13). Attitudes block: 4 effect sizes imputed, adjusted r = .09 (two stars, interval .02 to .16), Egger 2.54 (p = .107). Intentions block: 1 imputed, adjusted r = .12 (three stars, interval .07 to .17), Egger -0.964 (p = .332). So .09 belongs to attitudes and .12 to intentions. The adjustment lowers the attitudes estimate and leaves the intentions estimate about where it was.
- Leave-one-out (section 6.3.5, Table 12). Attitudes: .17 (three stars, .12 to .22), I-squared 5.82, printed with k = 8 and N = 1,630. Intentions: .12 (two stars, .04 to .21), k = 3, N = 827, I-squared 30.37.
- Moderators, attitudes only. Region (Table 9): .10 in EU samples (k = 4, .01 to .19), .17 in US samples (k = 2, .03 to .30), .18 in other or mixed samples (k = 4, .09 to .27); between-group Q = 1.649, p = .438. Ideology (Table 10): .13 nonspecific (k = 5, .01 to .25), .18 Islamist (k = 3, .10 to .26), .14 left-wing (k = 2, .04 to .23); Q = .676, p = .713. Neither split is significant. Table 8 gives meta-regressions on mean sample age (p = .932) and share of men (p = .215), both k = 10 and both null; it has no year-of-data row for this factor.
- How the authors discuss it (section 7.1.1, under the sub-heading for radical attitudes, the passage around Figure 9, which is a concept diagram of masculinity-related factors). Their argument runs through machismo. When a man feels his masculinity is under threat, above all in situations that cost him significance, he may try to reassert it; the examples they give of such situations are discrimination, job loss and other life events. They say this could feed authoritarian and fundamentalist views, radical attitudes and radical behaviour. Straight after the figure they draw the conclusion for this factor: the loss of significance, or the search that follows it, may not show the largest relationship with radicalization by itself, but it acts as a mediator for other key factors (citing Kruglanski and colleagues 2014 and 2015). They add that its role has been shown at length in studies this review left out, either for their setting (Sri Lanka is the example) or for their outcome (willingness to self-sacrifice is the example).
- What that passage is and is not. It is the authors' interpretation, backed by citations. The review runs no mediation test, and Figure 9 is a diagram, not an estimate. The same idea returns in the behaviour paragraph of 7.1.1 (recent job loss and unemployment can bring a loss of significance), recorded above.

Identity fusion, as this review pools it (read on 2026-12-27 in the NCBI copy of the same PMC record; Tables 3 to 13 parsed row by row):
- Intentions (Table 6, large tier): r = .52***, .45 to .57, k = 3, N = 650; Q = 2.254, I-squared 11.27. It is the largest estimate in the table, next to obsessive passion (.50***, .33 to .64, k = 5, N = 922). Trim-and-fill adds nothing (Table 13). With one sample left out, r = .48 (.41 to .56, k = 2, N = 416; Table 12).
- Behaviour: none of the 33 rows of Table 7 is for identity fusion. The review has no estimate that links it to radical acts.
- Attitudes: the label shifts. The text of 6.3.1 puts identity fusion in the small tier, and Tables 8 and 10 have attitude rows of that name. Tables 5, 12 and 13 have no such row for attitudes. They have dual identity instead (.15***, .09 to .21, k = 7, N = 10,140), and the Table 8 row also has k = 7. Table 4 defines dual identity as being pulled between group identities that all matter to the person. It has no entry for identity fusion. So the attitudes figure is probably about dual identity. Do not cite it as fusion.
- Whose samples. The review does not say which samples feed the .52. By this note's arithmetic they are most likely the three samples of one paper: Kunst and colleagues 2018 (PLoS ONE 13(1), e0190639, doi 10.1371/journal.pone.0190639; no note in the library; abstract at OpenAlex and methods in the open text read on 2026-12-27). Table 3 lists that paper with samples of 201, 215 and 234, all measured on intentions. They sum to 650. The first two sum to 416, the figure left in Table 12. No other intentions sample in Table 3 has 234 people. The paper is also the only item in the reference list with fusion in its title.
- What those samples measured: fusion with an out-group, not with one's own group. The samples were American and Norwegian, the out-groups were Palestinians and Kurds, and the outcome was stated readiness for extreme protest on their behalf.
- So the .52 is, on this reading, one team's result and not a check by the wider field. Kunst is also an author of [[varmann-2023-fusion-meta]]. The two should not be counted as independent support for identity fusion.

Small mismatches between the text and the tables, noted so readers do not over-read single values:
- Past military service is listed in the moderate tier, but Table 7 marks it only with a dagger (CI -.01 to .60). The Table 7 note does not define the dagger; the text of 6.3.1 and the moderator tables use it for p < .10. Current military service (.35) sits in the moderate band of the table but is non-significant, so the text leaves it out.
- Anger (.20, CI -.06 to .43) is named in the text both as non-significant and in the small tier. Summing k in Table 7 gives 40 protective effect sizes, not the 39 stated in the text.
- Stars against intervals. This flag is this note's own arithmetic on the printed values (librarian, re-computed by the skeptic on 2026-12-19); the paper says nothing about it. Immigrant status for intentions (-.22, CI -.38 to -.05) and unemployment for behaviour (.19, CI .06 to .31) both carry three stars. A 95% interval that comes within .05 or .06 of zero does not fit p < .001. Worked back from the printed interval with a normal approximation on Fisher's z, and allowing for rounding, the two-sided p is about .01 to .02 for immigrant status and about .002 to .007 for unemployment. These are the only two rows in Tables 5 to 7 where the stars claim more than the interval allows. Cite the interval. Do not cite either estimate as p < .001: on its interval, immigrant status for intentions clears the 5% level and unemployment for behaviour clears the 1% level.
- Out-group friendship for intentions (-.10, CI -.15 to -.05) has no star in Table 6, and the text of 6.3.2 calls it non-significant, although the printed interval excludes zero.
- Tier labels in Table 7, as served in the Europe PMC XML: on the risk side the first seven rows (r = .01 to .08) are labelled small and the next ten (r = .11 to .28) very small, the reverse of the tiers in the text; the protective block carries a heading that names radical attitudes where the other tables name protective factors. The text of 6.3.3 is the guide: low integration and unemployment are in the small tier.
- For unemployment and behaviour in the region split, Table 9 gives k = 3 for other democracies and the text of 6.3.4 gives k = 2. The three Table 9 values (2, 2 and 3) sum to 7, the k that Table 7 gives for this factor.
- Significance quest for intentions in the leave-one-out table. The text of 6.3.5 lists the factor among those whose heterogeneity fell to a low level once one study was removed. Table 12 prints I-squared of 19.00 before and 30.37 after, a rise. For attitudes, Table 12 prints k = 8 after removal, against k = 10 before. Both are this note's reading of the printed values; the paper does not comment on them.

## Replication and critique
- No retraction; OpenAlex marks the record as not retracted.
- An earlier journal version by the same team appeared in the Journal of Quantitative Criminology (DOI 10.1007/s10940-019-09439-4). Section 7.5.1 compares the two; this note rests on the Campbell version.
- Design limit, stated by the authors (sections 6.2.7, 7.3.1, 7.4.1, 8.2.3). These are correlations, mostly cross-sectional. The authors say the data do not support causal inference and do not show that changing a factor would change the outcome (6.2.7, 7.4.1). The behaviour evidence mixes two designs: case comparisons that set known terrorists against the general population or against non-violent radicals, and survey samples in which people report their own radical violence (6.1.2, Table 3). Neither follows people forward, so the figures show how groups differ, not prospective prediction. In fairness to the authors: they note that in the case-control studies many factors were recorded as present before the offence (6.2.7), and that time order can be assumed for some factors, such as abuse in childhood (7.3.1). They still call the factors "putative", because with few exceptions time order is not established (7.3.1, 8.2.3).
- The behaviour pool is thin. Table 3 lists 12 behaviour-only studies and 9 survey samples with self-reported violence, several factors have only 2 effect sizes, and heterogeneity is high for many of them (for male gender, I-squared is about 99.7% and the CI runs from .10 to .61).
- No comment, correction or direct critique was found (searched: Crossref update fields for the DOI; titles of all 268 OpenAlex works citing W4205813396, 2026-12-19).

## What it changes in the map
It is the quantitative test of [[hoffer-1951-true-believer]]. Hoffer drew one portrait: the frustrated, poor or displaced misfit. The pooled data say that sociodemographic markers tend to carry the smallest estimates. The authors name exceptions for behaviour (section 7.1.1): in Table 7 the largest significant estimates are prior incarceration (.63, k = 2), male gender (.39), recent job loss (.37, k = 2) and criminal history (.35), with deviant peers at .30. So recent job loss ranks above criminal history, on 2 effect sizes. Unemployment is small for behaviour (.19) and very small for attitudes (.05). SES is -.04 for attitudes. Immigrant status is null for attitudes and behaviour and protective for intentions, so the displaced part of the portrait has no support in the main estimates; the one exception is the trim-and-fill figure for behaviour (.12, Table 13). A card on the true believer should be graded with this in view, and should treat the behaviour figures as group differences, not forecasts.

For a card on mass atomization, the review does report isolation and belonging estimates (Tables 5 to 7): low integration .20 for attitudes, .18 for intentions and .11 for behaviour; disconnectedness .16, anomia .19 and social support -.12 for attitudes. All are in the small tier and mid-ranked. Isolation is a real but modest correlate of radical attitudes. Compared within one outcome: for behaviour, low integration (.11) is well below criminal history (.35, CI .10 to .56) and prior incarceration (.63, k = 2); for attitudes, low integration (.20) is below criminal history (.29) and the moderate tier, which runs up to .43. That fits a many-small-causes account and does not fit isolation as the master cause. The behaviour estimate for low integration rests on 2 effect sizes of self-reported violence.

For a card on the significance quest, the review gives a direct pooled test, so no stand-in factor is needed. The estimates are small: .14 for radical attitudes (k = 10) and .11 for radical intentions (k = 4), with no estimate for behaviour (Tables 5 to 7). Trim-and-fill puts the attitudes figure at .09 (Table 13). On intentions the factor sits well below collective relative deprivation (.36). The authors' own reading is that the quest may matter as a link between other factors more than as a strong correlate by itself (7.1.1); the review does not test that. A card should cite the pooled values with their outcome, and should present mediation as a claim the review repeats, not one it shows.

For a card on identity fusion, the review gives one figure, .52 for intentions, from three samples that most likely come from a single paper on fusion with out-groups. It gives none for behaviour. A card may report the figure with those limits. It should not call it outside confirmation of the fusion meta-analysis.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[arendt-mass-atomization]]`, `[[hoffer-true-believer]]`, `[[identity-fusion]]`, `[[need-to-belong]]`, `[[significance-quest]]`; claims: `[[mass-formation-psychosis]]`; frontier: `[[frontier-movements-and-mobilization]]`, `[[review]]`; other notes: `[[da-silva-2023-significance-quest-meta]]`, `[[kruglanski-2014-significance-quest]]`, `[[kruglanski-2022-significance-quest-theory]]`.
