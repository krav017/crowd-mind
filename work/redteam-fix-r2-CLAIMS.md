# Red-team round 2 fix list, part CLAIMS (owner: skeptic)

Brief: `work/brief-redteam-fix-r2.md`. Edit only the files listed here.

## ledger/claims/lasting-isolation-residue.md

- **FAIL (JC)**; audit part `work/redteam-r2-K2.md` (the block on this unit has the full evidence). Class: W50 (with W49)
- Finding: Line 69 prints Madigan's 0.26 and 0.32 and omits the published letter re-examining that paper's effect sizes (Daly 2023) and the reply. The note library/frontier-2020s/madigan-2023-youth-depression-anxiety-meta.md line 53 and the sibling frontier/frontier-pandemic-collective-behaviour.md line 290 both carry it; both DOIs opened at OpenAlex.
- Auditor's correction: Add after the Madigan sentence: "A published letter re-examines the quality ratings and effect sizes of the studies behind the larger changes (Daly 2023, doi 10.1001/jamapediatrics.2023.3046), with a reply by Neville and Madigan (doi 10.1001/jamapediatrics.2023.3043). Neither was read, so the 0.26 and 0.32 are the figures as printed."

## ledger/claims/collective-effervescence-bonds-ritual-crowds.md

- **FAIL (firm)**; audit part `work/redteam-r2-K1.md` (the block on this unit has the full evidence). Class: W52
- Finding: Line 58 says "the expectancy critique is unanswered". A published reply to Atwood et al. 2022 exists: Tuncgenc, Bamford, Fawcett and Cohen 2023, "The Synchrony-Prosociality Link Cannot Be Explained Away as Expectancy Effect: Response to Atwood et al. (2022)", Open Mind 7, 711-714 (opened https://api.crossref.org/works/10.1162/opmi_a_00103 and the OpenAlex record). It has no library note. The same line is in map/3-emotion-identity/collective-emotion/collective-effervescence.md line 53.
- Auditor's correction: Replace "and the expectancy critique is unanswered" with: "and the expectancy critique is disputed, not settled: a published reply (Tuncgenc, Bamford, Fawcett and Cohen 2023, Open Mind 7, 711-714, doi 10.1162/opmi_a_00103; abstract opened, no source note yet) points to studies without experimenter expectancy that still find the link". Grade stays contested. Same fix in the card; librarian adds a note for the reply.

## ledger/claims/outrage-is-socially-reinforced-online.md

- **FAIL (JC)**; audit part `work/redteam-r2-K3.md` (the block on this unit has the full evidence). Class: W49
- Finding: Line 46 gives the browser-tool result (own posts 25% to 30% less toxic, beknazar-yuzbashev-2025) as the only evidence for the exposure rival. The library holds library/frontier-2020s/gruning-2026-nextdoor-filtering.md (lines 76-80: two Nextdoor trials, 100,000 users each, views of offensive content down 12% and 95%, no change in offensive posts or comments created; arXiv abstract 2607.21853 opened), which frontier/frontier-feeds-and-polarization.md line 229 and frontier/hypothesis-hostility-edge-from-ranking.md line 263 set beside it. The same line calls the browser-tool paper 'a working paper'; the AEA page for id 10.1257/aer.20250068 (opened, 200) and DataCite 10.82444/warw.35249689 list it as forthcoming in the American Economic Review.
- Auditor's correction: After the browser-tool sentence on line 46 add: two trials inside Nextdoor, each with 100,000 users, hid offensive content (views down 12% and 95%) and found no change in the offensive posts or comments users created (gruning-2026-nextdoor-filtering, Key findings 4.2 and 5.2; preprint, no preregistration), so the exposure rival has one result for it and one larger null. Change 'a working paper' to 'accepted at the American Economic Review, forthcoming (AEA page opened 2026-12-28)'. Grade stays contested.

## ledger/claims/identity-first-sorting-by-feeds.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-K2.md` (the block on this unit has the full evidence). Class: wording
- Finding: Line 69 merges two Milli 2025 findings: it says the ranking pushed up out-group-hostile posts "that users did not prefer". The note (Key findings) and the abstract opened at https://api.openalex.org/works/doi:10.1093/pnasnexus/pgaf062 say users did not prefer the political tweets the algorithm chose. All figures, absence lines and the hypothesis grade hold.
- Auditor's correction: "... found that Twitter's engagement ranking pushed up out-group-hostile posts, and that users did not prefer the political posts it chose."

## ledger/claims/bystander-apathy.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-K1.md` (the block on this unit has the full evidence). Class: scope
- Finding: Line 42 scopes the proposed narrow claim to "ambiguous, low-danger situations" but names as its second source the Copenhagen camera study, which coded 764 bystanders in 81 violent incidents (note liebst-2019-cctv-bystander; abstract at https://api.openalex.org/works/doi:10.1002/ab.21853). Grade and every other fact hold.
- Auditor's correction: Reword to: "A narrow claim, that added bystanders lower each person's chance of helping, would meet the rule for solid: the meta-analysis (fischer-2011-bystander-meta-analysis) is independent of the founding laboratory work, and the Copenhagen camera study finds the same individual-level effect in real violence (liebst-2019-cctv-bystander)." Drop the "ambiguous, low-danger" scope or rest it on the meta-analysis and laboratory line only.


# Twins: other places that repeat a wrong fact corrected today

The corrected library note is the source for each (its report is named). Correct that statement only; same record and same signing as the rest of the part.

## ledger/claims/automatic-obedience.md

- Line 57: directions called unknown are now in the note `haslam-2014-meta-milgram` (full text Table 5).

## ledger/claims/two-systems-fast-and-slow.md

- Line 42: neither critique detail (separate dimensions; unintentional yet controllable) is in the abstract; there is a 2018 comment by Pennycook and colleagues and an authors' rejoinder, bodies not opened, side not stated (`melnikoff-2018-mythical-number-two`).

## ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md

- Line 21: says the source note states that the Euro 2004 evaluators helped design the policing. The note `stott-2008-tackling-hooliganism` records that this role is not confirmed, and gives the co-authorship of the guideline papers and the funder instead. Line 23: "not out of prior motives": the Nassauer abstract says situations can override motives and strategies; it does not rank or exclude them (`nassauer-2019-situational-breakdowns`).

## ledger/claims/mass-panic-in-disasters-is-rare.md

- Line 22: says the five Newcastle metro drills were unannounced. The 1991 paper does not say whether users were warned; the two staff in drill 2 knew (`proulx-1991-underground-evacuation-messages`).

## ledger/claims/group-polarization-in-deliberation.md

- Line 47: the 2002 abstract shows changed views and leaves the cause open; the 2022 article PDF is open and was read in part (pp. 1214-1215) (`luskin-2002-considered-opinions`).

## ledger/claims/llms-persuade-as-well-as-humans.md

- Line 232: gives three experiments and N = 4,829 as the base for parity with lay writers. Only Studies 1 and 2 (N = 1,203 and 2,016, all arms) had a human arm (`bai-2025-llm-messages-policy`).

## ledger/claims/investor-sentiment-predicts-returns.md

- Line 54: it is the only meta-analysis held in the library, not the only one that exists (`gric-2023-sentiment-meta-analysis`).

## ledger/claims/committed-minorities-flip-conventions.md

- Line 175: 3 bots of 12 holds for the consistent arm of Mlakar 2026 only; the inconsistent arm had 4 bots (2 fixed, 2 random) with the same 25% average (`mlakar-2026` note, Method).

## ledger/claims/trust-migration-from-institutions-to-in-groups.md

- Line 103: the rise in trust in government covers the 88 same-mode countries where the item was asked, not all 95 (`ireland-2026` note, Key findings).

## ledger/claims/two-systems-fast-and-slow.md

- Also lines 58 and 63: "separate dimensions" is not in the Melnikoff abstract. PubMed lists three comments plus the authors' rejoinder, not four comments (`work/redteam-fix-r2-CARD2-report.md`).

## ledger/claims/mass-persuasion-is-easy.md

- Line 39 gives the German exposure as school and youth organisation only; the `voigtlander-2015-nazi-indoctrination` abstract adds radio, print and film, as line 29 already says.
