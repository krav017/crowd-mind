# Round 7 results (seed 20261223, 30 units)

## Part B (10 units): 4 fail, 2 minor, 4 pass
- FAIL frontier-generative-ai-and-synthetic-crowds: Unknown "other issues" unmeasured, but the velez-2026 note records a covert-prompt pilot on a second issue (classes 1, 2).
- FAIL kim-2025-correlated-llm-errors: 8-word run copied from the abstract (class 7).
- FAIL bail-2020-ira-twitter-attitudes: "one of two individual-level tests, both null"; outside find Dutta 2021 CSCW (doi 10.1145/3449164) reports behaviour change (class 5, absence wider than search).
- FAIL katsagounos-2021-superforecasting-reality-check: training finding contradicts the full text it cites (4.3, Fig. 3); 9-word copied run (classes 6, 7).
- minor: movements theme (Mlakar wording), anisin-2020 (two untraceable phrases).
- pass: stockpiling, staff-guidance, fletcher-2024, yang-2024.
- Twins: chang-2016-forecasting-training:46; forecasting-and-calibration card:61; ledger forecasting-skill-is-real-and-trainable:14; collective-intelligence theme:182 ("most of all among the best models"); review.md:752 ("10 days after"); Bail twins (troll-farms-shift-opinion, mueller-2019, howard-2018, ssci-2019) mostly hold.

## Part C (10 units): 0 fail, 5 minor, 5 pass
- minor: network-level (Searched widened), kishi-2020 (2021 ACLED report recorded), koont-2024 (Kelly wording; outside find Fascione 2025 "Mind the App"), mitts-2022 (outside find Broniatowski 2023), feliciani-2023 (English-language over-representation caveat). Skeptic additions to notes need a librarian second key.
- pass: tic-wave, attention-cap, hostile-content-dose, kirk-2025, altay-2022.
- Residual out-of-unit findings (not fixed, listed in HANDOFF): review.md:573 and retail theme:180 (no study separates mobile banking and social media: Fascione 2025 tests both, not concentration); review.md:723 and misinformation theme:224 (removal cuts circulation on the acting platform: Broniatowski 2023 counter-find for vaccine content); itaewon case:89 (Feliciani "no riskier per person" needs the selection caveat); islam-2020 note:53 ("small share" vs 14.0% on Facebook).

## Part A (10 units): 0 fail, 5 minor, 5 pass
- pass: review.md (every number traced, table matches all 24 files, no Unknown answered by a note), rauchfleisch-2026, groh-2024, arbuckle-2022, mueller-vahl-2022.
- minor: misinformation theme (deverna bullet cited and narrowed), hostility-edge / protest-news / science-trust (Current grade did not cover every near-test; paragraphs added: skeptic substance edits, need a theorist second key), alsharawy-2025 ("seemingly").
- Residual out-of-unit findings (not fixed, listed in HANDOFF): tiktok-tics-2021 case:47 (absence of creator-patient order; mueller-vahl full text PMC9014744 gives it: channel Feb 2019, first patient May 2019); ledger mass-social-media-induced-illness:19 ("from 2020"; first patient May 2019); social-media-induced-illness card:49 (reply PMC9129092: 32 patients, about equal sex ratio). Librarian request: extend mueller-vahl-2022 from the open full texts.

## Round 7 total: 4 of 30 fail (13.3%). Over the 10% bar (3 of 30). Per owner decision: fix the 4 failed units, then gate 5 is closed by owner decision with residual defects. No round 8.

## Skeptic recheck of the r7 fixes (2026-12-20)

17 files rechecked: the 15 in the brief plus frontier/review.md and exams/exam-evidence-and-dead-claims.md (theorist_fix_r7 entries only). Opened for every changed sentence: arXiv API and OpenAlex for Kim; PMC7333631 full text for Katsagounos; OpenAlex and Crossref for Bail, Dutta (10.1145/3449164), Ruck, Howard, Chang, Mellers, Guess and the two other outside finds in the Bail record; the Special Counsel Volume I PDF; the Senate Volume 2 PDF; the Velez arXiv PDF (footnote 9, Appendix H, Table A2); the Pew 2024 report page. A 7-word copied-run check (rebuilt OpenAlex abstracts or full text, lower-case letter-and-digit tokens, quoted spans exempt) and a strict duplicate-key YAML load were run on all 17.

Rule applied: a file the skeptic edited stays draft with a skeptic_fix_r7 block and needs a second key from another agent. A passing file that links a draft source note is held at draft with a recheck_r7 block saying what it waits for.

| file | verdict | status now | reason |
|---|---|---|---|
| kim-2025-correlated-llm-errors | pass | verified | Rewording holds; no 6-word run with the abstract. |
| chang-2016-forecasting-training | pass | verified | Katsagounos sentence matches the full text. |
| mellers-2014-forecasting-tournament | pass | verified | Same. |
| ruck-2019-ira-twitter-polls | pass | verified | Scoped nulls and the Dutta outside find match the abstracts. |
| howard-2018-ira-polarization-report | pass | verified | Every finding matches the abstract. |
| ssci-2019-russian-social-media | pass | verified | Every number at pp. 3-8. |
| katsagounos-2021-superforecasting-reality-check | minor | draft, librarian key | "Only result favouring group B" ignored Fig. 4 and the bin counts; now "only tested result" plus one sentence on Fig. 4. The equal split was at section 4.3, not section 3. |
| bail-2020-ira-twitter-attitudes | minor | draft, librarian key | "as the abstract states them" became "as read from the abstract". |
| mueller-2019-russian-interference-report | minor | draft, librarian key | "29 million people directly": "directly" is not on p. 26. |
| forecasting-and-calibration (card) | minor | draft, theorist key | "The one result" became "the one tested result"; a 7-token run with the Chang abstract was reworded. Also waits for katsagounos. |
| hypothesis-science-trust-fall-is-partisan | minor | draft, theorist key | The corrected clause holds against the Pew page. Two twins in the same file still said Democrats "returned" or were "back"; aligned to "similar to before the pandemic". |
| hypothesis-hostility-edge-from-ranking | fail | draft, theorist key | "Point different ways" set the Twitter share against the Facebook amount. On amount, Twitter (19 against 15 a month) and Facebook agree, as the second_key_r7 item itself says. Item 2's "do not agree" was narrowed to the share. Grade unchanged. |
| ira-troll-farm-2016 (case, procedure 2) | fail | draft, analyst key | Rival 2 said both library studies measure "attitudes and vote"; Bail had no vote measure and covered online behaviour. Also fixed: Rival 1 "served posts directly" (p. 26 says reached), and two 7-word runs with p. 174 in the indictment bullet. Also waits for bail-2020 and mueller-2019. |
| frontier-generative-ai-and-synthetic-crowds | pass | draft, held | Waits for bail-2020 and mueller-2019. |
| frontier-collective-intelligence-and-forecasting | pass | draft, held | Waits for katsagounos-2021. |
| frontier/review.md | pass | draft, held | Waits for bail-2020, katsagounos-2021 and mueller-2019. |
| exams/exam-evidence-and-dead-claims | pass | draft, held | Waits for katsagounos-2021. |

Order to close: (1) the librarian countersigns skeptic_fix_r7 in katsagounos-2021, bail-2020 and mueller-2019; (2) the theorist countersigns the card, science-trust and hostility files, and the analyst the case; (3) the four held files and the card and case can then go to verified with no new check unless the source text changes; (4) the librarian countersigns the two ledger claims as planned.

Out-of-unit findings, not edited:
- library/frontier-2020s/tyson-2024-trust-scientists-policymaking.md, Thesis and What it changes: "Democrats are back near pre-pandemic levels" and "returned to pre-pandemic levels" imply a dip the Pew page does not report (the page says "similar to levels seen prior to the pandemic"). Librarian.
- ledger/claims/forecasting-skill-is-real-and-trainable.md, grade_effect: "whose only positive result is distribution-level" has the same nuance as the katsagounos fix. The only significant result is distribution-level; Fig. 4 is descriptive. Librarian to weigh when countersigning.
- ledger/changelog.md row 22 (2026-12-13) keeps the old Katsagounos reason as a dated record. No change is needed if the ledger note_on_grade_history stays.

validate: 0 errors after build_index.

## Skeptic final pass, gate 5 round 7 (2026-12-20)

Opened: PMC7333631 full text (Katsagounos, section 4.3 Fig. 4 and Fig. 5); the Pew 2024 page text and its two charts (overall, and by party, PS_2024.11.14_trust-in-science_00-01.png and _00-04.png); arXiv 2008.01273v2 PDF (Dutta, sections Data Collection and Method); OpenAlex abstracts for Chang 2016 (10.1017/s1930297500004599) and Monsted 2017 (10.1371/journal.pone.0184148).

| file | verdict | status now | note |
|---|---|---|---|
| frontier/frontier-generative-ai-and-synthetic-crowds | pass | verified | Hold released; bail-2020 and mueller-2019 second-key lines do not touch what it cites. |
| frontier/frontier-collective-intelligence-and-forecasting | pass | verified | Hold released; cites Katsagounos for persistence only. |
| exams/exam-evidence-and-dead-claims | minor (skeptic substance edit) | draft, theorist key | Q99 "Only tests on the whole score distribution favoured the trained arm" aligned to "only tested result" plus the untested Fig. 4 median. skeptic_fix_r7 added. |
| frontier/review.md | not signed | draft | Row at line 811 shows hypothesis-science-trust-fall-is-partisan as verified (file is draft). Lines 671 and 824: Dutta "no comparison group described", not scoped to the abstract. Theorist. |
| library/frontier-2020s/tyson-2024-trust-scientists-policymaking | pass | verified | librarian_fix_r7 holds. Request: add the party great-deal series from the chart. |
| frontier/hypothesis-science-trust-fall-is-partisan | fail | draft | theorist_fix_r7 says the report has no Republican or pre-pandemic strong-trust figure. The party chart on the same page has both: Republicans 27% (Jan 2019) to 12% (Oct 2024), Democrats 43% to 40%. "On strong trust it is open" is wrong; the US fits on both measures. Route: librarian extends tyson-2024, then theorist rewrites the four lines. Grade unchanged. |
| ledger/claims/forecasting-skill-is-real-and-trainable | edits applied | draft, librarian key | grade_effect and half two aligned to "only tested result" plus Fig. 4; Chang 7-token run reworded ("gave Brier scores 6 to 11% better than control"). No grade change. |
| ledger/claims/troll-farms-shift-opinion | edits applied | draft, librarian key | Monsted "hashtag" replaced. Dutta full-text design added: 12-month windows, random baseline of 8,023 uncontacted users, KS tests, no randomization. No grade change. |

No changelog row: no grade changed.

Dutta "no comparison group" statements not scoped to the abstract (not edited):
- frontier/review.md:671 "with no comparison group described"
- frontier/review.md:824 "with no comparison group described"
- frontier/review.md:475 and :487 (theorist_fix_r7 change records) "no comparison group described"
- frontier/frontier-generative-ai-and-synthetic-crowds.md:236 (change record) "before-and-after behaviour change in contacted users only, no comparison group described"
- library/bench/ruck-2019-ira-twitter-polls.md:48 (change record) "no comparison group described"
Borderline, scoped only by the clause "abstract opened at OpenAlex" earlier in the sentence: frontier/frontier-generative-ai-and-synthetic-crowds.md:310 "It has no comparison group described".
Scoped to the abstract (fine as worded): bail-2020 :86, :105, :145; ruck-2019 :82; ira-troll-farm-2016 :79, :186 (but :186 infers the election calendar could produce the pattern; the full-text baseline of random users active 2014 to 2016 bears on that inference).

build_index: 136 cards, 1187 sources, 80 claims, 40 cases. validate: 0 errors, 0 warnings. Strict duplicate-key YAML load: 0 failures on all files with frontmatter (10 README files have none).

## Skeptic recheck r7b, final four drafts (2026-12-20)

Opened: the Pew 2024 page (200, 476,624 bytes; party and education sections, every use of "significant") and its party chart PS_2024.11.14_trust-in-science_00-04.png (200, 1280 x 920), viewed as an image; arXiv 2008.01273v2 PDF (200, 5,933,487 bytes), converted to text, Data Collection, Method, Results (User Behavior; Random Twitter User Baseline) and Discussion read; OpenAlex record for 10.1145/3449164 (abstract, not retracted). Checks on all four files: 7-word copied-run check of the body against the Pew text, the Dutta full text and the Dutta abstract (no run in any changed line; tyson's four runs are the old accepted ones); strict duplicate-key YAML load (0 failures, here and repo-wide); every link resolves; every cited source note is verified.

| file | verdict | status now | note |
|---|---|---|---|
| library/frontier-2020s/tyson-2024-trust-scientists-policymaking | pass | verified | All 14 chart values match (Rep 27, 27, 22, 13, 15, 11, 12; Dem 43, 52, 55, 43, 41, 37, 40); education 51 against 34 and 15 against 11 in the page text; the only significance statement on the page is the Democratic gap to the 2020 peak. Thesis and What it changes agree. recheck_r7b added. |
| frontier/hypothesis-science-trust-fall-is-partisan | minor (skeptic substance edit) | draft, theorist key | All figures in the four US lines match. Grade hypothesis stands; the test as posed is not even partly done (agreed). Two edits, skeptic_fix_r7b: (1) What would count against it: "not a fall below the pre-pandemic level" contradicted 43% to 40%; now "most of that drop is a return from an early-pandemic peak ...; only the last 3 points take it below the pre-pandemic level". (2) Current grade: "the US is one country, outside those data" read as the US being outside the Wellcome data, which the library cannot support; now "the Pew series covers one country, comes from a different survey, and is one evidence family". |
| frontier/review.md | minor (skeptic substance edit) | draft, theorist key | Line 755 strong-trust figures hold. Row 839 (now 866) reads draft, which matches the file; all 24 hypothesis-table status cells match their files. Dutta lines 699 and 852: the KS baseline test is over calendar spans (January 2009 to December 2016, and 2014 to 2016; Results, Random Twitter User Baseline), not "12 months either side of first contact"; the significance tests on the change use six months each side (Results, User Behavior); the change is tested within contacted users only, so the baseline is no control for it. Both lines rewritten to say so; Dutta stays an outside find, not support. skeptic_fix_r7b added. |
| frontier/frontier-generative-ai-and-synthetic-crowds | minor (skeptic substance edit) | draft, theorist key | Line 326 had the same KS-window error and "has one" framing; same fix as review.md. skeptic_fix_r7b added. |

Order to close: the theorist countersigns skeptic_fix_r7b in the three frontier files (no new check needed unless the text changes again); then hypothesis-science-trust-fall-is-partisan goes to verified, and review.md row 866 must change from draft to verified in the same step.

Out-of-unit finding, not edited: ledger/claims/troll-farms-shift-opinion.md, Why this grade, says Dutta "compares contacted users with a random baseline ... So it has a comparison group, but no group was randomized." True as far as it goes, but the baseline compares levels over 2009 to 2016 and 2014 to 2016, not the change after contact, which is tested within users on six months each side. The skeptic wrote this claim, so the change and its countersign go through the librarian. No grade effect (contested stands).

No changelog row: no grade changed.

build_index: 136 cards, 1187 sources, 80 claims, 40 cases. validate: 0 errors, 0 warnings.

### Addendum: ledger claim troll-farms-shift-opinion (coordinator request, 2026-12-20)

Edited by the skeptic (owner) in ledger_edit_r7b; status verified to draft, reviewer_agent cleared; librarian countersign needed. Grade contested, unchanged; no changelog row. Why this grade, Dutta outside find: "sets a 12-month window ... compares contacted users with a random baseline of 8,023 ... So it has a comparison group, but no group was randomized" became: the change after contact is tested within contacted users only, six months each side; the 8,023-user baseline, snowball-sampled from four randomly found seeds, is compared on levels over January 2009 to December 2016 and 2014 to 2016 by KS tests; so it is no control for the change, and nothing was randomized. ledger_edit_r7, its note_on_skeptic_fix_r7 and countersign_r7 kept as dated records; ledger_edit_r7b says which point they get wrong. Copied-run check (Dutta full text and abstract): no 7-word run. Strict YAML: no duplicate keys. Links: 7 resolve, all verified.

Verified files that link this claim (case ira-troll-farm-2016, bail-2020, synthetic-consensus card, mind/07 and 08, the synthetic-consensus playbook, methods/computational-social-science, three exams) were grepped for Dutta: the case and bail-2020 describe Dutta from the abstract only (within-user before-and-after, no comparison group described), which agrees with the corrected reading. No change needed.

build_index: 136 cards, 1187 sources, 80 claims, 40 cases. validate: 0 errors, 0 warnings.
