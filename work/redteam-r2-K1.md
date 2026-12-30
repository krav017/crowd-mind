# Red-team round 2, part K1 (skeptic, 2026-12-28)

Counts: units 6, pass 4, minor 1, fail 1, fail rate 16.7% (1 of 6). Fails by class: W52 1 (firm). Not audited: none.

Every unit was re-audited from scratch. For each: all `supporting`, `opposing` and body-linked notes opened; abstracts or full texts re-fetched (Crossref, OpenAlex, PubMed, Europe PMC, publisher page); record update fields checked; `tools/carryback.py --unit <slug> --min-score 3` read; sibling card and claim read; absence lines tried by grep over `library/` and by OpenAlex search; `tools/wording_check.py --offline --cross --paths` on all six files (0 prose hits, 0 long quotes); `grade_history` compared with `ledger/changelog.md`.

| # | unit | verdict | class | finding |
|---|---|---|---|---|
| 1 | `ledger/claims/ai-dialogue-reduces-conspiracy-belief.md` | pass | | Every figure matches an opened page; contested is right (one lab for durability, no outside replication filed). |
| 2 | `ledger/claims/bystander-apathy.md` | minor | scope | "What would change the grade", Up: the narrow claim is scoped to "ambiguous, low-danger situations" but the second source named for it is the Copenhagen study of violent incidents. Grade and all facts hold. |
| 3 | `ledger/claims/collective-effervescence-bonds-ritual-crowds.md` | fail (firm) | W52 | Line 58 says "the expectancy critique is unanswered". A published reply to Atwood et al. exists (Tunçgenç et al. 2023, Open Mind 7:711-714, doi 10.1162/opmi_a_00103). |
| 4 | `ledger/claims/echo-chambers-enclose-most-users.md` | pass | | Every figure matches its note and the re-fetched abstracts; the Haroon 2023 and Horta Ribeiro 2020 notes are cited; contested is right. |
| 5 | `ledger/claims/fake-news-exposure-is-concentrated.md` | pass | | Every figure matches an opened abstract or full text; changelog row matches; absence lines hold. |
| 6 | `ledger/claims/identification-predicts-collective-action-participation.md` | pass | | Every figure matches an opened abstract or full text; solid meets the rule in independent units (SIMCA pair with two meta-analyses; German lab); changelog row matches. |

## Unit 2: `ledger/claims/bystander-apathy.md` — minor (scope)

Evidence. Claim line 42: "A narrow claim, that added strangers lower each person's chance of helping in ambiguous, low-danger situations, would meet the rule for solid with the meta-analysis and the independent field study." The independent field study is `liebst-2019-cctv-bystander`. Its note (Method) and its OpenAlex abstract (doi 10.1002/ab.21853; abstract re-read at https://api.openalex.org/works/doi:10.1002/ab.21853) say 764 bystanders in 81 violent incidents in Copenhagen. Violent incidents are neither ambiguous nor low-danger, and the study counts bystanders present, not strangers only. The claim's own "Why this grade" describes the study correctly ("the same individual-level effect in real violence"). So the named second source does not test the scope the sentence gives the narrow claim. The conclusion (a narrow claim would meet the rule) still holds, because `fischer-2011-bystander-meta-analysis` plus the laboratory line (`darley-1968-bystander-intervention`, `latane-1981-group-size-helping`, one group) are two independent units, one a meta-analysis. No grade or fact changes.

Exact correction. Replace the sentence with: "A narrow claim, that added bystanders lower each person's chance of helping, would meet the rule for solid: the meta-analysis ([[fischer-2011-bystander-meta-analysis]]) is independent of the founding laboratory work, and the Copenhagen camera study finds the same individual-level effect in real violence ([[liebst-2019-cctv-bystander]]). The meta-analysis finds the effect weaker in dangerous situations, so the narrow claim should not be limited to low-danger ones on the field study's account."

Twin with the same wording: `map/2-social-influence/group-decisions/bystander-intervention.md` (the card), body line 56 ("the narrow individual-level statement would meet the rule for solid on the meta-analysis plus the independent field study"). That line names no danger scope, so it is consistent with the corrected sentence; no change needed there.

Everything else checked and holds: Fischer 2011 (105 effect sizes, more than 7,700 participants, g = -0.35, fixed effects; weaker when dangerous, perpetrator present, non-strangers); Liebst 2019 (764 bystanders, 81 incidents); Philpot 2020 (219 conflicts, three countries, 9 of 10); Levine and Crowther 2008; Manning 2007; Kassin 2017; Drury 2009 (more than 90 survivors); Dezecache 2021 (32 survivors); Choi 2025 (PubMed 39709174: 119 registered arrests, 22 (18.5%) given CPR before ambulance crews, 19 by bystanders). Absence line "has no independent replication" (the camera study): OpenAlex list of works citing Philpot 2020 with "bystander" in the title shows video studies only by the same team; holds today.

## Unit 3: `ledger/claims/collective-effervescence-bonds-ritual-crowds.md` — fail, firm, W52

Evidence. Claim line 58: "... the lottery study does not isolate synchrony or a shared high, and the expectancy critique is unanswered." The critique is `atwood-2022-expectancy-synchrony` (Open Mind, doi 10.1162/opmi_a_00067). A direct published reply exists:

- Tunçgenç, Bamford, Fawcett and Cohen (2023). "The Synchrony-Prosociality Link Cannot Be Explained Away as Expectancy Effect: Response to Atwood et al. (2022)". Open Mind 7, 711-714. doi 10.1162/opmi_a_00103.
- Opened today: https://api.crossref.org/works/10.1162/opmi_a_00103 (title, four authors, volume 7, pages 711-714, abstract) and https://api.openalex.org/works/doi:10.1162/opmi_a_00103. Found through the OpenAlex list of works citing the Atwood paper.
- Its abstract says it counters the critique with (1) studies free of experimenter expectancy that still show a positive link between synchrony and prosociality and (2) developmental evidence on participant expectancy, and concludes that good-quality evidence already exists beyond expectancy.

So "unanswered" is false today as an absence line. The reply has no library note (grep over `library/`, `map/`, `ledger/`, `frontier/`: no hit for the DOI or the first author). The missing note is an outside find and not the fail; the fail is the sentence that asserts no answer exists. The grade is not affected: one reply by synchrony researchers does not settle the dispute, and the meta-analysis in `rennung-2016-synchrony-prosociality-meta` still loses its behavioural gain under blinding (full text re-read, Europe PMC PMC5137339: behaviour, blinded g = 0.07, 95% CI -0.19 to 0.33, k = 9).

Exact correction. In line 58 replace "and the expectancy critique is unanswered" with: "and the expectancy critique is disputed, not settled: a published reply (Tunçgenç, Bamford, Fawcett and Cohen 2023, Open Mind 7, 711-714, doi 10.1162/opmi_a_00103; abstract opened, no source note yet) points to studies without experimenter expectancy that still find the link". Grade stays contested. The librarian should add a note for the reply and link it from `atwood-2022-expectancy-synchrony`, `rennung-2016-synchrony-prosociality-meta` and `mogan-2017-synchrony-meta`.

Twin with the same false line (W49 for its owner): `map/3-emotion-identity/collective-emotion/collective-effervescence.md` line 53, "and the expectancy critique below is unanswered". Same correction.

Everything else checked and holds: Tewari 2012 (416 pilgrims, 127 controls); Khan 2016; Hopkins 2015; Neville and Reicher 2011; Clingingsmith 2009; Páez 2015 (four studies); Pizarro 2022 (k = 50, N = 182,738); Liebst 2019 (festival); Yudkin 2022; Atwood 2022 abstract; Rennung 2016 full text (g = 0.48; attitudes blinded 0.31 against 0.60; behaviour blinded 0.07 against 0.63; almost all in laboratories); Mogan 2017 still has no abstract on OpenAlex, so "results were not read" is true; six independence groups recounted.

## Not re-opened

- Unit 1: the text of the Science erratum (10.1126/science.aem1178); only the Crossref update records were opened. Whether the 2024 paper's "roughly 20%" is relative or in points was read from the abstract only.
- Unit 3: "4 of the 15 blinded experiments" by two of the Atwood authors (the per-study blinding column of the Rennung study table was not legible in the extracted text); Yudkin 2022 "no stay-at-home comparison group" (note-level); Clingingsmith one cohort.
- Unit 4: the full texts behind the Haroon 2023 and Horta Ribeiro 2020 figures were matched against their notes, not re-opened today; González-Bailón and Lazer 2025 (doi 10.1073/pnas.2522011122) has no abstract and its text was not opened. The Reuters Institute review page was opened and gives the UK figure as between six and eight percent.
- Unit 5: the Altay 2026 preprint PDF and the OSF record answered 403 today and were not opened. Confirmed from the Crossref abstract of 10.31234/osf.io/sgvr8_v1: 443 studies, 12.0% median ever-exposure, top 1% median 70%. Not re-opened: 19 concentration studies, five with a top-1% figure, range 37% to 80%, 13 of 19 on Twitter/X, 12 with the United States, "almost no behavioural exposure data" for video and messaging apps. The Moore 2023 preprint (no user-share statistic) and the Dahlke 2026 full text (no user share of volume) were not re-opened; their abstracts were.
- Unit 6: the full texts of van Zomeren 2008, Agostini 2021, Simon 1998, Stürmer 2004 and McAdam 1986 (abstracts only, as the notes say); the da Costa 2023 full text was opened (Europe PMC PMC10162496: r = 0.41, CI 0.37 to 0.45, k = 439, N = 105,608; 0.48 emergent against 0.34 pre-existing groups).

## Outside finds (no note; never fails)

Unit 1
- Hiraishi, Ikeda, Saito, Yamada and Suga: the Japan preregistration (OpenAlex record of 10.17605/osf.io/5kpd4, 2026-03-23) refers to the team's own earlier US replication of Costello 2024. No note for either. It bears on the claim's first up-condition.
- Erceg, Kunst, Kostanić and Galić 2026, SSRN 10.2139/ssrn.7661495, on whether AI-induced belief change lasts (title only; no abstract on OpenAlex).
- Stasielowicz 2025, European Journal of Social Psychology, 10.1002/ejsp.70041: meta-analysis of interventions against conspiracy beliefs (273 effects, 56 samples, N = 27,996, g = 0.16 in its abstract; notes that long-term research is scarce).

Unit 2
- Lindegaard, Liebst, Bernasco and Philpot 2026, Journal of Social Psychology, 10.1080/00224545.2026.2729059: the high helping rate for public assaults does not carry over to commercial robberies (same team; bears on "how often somebody helps").
- Lindegaard and colleagues 2021, 10.1177/19485506211042683 (danger level and bystander intervention; same team).
- Hauspie and colleagues 2025, 10.1177/08862605251399671 (bystander intervention in public harassment).

Unit 3
- Tunçgenç and colleagues 2023 (above): needs a note.
- Charles, van Mulukom and Dunbar 2026, Proceedings of the Royal Society B, 10.1098/rspb.2026.1174 (religious rituals and bonding, UK and Brazil).
- Jia and colleagues, Stage 1 Registered Report on synchronised singing, 10.31234/osf.io/pv3m9_v6.
- Hu and colleagues 2022 review, 10.1016/j.actpsy.2022.103513.

Unit 4
- Brown and colleagues 2026, Political Communication, 10.1080/10584609.2026.2671765 (mild ideological echo chambers on YouTube, driven by user choices).
- Ibrahim and colleagues 2023, 10.1093/pnasnexus/pgad264; Hosseinmardi and colleagues 2024, 10.1073/pnas.2313377121; Fraxanet and colleagues 2025, 10.1140/epjds/s13688-025-00585-3 (named in held notes, no notes of their own).

Unit 5
- Ecker and colleagues 2024 (Nature comment, 10.1038/d41586-024-01587-3) and Ecker and colleagues 2025 (American Psychologist, 10.1037/amp0001448): the claim already says the first has no note; that is still true.
- Carry-back suggestion, not a fail: the held note `eady-2023-ira-exposure-2016` reports that 70% of exposures to Russian influence accounts on Twitter in 2016 fell on 1% of users. Bergeron-Boutin 2026 itself sets that figure beside the Grinberg one (full text, Europe PMC PMC13418747). The content class is foreign influence posts, not listed fake news sources, so the claim is not wrong to leave it out; the owner may add it as a neighbouring result.

Unit 6
- Górska and Tausch 2022, Social Psychological and Personality Science, 10.1177/19485506221133882 (abstract opened on OpenAlex): three-wave panel in Poland, random-intercept cross-lagged model; politicized identity came out as a consequence, not an antecedent, of action intentions for a disadvantaged outgroup. This is the pattern named in the claim's third down-condition (action predicts later identity and not the reverse), in one sample, for intentions and advantaged-group solidarity. It needs a note and a line in the claim.
- Thomas, Zubielevitch, Sibley and Osborne 2019, Personality and Social Psychology Bulletin, 10.1177/0146167219879111 (abstract opened): national panel (N = 2,574 and N = 13,367); identity predicted increases in collective action support over time. Independent support with temporal order.
- Akfırat and colleagues 2021 (10.5817/cp2021-4-10): the claim already says it has no note; still true (grep). da Costa 2023 pools it with the two SIMCA meta-analyses (Table 5).

## Other observations (outside my units)

- `library/frontier-2020s/costello-2026-llm-bunking-conspiracies.md`: the current arXiv and OpenAlex title differs from the note's title, and one more author is listed. Librarian to recheck.
