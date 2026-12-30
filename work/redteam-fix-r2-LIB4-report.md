# Red-team round 2 fixes, part LIB4 (owner: librarian), 2026-12-30

15 units in `library/frontier-2020s/`, all repaired, all `status: draft` for the skeptic. No correction declined outright; departures from the auditor's wording are marked "differs". Validator: 0 errors. `wording_check --offline --cross` over the 15 files: one hit, the Pew survey question wording in `pew-2025` line 31, which predates this fix and was left alone.

Europe PMC's `fullTextXML` answered HTTP 500 (outage) for every PMC paper today. Those texts were read through NCBI efetch (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=<number>`, HTTP 200).

## Units

| unit | what changed | source it was written from |
|---|---|---|
| `chiossi-2023-short-form-videos-prospective-memory` (FAIL) | Assignment stated: each person was randomized between their own most-used app and rest. Thesis scoped to one small experiment. Platform contrast called confounded. Added: 80% to 49% accuracy (p. 9), 15 people in the TikTok group (p. 7) | arXiv 2302.03714 PDF, pp. 3, 7, 9 |
| `coppock-2020-political-advertising` (minor) | One viewing session; two ads in one arm of the primary weeks. Point estimates added | PMC7467695 |
| `corcoran-2020-goal-contagion-null` (FAIL) | Three preregistered studies, Registered Report. `evidence_type: replication` (conceptual) | PMC7909217. The OSF title was read in its reference list; the OSF API answered 403, so the OSF page was not opened, and the note says so |
| `cornelli-2023-crypto-shocks-retail-losses` (minor) | Working-paper loss figure worded as an estimate; journal version recorded; the 73% to 81% line reworded (7-word run) | BIS work1049 page; Crossref 10.1057/s41308-025-00275-0 |
| `costello-2026-llm-bunking-conspiracies` (minor) | v4 title, ten authors in v4 order (Pennycook before Rand), version in venue, former title in Method | arXiv API v1 to v4, v4 PDF, OpenAlex |
| `dutta-2021-ira-contact-behavior` (FAIL) | "Only" scoped to posting behaviour; Bail's two follow-behaviour nulls added, also to the safe statement | PMC6955293 |
| `gric-2023-sentiment-meta-analysis` (FAIL) | Second look's version used: 2021 meta-analysis recorded, with what its abstract leaves out; absence line carries a search run today | OpenAlex W4382499130, DOAJ, two OpenAlex searches |
| `liu-2025-llm-incentivized-humans` (FAIL) | Pooled null of the held meta-analysis added; not separate evidence | `holbling-2025-llm-persuasion-meta-analysis`, Method and Key findings |
| `lucchini-2022-reddit-committed-minorities` (FAIL) | Hasso 2022 summarised from its abstract. A 7-word run in the record `skeptic_twin_r7` reworded, no fact changed | IDEAS/RePEc page |
| `mehdizadeh-2026-llm-naming-topology` (FAIL) | Thesis, Method, Key findings and critique rewritten to v2. One phrase in the old `review` record reworded (7-word run) | arXiv API, v2 PDF (paragraphs cited), v1 PDF for the version line |
| `pew-2025-public-trust-government` (minor) | Both halves of the valgardsson finding. Differs: "legal system", the note's term, not "courts" | `valgardsson-2025-crisis-political-trust` |
| `robertson-2023-negativity-news` (FAIL) | Registered Report, Stage 1 date, 22,743 and 12,448 trials. `evidence_type: large-preregistered`. Added: the analysis was registered, the trials were run earlier (2013 to 2015) | PMC10202797 |
| `steinert-threlkeld-2021-state-protester-violence` (minor) | Weaker robustness of the protester-violence result. Differs: weighting by tweets restores the one strategic-model result. The country-splits line says the main text sums them up | PMC10722884 |
| `valgardsson-2025-crisis-political-trust` (FAIL) | Skeptic record of 2026-12-27: copied run reworded, closing no-shared-run sentence removed. Advisory link to the 2018 to 2025 series added | Work list; `ireland-2026-science-versus-scientists-trust` Key findings |
| `katsagounos-2021-superforecasting-reality-check` (FAIL) | Second look's version used: Benjamin 2023 named as the other outside test of training, with limits; both training studies of the first project linked; map line scoped to this study | `benjamin-2023-hybrid-forecasting`, Method, Key findings (section 5.5) and critique |

## Corrections declined

None in full. `steinert-threlkeld-2021`: "at every level" in the Thesis kept, since Figure 3 of the paper has protester violence always going with smaller later protests; the hedge is in Key findings.

## Twins for other owners

- `ledger/claims/investor-sentiment-predicts-returns.md:54`: "The only meta-analysis" should read "The only meta-analysis held in the library".
- `frontier/frontier-retail-investors-and-social-finance.md:193` and `frontier/review.md:749`: Hasso 2022 is called unread. Its abstract opens at IDEAS/RePEc: GameStop traders had a record of speculative, lottery-type trading, were more likely to close before the peak; many retail investors were short at the onset; speculation, not purely a protest. The abstract mentions no forum accounts. No note, not support.
- `library/frontier-2020s/ashery-2025-llm-conventions.md:123`, `frontier/frontier-generative-ai-and-synthetic-crowds.md:364`, `frontier/frontier-collective-intelligence-and-forecasting.md:210`: centralised networks are said to settle quickly or sooner without condition. In v2 this holds at long memory only (190 against 615 rounds at memory 10); at memory 2 they were slower (926 against 419). The speed-up was uncertain in Gemini 2.5 Flash-Lite and absent in GPT-4o-mini. The ashery line also cites v1; the leakage search was repeated on v2, 0 hits.
- `library/frontier-2020s/barton-2025-context-switching-prospective-memory.md:41` and `ledger/claims/short-form-video-shortens-attention.md:24`: not wrong, but Chiossi is described as an experiment without its limit (platform groups follow the user's own habits).

## Outside finds (no note), from the audit parts

- Erceg and colleagues 2026 (DOI 10.2139/ssrn.7661495), bears on the dated "no independent replication" line in `costello-2026-llm-bunking-conspiracies`. Named by the auditor; not opened by me, and the line was left alone (minor, wrong fact only).
- Mohammadzadeh, Heirany and Taftiyan 2021 and Hasso and colleagues 2022: named in the notes above.

## Grade doubts

None that move a grade. `robertson-2023` and `corcoran-2020` now carry an evidence type that can support `solid`. They are cited by `virality-drivers` (contested), `mimetic-desire` (hypothesis), `tarde-imitation` (contested) and the claim `moral-outgroup-content-spreads-further` (contested, not in its lists). Corcoran shares its team with `brohmer-2021-goal-contagion-meta`; Robertson measures clicks, not shares.

For the orchestrator: titles in `INDEX.md` and `library/BIBLIOGRAPHY.md` for `costello-2026` and the "Cited by" lines need the usual regeneration.

## Second key (skeptic, 2026-12-30)

Every source named in the unit table was opened again, except the OSF page (not opened by the owner either) and the held notes, which were read in the repo. Verdicts: 13 pass (one of them on the second check), 2 minor, 0 open fails.

| unit | verdict | note |
|---|---|---|
| `chiossi-2023`, `coppock-2020`, `corcoran-2020`, `cornelli-2023`, `costello-2026`, `dutta-2021`, `gric-2023`, `lucchini-2022`, `mehdizadeh-2026`, `robertson-2023`, `steinert-threlkeld-2021`, `katsagounos-2021` | pass | cured from the source; figures compared at the place cited |
| `liu-2025-llm-incentivized-humans` | minor | the pooled result is the Claude edge of the earlier version only; one clause reworded in place |
| `pew-2025-public-trust-government` | minor | Thesis reworded in place: 8-word run shared with the survey question |
| `valgardsson-2025-crisis-political-trust` | fail, then pass | corrected by the owner and signed on the second check; see below |

**Fail on the first check, now cured.** The owner wrote the 88 countries and the interval as asked; the sentence matches the `ireland-2026` note and the file is signed. The correction given was: `library/frontier-2020s/valgardsson-2025-crisis-political-trust.md`, Replication and critique, second bullet, added in this round: "in the average of its 95 countries, strong trust in the national government rose by 3.6 points". The government item was asked in 88 of the 95. Write: "in the average of the 88 same-mode countries where the item was asked, strong trust in the national government rose by 3.6 points (1.4 to 5.7)". Source: `ireland-2026-science-versus-scientists-trust`, Key findings (government and journalist items cover 88 and 94 countries; Figure 1 note, p. 14; Table S16). The claim `trust-migration-from-institutions-to-in-groups` line 97 already has it right. The rest of the unit is cured: the copied run is gone from the old record.

**Evidence types.** `corcoran-2020` to replication (conceptual) and `robertson-2023` to large-preregistered both hold in the full texts. No card or claim graded `solid` cites either note. The four files that do are `mimetic-desire` (hypothesis), `tarde-imitation`, `virality-drivers` and `moral-outgroup-content-spreads-further` (contested).

**Older review records.** Three were edited (`lucchini-2022` skeptic_twin_r7, `mehdizadeh-2026` review, `valgardsson-2025` skeptic_redteam_fix_r1). Each edit rewords one copied run. No verdict, date or figure changed. In the valgardsson record the closing sentence on shared runs was also removed, as the work list asked, because it was untrue.

**Twins.** The owner's list was checked against the files and the sources and is right. Found in addition:

- `frontier/review.md:788`, `frontier/review.md:949`, `frontier/frontier-generative-ai-and-synthetic-crowds.md:388`: on-platform behaviour is said to rest on one uncontrolled before-and-after association. That is true of posting only. Write "posting behaviour" and add: whom users follow showed no significant change over one month (two of the six outcomes in `bail-2020-ira-twitter-attitudes`; full text PMC6955293). `library/bench/ruck-2019-ira-twitter-polls.md:102` has a softer form ("less settled").
- `ledger/claims/trust-migration-from-institutions-to-in-groups.md:103`: the 3.6-point rise in trust in the national government is set beside "the 95 countries" without saying that the item was asked in 88 of them. Line 97 of the same file has it right.
