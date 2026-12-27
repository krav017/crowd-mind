# R6, mind part C: `mind/05-forecasting-protocol.md`, `mind/06-intervention-design.md`

Theorist, 2026-12-27. Owner part of `work/brief-r6.md`. BASE for linked files: 81371a7. Skeptic's diff base for these two files: e38ced7. Both files changed. Both are `status: draft`, `reviewer_agent` empty, `last_checked: 2026-12-27`, with one `r6_p8` record each. No library note written. No grade changed. Git not run beyond `diff`, `show`, `log`, `status`. `tools/build_index.py` not run.

## 1. `mind/05-forecasting-protocol.md`: changed

### Audit findings (work/redteam-r1-M1.md)

The file was not a unit in M1. Two M1 lines touch it.

- Observation on `explain-a-market-move.md`: "the fault found in `05-forecasting-protocol` today" (one measured case of forced flows). Already done on 2026-12-26 (`forced_flow_fix_p8`, signed `skeptic_forced_flow_p8`). Re-read today against the cards as they stand; one sentence of it had gone stale since and is fixed below (C3).
- Observation on `01-reasoning-protocol.md`: this file says 40 cases. Right today: `tools/stats.py` counts 40 and `ls cases/*/*.md` without READMEs gives 40. `cases/README.md` line 57 still says 41 (twin for another owner, section 4).

### Leads

- `work/r6-leads.md`: no section for this file.
- `work/r6-o3-leads.md`, bubbles: "mind/05-forecasting-protocol.md:59: no change; grade labels hold." Confirmed: `bubbles-are-identifiable-in-advance` contested, `minsky-kindleberger-anatomy` contested; the card still warns against reading a stage as a clock (How it fails). Nothing changed in that sentence.

### Changes, each with the file that forced it

- **C1. Training line.** The bullet said only that trainability is less sure. It now gives the four held pieces: the first project's estimate (6 to 11% better Brier scores, module under one hour, 4 years, `chang-2016-forecasting-training`), the reanalysis of its first 2 years (`hauenstein-2024-teams-training`), and the two randomized tests from outside the first project (`katsagounos-2021-superforecasting-reality-check`: 1 superforecaster per arm, top-band gaps not significant, only the whole-distribution test favoured the trained arm; `benjamin-2023-hybrid-forecasting`: d = 0.56 in one paragraph with no group sizes and no test statistic). Forced by: claim `forecasting-skill-is-real-and-trainable` and card `forecasting-and-calibration`, both changed since BASE (the 2019 result was added to them on 2026-12-26 and 2026-12-27). This is the class M1 failed `methods/forecasting.md` for. Written from the four notes, all `verified: true`.
- **C2. Expertise line.** "Credentials alone do not predict who scores well, per the card" no longer matched the card. The card's Claim was rewritten in the sweep: being an expert in the field is not enough on average, and narrow domain expertise, seniority and tested ability each went with better forecasts in at least one study, all correlational. The line now says that.
- **C3. Short-squeeze base.** "Rests on one case study and one lending-market study" was stale. The card's grade paragraph now reads: one case study, one lending-market study, one official report on a second event, and theory. Added the SEC staff finding that covering was a small share of all buying (`sec-2021-gamestop-staff-report`, Key findings). "Neither note gives a size" became "None of the three notes gives a size for the price rise from covering". Added that the base rate depends on definition and population: the `schultz-2024-short-squeezes` note records two 2025 studies without notes of their own (Allen and colleagues; Stice-Lawrence and colleagues). They are named without figures and marked as carrying no weight. `tools/carryback.py --unit 05-forecasting-protocol --min-score 3` flags the first of them (score 4).
- **C4. Lead sentence of "Why crowds are hard to forecast".** "None is solid" sat one bullet above a `solid` label. Now: each of the three findings is contested, and the one solid claim named below is a narrow laboratory result. Grades unchanged.
- **C5. Step 10 reason.** Three points.
  - Small-group discussion still "rests on one study" (the claim's words). Added that a second team's large-room test was mixed and that the claim does not count it (`mercier-2022-discussion-crowds-wiser`).
  - Analyst line brought to the card: the Claim now says most tests, and Boundary conditions says two of the three held tests of direction. Old line said flatly that the average analyst leans away.
  - New paragraph on blind first forecasts. The frontier file `hypothesis-blind-first-forecast-gain`, the card `wisdom-of-crowds` and the claim `crowd-wisdom-needs-independence` all gained, on 2026-12-27, the statement that blind against open work has been randomized in two forecasting settings with opposite signs. This file told the reader to write a number before reading anyone else's and carried neither. Added: the earnings platform result (blind consensus more accurate in 62 of 103 releases; blind users still saw the Wall Street consensus; in the field data, forecasts made after looking were better one by one and their consensus worse; `da-2020-harnessing-wisdom-crowds`), and the geopolitical tournament contrast that leans the other way (conference report by the tournament's own team, no test printed, no word on whether the spread was seen before the first forecast, no source note, no weight; recorded in the `mellers-2014-forecasting-tournament` note). The stated reason for keeping the private first number now matches `methods/forecasting.md` (signed today) and `mind/playbooks/write-a-forecast.md` (edited today by its owner).
- **C6. State of the log.** Re-read on 2026-12-27: `forecasts/log.csv` has 12 rows, all dated 2026-12-13, `outcome` and `brier` empty in every row, `resolve_by` from 2027-06-30 to 2027-12-31. `forecasts/calibration.md`: 0 resolved. Date moved to 2026-12-27 and the resolve dates added, as in `unified-model` section 6. No track record implied.
- **C7. Void rule.** The file told the reader to mark a void forecast in `forecasts/calibration.md`. That file says it is generated by `python3 tools/score_forecasts.py` and must not be edited by hand, and `forecasts/reasoning-2026-12.md` line 37 lists voids in the reasoning note. The tool accepts only an empty, 0 or 1 outcome and scores only 0 or 1. The line now says: list it as void in the reasoning note, leave `outcome` empty so the tool keeps it out of the mean, do not resolve by guess, and do not edit the calibration file by hand.

### The nine checks of work/brief-mind-final.md

1. Grades: every grade label beside a link equals today's grade of the linked card or claim (script over all 43 links, 22 of them graded files; `validate.py` prints no "labelled" line). The grade words in running text ("Each is contested", "a hypothesis card", "a dead claim") were read by eye.
2. Synthesis: read `synthesis/unified-model.md` as signed today, sections 1, 6, 7, 9 and 10. Section 6 agrees on every point: forecastable (base rates, structure, shape), not forecastable (tipping, timing, spark, single hit, size of forced-flow price effect), the forced-flow wording, the forecasting evidence and the state of the log. The pointer to section 6 is kept.
3. Case procedure 2: not applicable.
4. Frontier: the blind-first paragraph matches `frontier/review.md` ("Part run, signs differ") and the hypothesis file. Nothing promoted.
5. Absence lines: below.
6. Forecasting: 12 logged, 0 resolved; no track record implied.
7. Tools: the scoring tool is named once (C7).
8. Rules: no buy or sell instruction. `python3 tools/wording_check.py --offline --cross --paths mind/05-forecasting-protocol.md mind/06-intervention-design.md`: 0 prose hits, 0 long quotes.
9. Numbers touched and re-read in their `verified: true` notes: 6 to 11% and 4 years (chang-2016); first 2 years (hauenstein-2024); about 20 minutes and 1 superforecaster per arm (katsagounos-2021); d = 0.56 (benjamin-2023, section 5.5 as located in the note); 62 of 103 releases (da-2020); 12 forecasts and the resolve dates (log.csv); 40 cases (stats.py).

### Linked files whose diffs since 81371a7 were read

Cards: `forecasting-and-calibration`, `cumulative-advantage`, `informational-cascades`, `threshold-models`, `preference-falsification` (first lines only; this file leans on it for one sentence, which the threshold card still carries), `minsky-kindleberger-anatomy`, `forced-selling`, `short-squeezes`, `wisdom-of-crowds`, `analyst-herding`, `structural-virality`. `synthetic-consensus` and `collective-euphoria`: grade and Claim only (the file uses them as examples of a hypothesis grade).
Claims: `forecasting-accuracy-differences-persist`, `forecasting-skill-is-real-and-trainable`, `social-influence-makes-hits-unpredictable`, `rational-herding-and-fragile-cascades`, `lab-cascades-form-but-subjects-under-follow`, `bubbles-are-identifiable-in-advance`, `exchange-after-first-estimates-helps`, `crowd-wisdom-needs-independence`, `untrustworthy-source-volume-is-concentrated`.
Frontier: `hypothesis-blind-first-forecast-gain` (body read whole to "Why the claim was re-scoped", and Current grade).
Notes read in full today: `coval-2007-asset-fire-sales`, `wardlaw-2020-flow-pressure`, `allen-2021-volkswagen-short-squeeze`, `schultz-2024-short-squeezes`, `sec-2021-gamestop-staff-report`, `da-2020-harnessing-wisdom-crowds`, `mellers-2014-forecasting-tournament`, `katsagounos-2021-superforecasting-reality-check`, `benjamin-2023-hybrid-forecasting`, `mercier-2022-discussion-crowds-wiser`, `chang-2016-forecasting-training`, `hauenstein-2024-teams-training`.
Also read: `methods/forecasting.md` sections 1 and 7 as signed today, `tools/score_forecasts.py`, `forecasts/calibration.md`, `forecasts/reasoning-2026-12.md` line 37.

### Absence and thinness lines tried

| line | tried against | result |
|---|---|---|
| "It is not a proven route to skill" | claim, card, four notes | kept; the evidence is now stated (C1) |
| "No threshold was measured before the event in any of the 40 cases" | grep of all case files for threshold; card; synthesis sections 6 and 9 | kept. Seven case files use the word; the four that name the card say none was measured beforehand or infer it afterwards |
| "the library holds no data study of that case" (margin calls on leveraged holders) | card (its own search of 2026-12-27), `brown-2022-crowded-trades` and `house-financial-services-2022-game-stopped` as the card describes them | kept; the card says the same and calls the two near sources not tests of it |
| "The one data study of forced sales on the card" | card grade paragraph: one data study of forced fund trades; the bond study measures selling together, not selling under force | kept |
| "rests on one case study and one lending-market study" | card grade paragraph | rewritten (C3) |
| "Neither note gives a size for the price rise" | the three notes; synthesis section 6 | rewritten to three notes (C3) |
| "recall-driven squeezes are rare in most stocks" | schultz note, Replication and critique | kept, with the two recorded 2025 counts added (C3) |
| "small-group discussion, which rests on one study" | claim; mercier-2022 and gurcay-2015 as the claim treats them | kept, with the large-room test named (C5) |
| "Whether independence is strictly needed is open" | claim, contested | kept |
| "None has resolved... no Brier score and no calibration result" | log.csv, calibration.md | kept, date moved (C6) |
| "Most cards are contested" | stats: 136 cards, 5 solid | kept |

### Declined

- `carryback.py` inline lead, score 3: Berger 2023, a second critique of flow-based designs, recorded without a note in the coval-2007 and wardlaw-2020 notes. Not carried. It reinforces the sentence this file already has (the corrected fall is very small) and contradicts nothing here. The `forced-selling` card carries it. `unified-model` section 6 does not, and this file follows the synthesis.

## 2. `mind/06-intervention-design.md`: changed

### Audit findings (work/redteam-r1-M1.md)

Unit passed in M1 ("14 lever rows match the cards' failure sections; three solid cards confirmed; pointer to unified-model section 7 right"). No finding and no observation to apply. The pass was against the cards of 2026-12-26; three cells have fallen behind since (below).

### Leads

- `work/r6-leads.md`, three copies of one lead (carryback-applications:86, r4-notes-for-r5:56, r4-second-key:108): the credible-source cell said a visible motive to sell cuts trust; the card says a visible motive to persuade weakens the message, and trust was not the outcome. **Applied**, from the card's How it fails section and the `rauchfleisch-2026-persuasive-intent-disclosure` note (12.6 to 6.3 points, read as about half; preregistered; a preprint; a chatbot, not a human messenger). The cell now agrees with `unified-model` section 7.
- `work/r6-o3-leads.md`: no line for this file. The inoculation topic's synthesis lead (the warning-teaches-doubt point can cite `den-elzen-2026-bad-news-youth`) has a twin here: applied (next list).

### Changes

- **Credible source cell**: as above. The second sentence now says "can be a discounting cue", the card's hedge.
- **Hubs cell**: carries the card's hedge (a hub's audience may be broad and weakly tied).
- **Warn in advance cell**: both cards (`prebunking`, `inoculation-theory`) now cite a trial for the blanket-doubt risk. Added: in one trial, players of an inoculation game also rated true posts lower, an exploratory result (`den-elzen-2026-bad-news-youth`, Key findings: d = 0.22, marked exploratory; no figure given in the cell).

No lever, grade or card link changed. The other 11 failure cells were compared with today's How it fails sections and match.

### The nine checks

1. Grades: every grade label beside a link equals today's grade of the linked card or claim (script over all 43 links, 34 of them graded files); three solid cards in the table (`ingroup-and-outgroup`, `framing-effects`, `debunking`) are still solid; the four dead items are still dead.
2. Synthesis: section 7 read as signed. Twelve of the 14 levers here appear there, so "Most of these levers" holds. The three changed cells now say what section 7 says. "Expect little", the ten-field sheet and honest persuasion agree.
3. Not applicable. 4. Nothing here states a frontier bin. 5. Below. 6. Not applicable. 7. Not applicable.
8. Fabricated proof is named only as out of scope. Wording check: 0 prose hits.
9. Number touched: "about half" from 12.6 and 6.3 points in the rauchfleisch note.

### Linked files whose diffs since 81371a7 were read

Cards, Claim, Boundary conditions and How it fails sections diffed, and today's How it fails read whole: `social-proof`, `descriptive-and-injunctive-norms`, `dynamic-norms`, `pluralistic-ignorance`, `simple-versus-complex-contagion`, `committed-minorities`, `critical-mass`, `threshold-models`, `identity-leadership-model`, `ingroup-and-outgroup`, `source-credibility`, `network-degree-and-hubs`, `framing-effects`, `elaboration-likelihood-model`, `cialdini-principles`, `debunking`, `prebunking`, `inoculation-theory`, `homophily`, `clustering-and-weak-ties`, `social-identity-theory`, `self-categorization-theory`, `epistemic-vigilance`. `bernays-engineering-consent` and `le-bon-group-mind`: grade only (named as dead, nothing else said).
Claims, body diffs read: `mass-persuasion-is-easy`, `nudges-reliably-change-behaviour`, `social-proof-messaging-effects`, `pluralistic-ignorance-is-common-and-correctable`, `complex-contagion`, `influencers-start-cascades`, `backfire-effect`, `behavioural-priming`, `subliminal-advertising-controls-buyers`.
Notes read in full: `rauchfleisch-2026-persuasive-intent-disclosure`, `den-elzen-2026-bad-news-youth`.

### Absence and thinness lines tried

- "No fixed percentage holds" (committed core): card `critical-mass` (How it fails: each quoted figure comes from one model, design or dataset), `unified-model` link 4, claim `the-3-5-percent-rule` dead. Kept.
- "The ingroup effect is small": card Claim and `balliet-2014-ingroup-favoritism-meta` as the card cites it. Kept.
- "The case is invented, so no figures are given": not an absence claim about evidence. Kept.
- No "no study", "untested", "only one" or "first" line is in the file.

### Declined

- Not carried: the new `committed-minorities` failure bullet on rigid consistency (`mlakar-2026-consistent-minorities-tipping`). The table gives one lesson per card and says so; the cell is not contradicted by it.
- "Generic nudges are not reliable" kept. The claim `nudges-reliably-change-behaviour` is contested, and its own text says the word "reliably" fails while a small real average effect remains. The sentence makes the first point and the next sentence ("Plan for a small effect") the second.

## 3. Twins (rule 5)

Grepped `mind`, `synthesis`, `exams`, `methods`, `applications`, `frontier`, `cases`, `map`, `ledger`, `forecasts` for the old wording of each corrected fact, and ran `python3 tools/twins.py --slug` for `rauchfleisch-2026-persuasive-intent-disclosure`, `schultz-2024-short-squeezes`, `source-credibility` and `short-squeezes`.

- Motive to persuade: `mind/playbooks/design-a-social-proof-message.md` step 8 had the same stale line at the start of this pass; its owner changed it during the pass and it now agrees. `mind/08-ethics-line.md` line 100 and `unified-model` line 229 agree.
- Short-squeeze base: `mind/03-mechanism-selector.md` line 102 (edited today by its owner) says theory and three sources, with the same two recorded 2025 studies. Agrees. `unified-model` line 215 agrees.
- Analyst direction: `applications/trading/crowd-patterns-in-markets.md` line 104 already says two of the three held tests. Agrees.
- Blind first: `methods/forecasting.md` line 181 and `mind/playbooks/write-a-forecast.md` step 7 carry the same two contrasts. Agree.
- Expertise: `methods/forecasting.md` lines 84 to 85 give the warning and the correlates. Agrees.

## 4. Twins for other owners

- `cases/README.md:57`: says "Current count: 41". The repository holds 40 case files (`tools/stats.py`; `ls cases/*/*.md` without READMEs). Already noted in M1; still open.

## 5. Could not settle

- The `benjamin-2023-hybrid-forecasting` note does not itself say that one of its authors wrote for the first forecasting project. The card and the claim say it; the note says only that it shares authors with `himmelstein-2021`, whose note says its second author worked on the first project. This file attributes the point to the claim. Request to the librarian: one line in the note's Replication and critique.
- `tools/score_forecasts.py` has no void state. A void forecast with an empty outcome is kept out of the mean but will be counted as open and, after its date, as overdue in `forecasts/calibration.md` for good. The rule written here matches the tool and the reasoning note as they are. Request to the modeler: decide whether the tool should mark voids, and state the rule in `methods/forecasting.md`, which has no void line.
- The SEC staff report PDF was not re-opened (sec.gov answers scripts with 403; not worked around). The one sentence added from it rests on the note's Key findings.

## 6. Outside finds

None new. The two 2025 squeeze studies and the 2012 tournament report are named only as recorded in held notes, without weight.

## 7. Validator

`python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"` on 2026-12-27 after the edits:

```
validate: 0 error(s), 0 warning(s)
```

Note for whoever runs scratch work next: the validator reports an error for any folder under `work/` that has no README.md, so scratch files for this pass were kept outside the repository.
