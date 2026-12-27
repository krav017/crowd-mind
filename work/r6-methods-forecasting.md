# R6, methods/forecasting.md (modeler, owner part)

Date: 2026-12-27. One file in the task: `methods/forecasting.md`. Changed. Now `status: draft`, `reviewer_agent:` cleared, `last_checked: 2026-12-27`, one record `r6_p8`. Second key owed. BASE for linked files: 81371a7. Skeptic's diff base for this file: e38ced7 (38 insertions, 18 deletions).

## 1. Audit findings (work/redteam-r1-M1.md, unit 3)

| finding | result | written from |
|---|---|---|
| F1, section 1, training bullet omits the outside randomized test | **Applied, not with the auditor's wording.** The auditor's "The one outside randomized test" is stale. The library holds two: katsagounos-2021 and benjamin-2023 (section 5.5). The bullet now says two randomized tests from outside the first project are held and neither settles it, then gives each. | katsagounos-2021 note, Key findings (about 20 minutes, 1 superforecaster per arm, bands not significant, whole-distribution test only); benjamin-2023 note, Key findings, Training (about 30 minutes against reading popular articles, d = 0.56, no group sizes, no test statistic) and Replication and critique (shared authors); card forecasting-and-calibration and claim forecasting-skill-is-real-and-trainable as they stand today, which both say "two". |
| F2, frontmatter record `skeptic_recheck_p8`, run of words shared with the Grossmann abstract | **Applied.** The record now reads "on average the scientists' teams did not beat simple statistical models or the pooled forecasts of a general-public sample". Nothing else in that record changed. | grossmann-2023 note, Key findings (two bullets). |
| F3, section 1, Grossmann bullet omits the reproduction report (observation) | **Applied.** Two sentences: the rerun of the public code did not succeed in about 20 hours, the authors answer that it runs, the dispute is about code and does not test the finding. | martinovici-2026 note, Key findings and Replication and critique. |
| F4, section 8, "no replication" for Lorenz 2011 (observation) | **Applied.** Now: no direct replication was located; whether convergence harms accuracy is disputed, with the Farrell reply linked and a pointer to section 7. | lorenz-2011 note, Replication and critique; farrell-2011 note, Key findings. |
| Outside find, extremizing (Baron and colleagues 2014) | **Applied without weight.** See section 4 below. No note exists, so the paragraph is not regraded. | Abstract opened today at https://api.openalex.org/works/doi:10.1287/deca.2014.0293 (200, not retracted). |
| Observation: one linked note with `status: draft` | **Already done.** All 43 linked files are `status: verified` today; the validator prints 0 warnings. | script over every body link. |

## 2. Leads

`work/r6-leads.md` has no section for this file. `work/r6-o3-leads.md`, topic nonviolence and the twins block:

| lead | result |
|---|---|
| :96, campaign data offered as a source of counts without caution; list favours recorded successes; one re-analysis finds the lead not robust | **Applied.** The bullet now names the list (323 campaigns, 1900 to 2006), says no held note gives a rate for all 323, gives the one count held from inside it (29 of 50 and 23 of 84 in the 134-campaign sample), the Anisin recount (48% and 30%, coding disputed, not repeated), and the claim's ruling that its ratio is a count for a named sample and never a base rate. Written from the claim file as it stands today and the dworschak-2023 and anisin-2020 notes. |
| :100 and :101, a third caution, uneven recording of failures, now has a held source | **Applied.** New caution "Failures are recorded unevenly", from the dworschak-2023 note, Method step 2 (pp. 6 to 8) and Key findings (appendix A.3 source lists; the book's own stress test; reproduction; Model 8; Table A.3). The book team's stress test and the "stays significant without the participation covariate" half are both carried, so the caution is not one-sided. |
| r6-leads.md:8 (an exam lead, not mine) | Used as evidence against the auditor's "the one outside test": benjamin-2023 is the second. |

## 3. Linked files read against BASE 81371a7

All 32 links of the old body were run through `git diff --stat 81371a7`. Nineteen changed. Each diff was read.

| linked file | changed since BASE | effect on this file |
|---|---|---|
| card forecasting-and-calibration (contested) | yes | Claim no longer says credentials predict nothing; step 5 now says "no source here isolates that advice" and names the tournament training as the nearest test; two outside training tests. Section 1 brought to all three: new bullet "What did go with accuracy" (marked correlational), the line on sections 2 to 4 rewritten, training bullet as above. |
| claim forecasting-skill-is-real-and-trainable (contested) | yes | Same two training tests; Grossmann and the code rerun. Carried. |
| claim forecasting-accuracy-differences-persist (solid) | yes | karger-2025 and the Grossmann scope line added there. My solid bullet does not depend on them. No change. |
| claim nonviolent-campaigns-succeed-more-often (contested) | yes, 53 lines | Section 2 campaign bullet and cautions, see leads. |
| claim the-3-5-percent-rule (dead) | yes | Grade unchanged. My line is the grade only. No change. |
| note chenoweth-2020-future-nonviolent-resistance | yes | Group label and the Dworschak pointer. My "They drift" line now says it is an essay by the dataset's author with no figures in its abstract (note, Method). |
| claim exchange-after-first-estimates-helps (contested) | yes | "Rests on one study" still the claim's reading (Navajas alone). The claim now carries mercier-2022 as tested and not counted; one sentence added. |
| claim crowd-wisdom-needs-independence (contested) | yes | The claim now holds the Frey group-size limits, Stein 2023, Da 2020 and the tournament contrast. Section 7 brought up to it (see section 5 below). |
| note frey-2021-sequential-wisdom | yes | Group label only. Key findings re-read for the limits now in section 7 (lab 89.5% against 80.0%; groups of 15, 91.5% against 82.0%; groups of 100 not significant, harder questions only). |
| note mellers-2014-forecasting-tournament | yes | The note now records the team's 2012 first-year report: blind against seen-spread contrast, and pushing the pooled average away from 0.5. Both bear on section 7. Carried as "the note records", no weight. |
| note grossmann-2023-societal-change-forecasts | yes | Signature record only. |
| note martin-2016-limits-prediction | yes | Group label and deps line. "Under half of the variance" re-read; unchanged. |
| card wisdom-of-crowds (contested) | yes | Grade unchanged. Holds the same Da, Stein and tournament items now in section 7. |
| card heuristics-and-biases (contested) | yes | Grade unchanged; my line is a pointer. No change. |
| card informational-cascades (contested) | yes | No sentence of mine depends on a changed line. |
| claim social-influence-makes-hits-unpredictable (contested) | yes | Grade unchanged. No change. |
| claim war-of-the-worlds-mass-panic (dead), card le-bon-group-mind (dead), card panic-myth (contested) | yes | Grades unchanged. My lines are grade words and a pointer. No change. |
| 13 others (brier-1950, chang-2016, cheng-2014, feliciani-2023, hauenstein-2024, himmelstein-2021, hsieh-2009, lorenz-2011, mandel-2014, moore-2008, yang-2024, 05-forecasting-protocol, write-a-forecast) | no | Notes re-read where a number of mine rests on them: 0.29 to 0.41 and 0.49 to 0.66; 6 to 11%; first 2 years (Hauenstein, Method); 1,514; 246 + 47 = 293; 144 people. |

Grade labels: `python3 tools/validate.py | grep -i labelled` prints nothing. Read by eye as well: contested, solid, contested, contested, dead, contested, contested, contested, contested, dead, dead all equal today's grades. `ledger/changelog.md` has one row dated 2026-12-27 (mental-effort-lowers-later-self-control, new); this file does not link it.

Four places of the carry-back brief: `python3 tools/carryback.py --unit forecasting --min-score 3` (16 candidates; carried: katsagounos, martinovici, dworschak, stein, farrell; read and not needed here: becker-2019, becker-2017, gurcay-2015, kontalexi-2026, markou-2025, van-de-rijt-2019, tetlock-2015, crabtree-2026, chenoweth-2026; edelmann and anisin added to section 2); Replication and critique of all 16 notes cited at BASE; siblings read: the card, both forecasting claims, `frontier-collective-intelligence-and-forecasting`, `hypothesis-blind-first-forecast-gain`, `mind/05-forecasting-protocol`, `write-a-forecast`.

## 4. Absence and thinness lines, each tried

| line (old) | tried | result |
|---|---|---|
| "The card states that no source in the library tests it directly" (section 1) | Card, Mechanism step 5, today | **Rewritten.** The card now says no source isolates the advice and names the tournament training as the nearest test. |
| "No source in the library measures how much decomposition helps" (section 3) | grep of `library/`, `map/`, `ledger/claims/`, `cases/`, `frontier/` for decompos, Fermi, sub-question | **Kept, scoped, with its search.** No note. One outside find sits in a review record of the collective-intelligence theme file: Barrera-Lemarchand and colleagues 2026. Abstract opened today at https://api.openalex.org/works/doi:10.1038/s41467-026-76365-y (200). Named without weight, with the limit that it studied group estimates of quantities, not dated forecasts. |
| "Only the record of that paper was opened" (section 5, Brier 1950) | brier-1950 note, Method | **Kept.** True today. |
| "Small-group discussion rests on one study" (section 7) | claim exchange-after-first-estimates-helps; mercier-2022 note | **Kept and extended.** The claim still says Navajas alone; the large-room study is named as tested and not counted. |
| "No verified source note in the library describes or tests extremizing. The tournament notes mention statistical aggregation and give no detail." (section 7) | grep of the five folders for extremiz, away from 0.5, transform, recalibrat | **Rewritten. The second sentence had become false.** The mellers-2014 note now records the team's 2012 report: pushing the pooled average away from 0.5 gave the lowest error. The paragraph now says no note has extremizing as its subject, gives that record and the Baron 2014 outside find (both the first tournament's own team, no weight), and points to the Mandel recalibration result as a nearby held finding on single forecasts. |
| "One experiment, 144 people, no replication" (section 8) | lorenz-2011 note, Replication and critique | **Rewritten** (F4). |
| "In frey-2021, majorities were wrong more often ..." (section 7, unhedged) | frey-2021 note, Tables 1 and 2 | **Narrowed** to the lab and groups of 15; groups of 100 not significant. |
| "No held note gives a success rate for all 323" (new line) | grep of `library/` for 323 with campaign; stephan-2008 and chenoweth-2011 notes, Key findings | Holds. The claim file says the same. |
| "No test by an outside team is held" (new line, extremizing) | same grep as above | Holds as scoped to the library. |

## 5. Other changes, with source

- Section 2, crowd accidents: a fourth list added, edelmann-2026 (67 fatal stadium crushes, 1979 to 2025; note, Method). New caution "A list of accidents has a floor and no denominator": Feliciani floor (a death or ten injured; note, Method and Replication and critique), stadium list fatal only (note, Replication and critique), press counts miss small, old and remote events (Feliciani and Hsieh notes).
- Section 5: scale caution. The benjamin-2023 note, Method, records a Brier variant from 0 to 2; the 0.25 line holds only for the 0 to 1 form.
- Section 7, new bullet on blind first forecasts, linked to `hypothesis-blind-first-forecast-gain`. Two randomized contrasts on real forecasts with opposite signs: da-2020 (62 of 103 releases; blind users still saw the Wall Street consensus) and the tournament's first year (seen-spread group ahead; plain mean about 0.29 against 0.32 by figure reading, no test; blind group ahead under one of five pooling rules; no note, no weight; recorded in the mellers-2014 note). The guide keeps the private first number and says why. Stein 2023 added to the Frey bullet (64.0% to 68.5%; harm when the flattered side rated first).
- Section 7, Mellers bullet: "no effect sizes in the abstract" and the pointer to the reanalysis.
- Section 9 (methods check): commands added and matched to `python3 tools/score_forecasts.py --help`; the report's score split (shown from 10 resolved forecasts, `MIN_FOR_MURPHY = 10`) named; state of the log from `--check` today: 12 logged, 12 open, 0 resolved; first resolve date 2027-06-30. Seven columns, ten bins and 0.25 re-read in the tool; unchanged. Worked example recomputed: 0.94 / 3 = 0.3133.
- The proposed test for extremizing was not runnable on the log as it stands (12 rows, 12 different statements, one forecast each). It now says what the log must hold first.

## 6. Declined

- The auditor's exact wording for F1 ("The one outside randomized test ..."): not used. benjamin-2023 is a second outside randomized test (note, section 5.5; card and claim both say two).
- Regrading extremizing: not done. No source note exists (librarian request from round 1 is still open), and the only two records are the first tournament team's own. The word "hypothesis" stays.
- Carrying the benjamin-2023 backcast (about 97% of the hybrid lead recovered by the human-aggregation rule) as support for "weighting helps": drafted, then removed. The rule also uses recency and recalibration and was applied to a larger pool, so it does not isolate weighting.

## 7. Outside finds (no note, no weight)

- Baron, Mellers, Tetlock, Stone and Ungar 2014, Decision Analysis, doi 10.1287/deca.2014.0293. Extremizing. Abstract opened today.
- Barrera-Lemarchand and colleagues 2026, Nature Communications, doi 10.1038/s41467-026-76365-y. Problem decomposition in chat-room groups. Abstract opened today. Shares its senior author with navajas-2018.
- Ungar and colleagues 2012 (AAAI FS-12-06): not opened by me; used only as the mellers-2014 note records it.

## 8. Twins for other owners

- `mind/05-forecasting-protocol.md:49`: "Credentials alone do not predict who scores well, per the card." The card's Claim no longer says that flatly; it adds that narrow domain expertise, seniority and tested ability each went with better forecasts in at least one study (correlational).
- `mind/05-forecasting-protocol.md:78`: the reason for step 10 lacks the two randomized contrasts on real forecasts, which point opposite ways (da-2020, blind consensus better in 62 of 103 releases; the tournament's first-year report, seen-spread group better, recorded in the mellers-2014 note, no weight). The hypothesis file `hypothesis-blind-first-forecast-gain` holds both.
- `mind/playbooks/write-a-forecast.md:46`: same point for step 7.
- `exams/exam-predict-and-forecast.md:125`: "Do not extremize: [[forecasting]] grades that step a hypothesis" still agrees with the guide. No change needed; the guide now also gives two same-team records.
- `ledger/claims/nonviolent-campaigns-succeed-more-often.md`, last paragraph: its grep line over `methods` stays true. The guide gives the 134-campaign counts and names "the success ratio it grades" without the words the grep looks for.
- Dependents lines that do not yet list the methods guide: `library/frontier-2020s/katsagounos-2021-superforecasting-reality-check.md:124`, `benjamin-2023-hybrid-forecasting.md:72`, `dworschak-2023-civil-resistance-streetlight.md:82`, `da-2020-harnessing-wisdom-crowds.md:65`, `stein-2023-realtime-user-ratings.md:72`, `mercier-2022-discussion-crowds-wiser.md:56`; topic-only lines at `martinovici-2026-forecasting-collaborative-reproduction.md:61`, `anisin-2020-debunking-nonviolent-myths.md:64`, `edelmann-2026-stadium-crushes.md:108`, `library/bench/farrell-2011-social-influence-letter.md:46`.

## 9. Unsettled, for the skeptic

1. The grade word for extremizing. It has no card and no claim. The guide keeps "hypothesis" because no held note tests it. Two same-team records now say it was tried and helped. If the skeptic reads "hypothesis" as "not yet tested", the honest alternative is "ungraded here: one team's tests, no note". An exam answer (`exams/exam-predict-and-forecast.md:125`) repeats the word.
2. "A recorded success rate for nonviolent campaigns is more likely too high than too low" is my inference from the Dworschak argument (failed nonviolent campaigns are the likeliest to be missing). The sentence is marked as an argument about the list, and the note names no overlooked campaign.
3. The Barrera-Lemarchand abstract prints N = 500, 240 and 160 for its three studies and 1,140 deliberations in all. The units do not add up from the abstract alone. The guide quotes "N = 240 as the abstract prints it".

## 10. Checks run

```
python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"
validate: 0 error(s), 0 warning(s)
python3 tools/wording_check.py --offline --cross --paths methods/forecasting.md
cross-source mode: files scanned 1; source texts in the index 21; files with prose hits 0; prose hits 0; long quotes 0
python3 tools/score_forecasts.py --check
score_forecasts --check: 0 errors. 12 logged, 12 open, 0 resolved, 0 overdue, 0 resolved without a stored score.
python3 -m pytest simulations -q
85 passed
```

The two outside abstracts are not in the wording index. Both were compared with the new sentences by eye: no run of 7 or more shared words. `tools/build_index.py` was not run. No git command that writes was run.

## Second pass

Date: 2026-12-27. After the skeptic's fail. Three places in `methods/forecasting.md`, nothing else in the body. The file stays `status: draft`, `reviewer_agent:` empty, `last_checked: 2026-12-27`. The existing `r6_p8` record got one more field, `second_pass`; the key appears once.

| correction | result | checked by me against |
|---|---|---|
| C1, section 2, caution "Failures are recorded unevenly" (line 106) | **Applied as given.** The two sentences now say the author codes no overlooked campaign in his own tests, then carry the one outside count of real ones (13 South American campaigns missing, 11 nonviolent, 3 of the 11 successful), linked to lehoucq-2016-does-nonviolence-work, marked as held second-hand through the Dworschak note, p. 7, essay not read. The answer of the book's first author follows (some cases left out; inclusion rules may have differed; letter not held). The rest of the bullet is untouched. | dworschak-2023 note, Key findings, the Lehoucq bullet (p. 7) and Limits ("no real overlooked campaign is identified or coded"); lehoucq-2016 note, Key findings last bullet and Replication and critique (`verified: true`, `status: verified`); claim nonviolent-campaigns-succeed-more-often, Lehoucq bullet and "Added cases" bullet. 13, 11 and 3 agree in all three files. |
| C2, section 7, extremizing, first bullet (line 188) | **Applied, with one word changed.** The correction read "from its Figure 3", where "its" pointed at the note. The line now reads "from the report's Figure 3". Numbers as given: about 0.26 (saw the spread) and 0.24 (blind) with the average pushed away from 0.5, against plain means of about 0.29 and 0.32. | mellers-2014 note, Key findings, "Pooled forecasts of the same two groups" (Figure 3, p. 41, by eye, no test printed). "Prints no number and no test": report opened by me today (https://cdn.aaai.org/ocs/5570/5570-23868-1-PB.pdf, HTTP 200, 454,593 bytes, 6 pages, converted to text): the passages on the transformation at p. 39 and p. 42 carry no figure and no test. I did not render Figure 3; the four bar heights rest on the note. The new line agrees with the blind-first bullet earlier in section 7 (blind group ahead under one of five pooling rules: that rule is the transformation). |
| C3, section 1, closing paragraph (line 87) | **Applied as given.** The line now names the three pieces of advice the card says no source isolates and says the card does not cover decomposition. | card forecasting-and-calibration, Mechanism step 5; grep of the card for decompos: no hit. Section 3 of the guide carries its own dated search line. |

Why the first pass missed C1: the carry-back run was made before the Anisin and Dworschak links were added. Run again today on the file as it stands, `tools/carryback.py --unit forecasting --min-score 3` gives 12 candidates, three of them absent from both lists in section 3 above:

- lehoucq-2016-does-nonviolence-work (score 4): now carried (C1).
- onken-2021-criticisms-civil-resistance (score 5): read; not linked. The guide's Anisin sentence already says his coding is disputed and has not been repeated by others. Not edited, since it is outside the three places. Advisory for the skeptic: a link to the Onken note after "disputed" would name the dispute.
- chenoweth-2011-why-civil-resistance-works (score 3): the book itself. The guide refers to it as "the source book" and takes its numbers from the Dworschak note and the claim. Not needed.

Twins for other owners, from this pass:

- `library/bench/lehoucq-2016-does-nonviolence-work.md`, "Cards that depend on it": the grep line covers `methods` and does not list the guide. The guide cites the note as of this pass.

Checks run after the edit:

```
python3 tools/wording_check.py --offline --cross --paths methods/forecasting.md
cross-source mode: files scanned 1; source texts in the index 21; files with prose hits 0; prose hits 0; long quotes 0
python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"
validate: 0 error(s), 0 warning(s)
python3 -m pytest simulations -q
85 passed
```

The three new passages were also compared with the text of the 2012 report by script: no shared run of 7 words. `tools/build_index.py` was not run. No git command that writes was run. Scratch files sit outside the repo.
