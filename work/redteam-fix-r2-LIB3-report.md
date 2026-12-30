# Red-team round 2, fix part LIB3: owner report (librarian, 2026-12-30)

Fifteen units on the list, fifteen changed. No correction declined outright; six were narrowed or extended against the source (marked below). Each file carries one `redteam_fix_r2` record and is back in `draft`. The generated "Cited by" lines were not touched.

## Per unit

| unit | what changed | written from |
|---|---|---|
| `van-de-rijt-2014-success-breeds-success` | `access: open`. Method names the four sites and samples. **Extended:** the line "no effect sizes appear in the opened text" became false once the full text was open, so it now gives the later-success rates (39/70, 77/90, 31/40, 52/66%, control against treated). | Full text, PMC4024896, opened today (Methods passage and Results) |
| `van-knippenberg-2011-embodying` | The overlap with `haslam-2020-leadership` is two of its three authors (Platow, Haslam), not all. | OpenAlex author list of 10.1177/2041386620962569, opened today; author field of `haslam-2020-leadership` |
| `walter-2019-continued-influence-meta` | The "no other card cites this note" sentence is cut. | `source-credibility` line 52 |
| `wermers-1999-mutual-fund-herding` | `sias-2004-institutional-herding` added: a same-quarter measure cannot show cross-quarter following. | The Sias note |
| `yamagishi-2008-shared-group-membership` | `romano-2021-national-parochialism` added. **Narrowed:** "overlapping team" is now "shares an author" (Yamagishi only), and the design differences (prisoner's dilemma, real nations) are stated. | The Romano note, author field and Replication and critique |
| `aliber-2023-manias-panics-crashes` | Five stages listed (displacement, boom, overtrading, revulsion, tranquility). Garber's thesis stated and linked, with the note that it is disputed. `goetzmann-2015-bubble-investing` and `gorton-2020-good-booms-bad-booms` added. | OpenAlex abstract of 10.1590/0101-31572001-1462, opened today; the three notes |
| `asch-1956-minority-of-one` | `lalancette-1990-asch-fails-again` and `mori-2010-asch-without-confederates` added; the dissenter sentence is now Asch's own result, from the secondary summary, not found by the one held study without confederates. | The two notes |
| `bak-coleman-2021-stewardship` | States what each index shows for the letter and the reply. The abstract OpenAlex gives for the letter is about PhD students and patents, so it is another paper's. | OpenAlex and Crossref records of both DOIs, opened today |
| `bernays-1928-propaganda` | The "did not open a source" sentence is replaced by the held measurements. **Narrowed:** "measured effects are small" is spelled out per study with its scope, and the ledger claim's exceptions are mentioned. | Notes `kalla-2018-minimal-persuasive-effects`, `coppock-2020-political-advertising`, `shapiro-2021-tv-advertising`, `mercier-2017-how-gullible`; claim `mass-persuasion-is-easy` |
| `brady-2017-moral-contagion` | Ceiling (`candia-2026-moral-saturation`) and `batson-2007-anger-at-unfairness` added; the pooled 13% is attributed to the original lab; both elite studies reported. **Narrowed:** "outside study" is "by other authors", because the Candia note says its team is not fully outside Brady's network. | The two notes; OpenAlex abstracts of 10.1037/xge0000532 and 10.1037/xge0001247, opened today |
| `mackay-1841-delusions` | `hoppit-2002-myths-south-sea-bubble`, `garber-2000-famous-first-bubbles`, `mcclure-2017-tulipmania-timing` and `goetzmann-2015-bubble-investing` added; the "no source in this batch" line and the "until checked" line replaced. **Narrowed:** both South Sea sources were read as abstracts, and neither abstract checks Mackay's text. | The four notes |
| `van-bavel-2020-covid-response` | `graso-2026-behavioural-science-pandemic-response` added as a field-level critique; IJzerman is the main early critique. | Crossref reference list of 10.1038/s41562-026-02506-4, opened today (reference 1 is this paper); the Graso note |
| `bai-2025-llm-messages-policy` | Method gives four arms in Studies 1 and 2, two arms in Study 3, with sample sizes and topics; the parity bullet is scoped to Studies 1 and 2. | Full text, PMC12215518, opened today |
| `brown-2024-loss-aversion-meta-analysis` | Yechiam and Zeif 2025 added; the "leg needed for a solid grade" line now says the claim has been contested since 2026-12-20. | IDEAS abstract of 10.1016/j.joep.2025.102801, opened today; claim `loss-aversion` |
| `carrillo-2026-talk2ai-llm-persuasion` | One of four held studies with four weeks or more of chatbot use. **Narrowed:** the auditor's "it is the one that models weekly self-rated persuasion with a per-person intercept" is an exclusive claim no held note supports; the line now says what Velez has and this study lacks. | Notes `velez-2026-stealth-ai-persuasion`, `kirk-2025-relationship-seeking-ai`, `fang-2025-chatbot-psychosocial-rct`, `carrillo-2026-talk2ai-dataset` |

## Twins for other owners

- `map/6-markets/mania-anatomy/minsky-kindleberger-anatomy.md:22` (glossary, copied into `GLOSSARY.md`): revulsion is called the final stage of a mania. The Saqib abstract puts it fourth of five; tranquility is last.
- `cases/markets/south-sea-bubble-1720.md:82`: says the Mackay note records that no source in its batch checks the South Sea chapter. The note now names `hoppit-2002-myths-south-sea-bubble` and `garber-2000-famous-first-bubbles`, and says neither abstract checks Mackay's text.
- `map/7-media-digital-crowds/ai/ai-persuasion.md:211` and `ledger/claims/llms-persuade-as-well-as-humans.md:232`: three experiments, N = 4,829, given as the base for parity with lay writers. Only Studies 1 and 2 (N = 1,203 and 2,016, all arms) had a human arm.

## Outside finds

None new. Yechiam and Zeif 2025 stays without a note, as before.

## Grade doubts

None.

## Not opened

The Europe PMC full-text XML for PMC12215518 answered HTTP 500 twice; the PMC page and the publisher page both answered 200, and the PMC page was read.

## Checks

`tools/validate.py`: 0 errors. `tools/wording_check.py --offline --cross`: one prose hit, a stock methods phrase ("linear mixed models with a random intercept") on line 41 of `carrillo-2026-talk2ai-llm-persuasion`, which this fix did not touch; no long quotes. An own 7-word check of the added lines against the pages opened today found only a DOI and a URL.

## Second key (skeptic, 2026-12-30)

15 files checked. The two full texts, the Saqib, Brady 2019, Wang and Inbar 2022 and Yechiam and Zeif abstracts, the OpenAlex author list for `steffens-2021-leader-prototypicality`, both PNAS letter records and the Crossref reference list for `graso-2026-behavioural-science-pandemic-response` were opened again. Every other new sentence was checked against the held note it cites. Result: 13 pass, 2 minor, 0 fail. The owner's narrowings are upheld.

| note | verdict | finding |
|---|---|---|
| `van-de-rijt-2014`, `van-knippenberg-2011`, `walter-2019`, `wermers-1999`, `yamagishi-2008`, `aliber-2023`, `asch-1956`, `bak-coleman-2021`, `bernays-1928`, `mackay-1841`, `van-bavel-2020`, `bai-2025`, `brown-2024` | pass | every new sentence matches its source |
| `brady-2017-moral-contagion` | minor, fixed in place | "More such words do not keep adding shares" was flat. The held study is one correlational test of density, not of word counts. It now reads as a possible ceiling |
| `carrillo-2026-talk2ai-llm-persuasion` | minor, fixed in place | the methods phrase on mixed models (Method, analyses bullet) is reworded; the changed paragraph matches its notes |

**Twins.** The owner's are confirmed at their lines. Two more repeat the Bai error:

- `frontier/review.md:761`: model and lay messages "equal in 4,829 people". The human arm was in Studies 1 and 2 only (N = 1,203 and 2,016, all arms).
- `frontier/frontier-generative-ai-and-synthetic-crowds.md:341`: three experiments, N = 4,829, given as the base for parity. Same correction.

**Doubt, not a confirmed error.** `library/frontier-2020s/carrillo-2026-talk2ai-dataset.md:63` calls its corpus the only multi-week open dataset of such conversations found so far. The `fang-2025-chatbot-psychosocial-rct` note names a public data and code record (10.5281/zenodo.24873973). Zenodo answered 429 twice, so whether it holds conversations was not read.

**Grades.** No grade is touched by these changes.

**Checks.** `wording_check.py --offline --cross` on the 15 files, the two fixed files after their fix: 0 prose hits, 0 long quotes. `validate.py`: 0 errors.
