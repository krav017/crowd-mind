# R6, mind part A: `00-identity`, `01-reasoning-protocol`, `02-diagnostic-questions` (theorist, owner)

Date: 2026-12-27. BASE for linked files: 81371a7. Synthesis read as signed today (`skeptic_r6_p8`, verdict minor). Git read-only. `tools/build_index.py` not run.

Result: 2 files changed (`00-identity`, `02-diagnostic-questions`), 1 unchanged (`01-reasoning-protocol`). No grade label changed. No number added.

## Method, all three files

- Every `[[link]]` in the three bodies resolved to its file (216 links, 145 distinct linked files changed since BASE). Grade and status read from each file today: all `verified`; 0 label mismatches (`python3 tools/validate.py`: 0 errors, 0 warnings, no "labelled" line).
- `ledger/changelog.md`, rows dated 2026-12-27: one, the new claim `mental-effort-lowers-later-self-control` (contested), split from `ego-depletion` (dead). No existing grade moved.
- For all 145 changed linked files the Claim section (cards) or `claim:` line (ledger claims) was compared with BASE. 14 card claims were reworded: crowd-crush, wisdom-of-crowds, forecasting-and-calibration, engagement-ranking, agenda-setting, propaganda, digital-emotion-contagion, collective-effervescence, misinformation-spread, prestige-bias, finfluencers, short-squeezes, engaged-followership, analyst-herding. No ledger claim line changed. None of the rewordings contradicts a sentence in these three files (each is a "Detects" link or a grade-only mention, except crowd-crush and engagement-ranking, whose sentences here still agree: "more than from flight"; "small or undetected in the card").
- Body diffs read in full for the files a sentence here leans on: the 7 solid claims; `exchange-after-first-estimates-helps`, `loss-aversion`, `time-ordered-feed-leaves-affective-polarization-unchanged`, `complex-contagion`, `rational-herding-and-fragile-cascades`, `indiscriminate-policing-escalates-crowd-conflict`, `mass-panic-in-disasters-is-rare`; cards `forced-selling`, `simple-versus-complex-contagion`, `preference-falsification`, `reputational-herding`, `collective-fear`, `mcphail-critique`, `normative-conformity`, `reflexivity`, `informational-conformity`. For the remaining linked files (Detects lists and grade-only mentions) the check was the claim sentence and the grade, since no sentence here states more than that.
- `cases/README.md` is unchanged since BASE; procedure 2, rules 1 to 5, re-read.
- `tools/carryback.py --unit <slug> --min-score 3` for all three; `tools/absence_check.py` whole-repo report filtered to the three files; `tools/wording_check.py --offline --cross --paths` on the three: 0 prose hits, 0 long quotes.

## `mind/00-identity.md`: changed

Audit findings: none (not in the M1 sample).

Leads:
- `work/r6-o3-leads.md:71` (line 99, the "weaker than their fame" list, engagement-ranking and the audits): read, no change. Already settled by the lead.
- `work/o3-impact-nonviolence.md:231` (line 107, `the-3-5-percent-rule` dead): grade stands, no change.

Changes:
1. Working positions, exchange of estimates. "Small-group discussion rests on one study" is the claim's own line ("rests on Navajas 2018 alone") and stays. The claim and the library also hold a second team's discussion study, and `methods/forecasting.md:178` carries it since today. Added from the note `mercier-2022-discussion-crowds-wiser` (verified: true; Key findings: error of the group mean fell in all six groups on one numeric question, and on the other two groups improved and two got worse) and the claim file ("It is not counted as support"). No figure added.
2. What is dead. The list held 10 of the 14 dead ledger claims (9 here, plus `mass-persuasion-is-easy` under Working positions). Unified-model section 4 tables all 14. Added the other four: `the-8-second-attention-span`, `behavioural-priming`, `ego-depletion`, `power-posing`, with today's split of the behavioural half into `mental-effort-lowers-later-self-control` (contested), worded from the two claim files. After the change the file links every dead claim and every solid claim and card (checked by loop over `grade: dead` and `grade: solid`).

Nine checks of `work/brief-mind-final.md`:
1. Grades: 12 solid links are exactly the 7 solid claims and 5 solid cards; all other labels match. Pass.
2. Synthesis: identification bullet, forced-selling habit, the lab-only caveat on solid claims, the time-ordered feed item and the dead list agree with sections 1, 4, 6 and 9. The dead list was shorter than section 4: fixed (change 2). Pointer present.
3. Procedure 2: not stated here.
4. Frontier: only `synthetic-consensus` (hypothesis) and the feed item; both match `frontier/review.md` section 8 as the synthesis gives it.
5. Absence and thinness lines: see below.
6. Forecasting: Values item 6 implies no scored record (`forecasts/log.csv`: 12 rows, 0 resolved per `tools/stats.py`).
7. Tools: not a playbook; nothing to add.
8. Rules: no trade instruction; refusals list intact; wording check clean.
9. Numbers touched: none. Numbers in sentences near the change (1.955, 1.31, near 1) re-read in the claim `loss-aversion` as it stands: 1.955 and 1.31 in "For the direction"; about 1.07 for equal-sized, unordered items.

Absence and thinness lines tried:
- "small-group discussion rests on one study": claim file says the same; library grep for discussion finds `navajas-2018-debates`, `mercier-2022-discussion-crowds-wiser` (large rooms) and `burdea-2025-communication-voting-truth` (groups of five, true-or-false votes; the claim says it does not fill the gap). Kept, with the Mercier study now carried.
- "two errata to the Meta paper are unread": claim file today, "the check stays open". Kept.
- "in two US experiments": claim file, searched line of 2026-12-20: the two supporting notes are the only held ones that randomise a platform's own ranked feed against a time-ordered one and measure the user's own affective polarization. Kept.
- "only the group-mind strand is dead": the `what-died-and-why` Claim, unchanged. Kept.
- "nearly every model card is `contested`": of 136 cards, 124 contested, 5 solid, 3 dead, 4 hypothesis (grep of `grade:` today); holds.

## `mind/01-reasoning-protocol.md`: unchanged (status verified kept)

Audit: M1 passed it ("every grade label, card sentence and procedure 2 line matches its target"). M1's one observation is about `cases/README.md`, not this file (see twins).

Leads: none in either leads file.

What was checked today:
- 21 links; all labels equal today's grades (mcphail-critique, informational-conformity, informational-cascades, reflexivity, collective-fear, normative-conformity contested; the two lab claims solid; the two broad claims contested).
- Diffs since BASE read for collective-fear, mcphail-critique, normative-conformity, reflexivity, informational-conformity, the Asch and lab-cascade claims, the conformity and mass-panic claims. The four sentences that state card content still hold: McPhail ("described and counted before it is explained" is in the Claim, unchanged); collective-fear ("protective action, not wild flight", Claim unchanged); the Asch claim solid with its card and broad claim contested; the panic-is-rare claim contested.
- Step 6 instructions against the files: `INDEX.md` lists each card with its grade; `ledger/LEDGER.md` rows carry grade, supporting and opposing counts; claim files hold "Why this grade", "What would change the grade" and `grade_history`.
- Step 3: the eight features equal those of `03-mechanism-selector` as it stands.
- Synthesis section 5 compresses these seven steps and agrees with them (two standing rivals; a contested card with a confirmed trace outranks a solid one with none). Pointer present. What each grade permits agrees with the synthesis opening ("usable only with a confirmed trace").
- Procedure 2 bullet against `cases/README.md` rules 1 to 5: matches.
- Absence lines: none about the world; the illustration is invented and says so.
- Numbers: none.

## `mind/02-diagnostic-questions.md`: changed

Audit findings: none (not in the M1 sample).

Leads:
- `work/r6-o3-leads.md:33` and `:119` (question 16, "who do respondents think is asking?", low priority): applied, as the sixth diagnostic question of the `preference-falsification` card has it. No study result is stated here; `03-mechanism-selector` row 125 carries the study and its null.
- `work/r6-o3-leads.md:71` (line 60, question 22): read, no change; the card's Claim still says "small or undetected".

Changes:
1. Question 13. "Identification goes with taking part is solid" was wider than the claim. Now worded as the claim line and unified-model section 1 item 10: intend, and report, taking part; solid for intentions and self-reports. Source: claim file, Limits ("Outcomes are mostly intentions and self-reports").
2. Question 16. "A gap points to a hidden majority" is the over-reading the `preference-falsification` card names under How it fails ("assuming a silent majority agrees with you"). Now: hidden views, a count needed, usual size disputed (card Claim), plus the survey-sponsor question (lead above).
3. Question 20. "Several points to reinforcement" stood without the held counter-evidence that the card (Boundary conditions; Best counter-evidence, new since BASE for the exercise study), the claim `complex-contagion` and unified-model link 5 carry. Added from the notes `ugander-2012-structural-diversity` and `aral-2017-exercise-contagion` (both verified: true, Key findings): separate clusters predicted joining or influence, the plain count did not once clusters were held fixed; neither randomised the number of sources; the second calls its evidence mixed. No figure added.
4. Question 26. "High cost demands reinforcement" stated a contested claim flat. Now "is said to", with the grade and the link to `complex-contagion`, as unified-model section 1 item 6 words it.
5. Question 34. The `forced-selling` card changed "untested in this library" to "holds no direct data test" and added the two nearest held sources (Best counter-evidence, searched line dated 2026-12-27). The sentence here now follows it.

Nine checks:
1. Grades: the 13 links that are not contested are each marked in the text (7 solid, 5 dead, 1 hypothesis); every unmarked link is contested today, as the opening line says. Pass.
2. Synthesis: questions 13, 20, 26 and 34 were wider or flatter than sections 1, 2 (link 5) and 6: fixed. Question 22 equals the link 7 claim line. Question 15 is hedged ("can unite") and labelled contested, as section 1 item 11.
3. Procedure 2: the How to use bullet matches rules 2 to 5.
4. Frontier: question 24 (`synthetic-consensus`, hypothesis) and question 22 only; both match.
5. Absence lines: see below.
6. Forecasting: nothing implies a record.
7. Tools: not a playbook.
8. Rules: section F still opens with "None is an instruction to trade"; wording check clean.
9. Numbers: none in the file.

Absence and thinness lines tried:
- Question 34, "this library holds no data study" of leveraged holders facing margin calls. Grep of `library/`, `map/`, `ledger/claims/`, `cases/`, `frontier/` for margin call, fire sale, deleveraging, forced liquidation, forced sale, forced selling, liquidation: 18 library notes, 7 market cases, 1 frontier file, 10 cards. The hits in the notes added since the last check (`kelly-2025-rushing-to-judgment`, `cipriani-2024-tracing-bank-runs`, `fed-oig-2023-svb-material-loss-review`) are about a bank's voluntary liquidation. None measures a price effect of margin calls on leveraged holders. `wardlaw-2020-flow-pressure` (Replication and critique) says it does not test that case; `welch-2022-robinhood-crowd` reports no wave of margin calls; the two nearest are `brown-2022-crowded-trades` (abstract only, sales not observed) and the January 2021 clearing deposit demand (a stop on purchases). `absence_check.py` lists the line with Wardlaw as top candidate, which agrees with it. Kept, in the card's wording.
- Question 22, "small or undetected in the card": card Claim today. Kept.
- Question 6, "contested, not settled": claim file. Kept.

## Declined

- `work/r6-o3-leads.md:71`, lines 00:99 and 02:60: no change, as the lead itself concludes.
- M1 observation on `cases/README.md` "Current count: 41": not a defect of `01-reasoning-protocol`, which states no case count. Passed on below.
- Question 29 ("Relative judgment rewards staying with the herd"): the `reputational-herding` card's boundary line that incentives can run the other way was already there at BASE and the sentence names the mechanism the question detects, under the file's blanket contested label. Left as is; noted for the second key.

## Twins for other owners

- `mind/05-forecasting-protocol.md:78`: "small-group discussion, which rests on one study" does not carry the held large-room test (`mercier-2022-discussion-crowds-wiser`: error of the group mean down on one numeric question, not on the other; not counted as support). `methods/forecasting.md:178` and `mind/00-identity.md:87` now carry it.
- `mind/playbooks/write-a-forecast.md:46`: same line, same held study.
- `exams/exam-predict-and-forecast.md:126`: same line, same held study.
- `mind/03-mechanism-selector.md:127` (and branch 4, line 78): the high-cost trace "Adoption follows several adopting contacts, not one" does not carry the held structural-diversity results (`ugander-2012-structural-diversity`, `aral-2017-exercise-contagion`) that `02` question 20 and unified-model link 5 carry. Optional.
- `cases/README.md:57`: the generated line "Current count: 41" counts `cases/CASES.md` with the 40 case files (`tools/build_index.py`, README counts loop). `tools/stats.py` and the synthesis say 40. For the modeler or orchestrator.

## Outside finds

None. No page outside the repository was opened.

## Not settled

- None that blocks signing. One judgement call for the second key: change 2 in `00-identity` (completing the dead list) and change 1 (naming the Mercier study) cure no false sentence; they close an incomplete list and a thinness line that a sibling file answers.

## Final check

```
$ python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"
validate: 0 error(s), 0 warning(s)
$ python3 tools/wording_check.py --offline --cross --paths mind/00-identity.md mind/01-reasoning-protocol.md mind/02-diagnostic-questions.md
cross-source mode: files scanned 3; source texts in the index 21; files with prose hits 0; prose hits 0; long quotes 0
```
