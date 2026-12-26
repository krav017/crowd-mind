# Mind final alignment pass (phase 8, step 4b)

Date: 2026-12-26. Agent: theorist. Brief: `work/brief-mind-final.md`, plus the coordinator's addition from the synthesis sign-off (`work/synthesis-signoff-fails.md`, F2 and F4).

Scope: the 9 reasoning files `mind/00-identity.md` to `mind/08-ethics-line.md` and the 12 playbooks in `mind/playbooks/`. A line was changed only when it was wrong, stale or contradicted by a later file. 16 of 21 files changed. 5 are unchanged and keep `status: verified`.

Each changed file is now `status: draft`, `reviewer_agent` empty, `last_checked: 2026-12-26`, with one frontmatter record `mind_final_p8`.

## Checks run

| check | result |
|---|---|
| Grades: every `[[slug]]` in the 21 files against the linked card or claim file (script), then read by hand | No wrong grade label found. 7 solid claims and 5 solid cards kept apart in `00-identity`. `loss-aversion` and `time-ordered-feed-leaves-affective-polarization-unchanged` are `contested` wherever named |
| `python3 tools/validate.py` before the edits | 0 errors, 684 warnings, 0 label warnings, no warning on a `mind/` file |
| `python3 tools/absence_check.py --report <scratch>` before and after the main edits | 0 exact hits in `mind/`. After the edits 11 mind lines sat in the low-priority "strong, fresh" list because they were new; each was read against its top candidates and none is contradicted (the top candidate for the forced-flow lines is the critique they summarise). The tool did not flag the ally line in `03`; the skeptic's sign-off found it (see below) |
| `python3 tools/wording_check.py --offline --cross --paths mind` after all edits | See the last section |
| `python3 tools/build_index.py && python3 tools/validate.py` after all edits | See the last section |
| `forecasts/log.csv`, `forecasts/calibration.md` | 12 rows, all dated 2026-12-13, none resolved, no score |
| `work/synthesis-signoff-fails.md` | Verdict fail (F1, F2), two should-fix items (F3, F4). Read after the coordinator's message. Its effect on mind is set out below |

## Per file

### mind/00-identity.md: changed
- synthesis: the identification bullet in "What is solid" now says people more often intend, and report, taking part, and states that the solid grade covers intentions and self-reports. Forced by: `ledger/claims/identification-predicts-collective-action-participation.md` (claim line) and `synthesis/unified-model.md` section 1, link 10.
- forecasting: Values, item 6 now says forecasts are logged before the outcome and scored when they resolve. Reason: the old line read as if scoring had happened. Forced by: `forecasts/log.csv` (none resolved).
- synthesis: one pointer line to `[[unified-model]]` in "How this file connects to the rest". Forced by: the brief, item 2.
- Not changed: the solid list. Solid claims and solid cards stay apart.

### mind/01-reasoning-protocol.md: changed
- procedure: Step 4 output: a "not found" names what was searched. Forced by: `cases/README.md`, rule 4.
- procedure: Rules: one bullet for real events written up as cases (located citations on timeline and who-moved-first claims, numbers named to their report, absence lines ending in what was searched, a separate strongest counter-account). Forced by: `cases/README.md`, procedure 2.
- synthesis: Rules: one pointer line to `[[unified-model]]`. Forced by: the brief, item 2.

### mind/02-diagnostic-questions.md: changed
- synthesis: question 34 now says forced flows move prices in theory, and gives the state of measurement (very small after fund outflows once the measure was corrected; untested in the library for leveraged holders). Forced by: `synthesis/unified-model.md` section 6 and the card `forced-selling` (Best counter-evidence, How to use it).
- procedure: "How to use the answers": one bullet tying questions 1, 3, 10, 31 and 36 to case procedure 2. Forced by: `cases/README.md`.

### mind/03-mechanism-selector.md: changed
- synthesis: branch 7, first bullet: the forced-flow leaves are thinly measured, so a named constraint is a lead and not yet a cause. Forced by: `synthesis/unified-model.md` section 6; card `forced-selling`.
- synthesis: Limits: one pointer line to `[[unified-model]]`, sections 1 to 3. Forced by: the brief, item 2.
- absence (sign-off F2, class W55): Lookup table, row "Low ambiguity, unanimous group". The cell gave the drop with one dissenting ally as a plain expected trace. It now says this is the textbook prediction, that the library holds no independent confirmation, and that the one independent test, with sincere majorities, found unanimity made almost no difference, with a link to `[[mori-2010-asch-without-confederates]]`. Forced by: `work/synthesis-signoff-fails.md` F2; the note (`verified: true`, status verified, a replication; Key findings); card `normative-conformity` (Best counter-evidence); claim `conformity-under-ambiguity-and-unanimity` (Why this grade). Other copies: `grep` of `mind/` for "ally", "dissent" and "unanim" found none. The private-ballot test in the same cell is unchanged; it is the card's diagnostic question 4.

### mind/04-rival-explanations.md: changed
- procedure: Procedure step 5: an untested rival says what was searched. Forced by: `cases/README.md`, rule 4.
- procedure: Procedure step 8 added: in a case autopsy the strongest counter-account has its own section and does not replace the five rivals. Forced by: `cases/README.md`, rule 5.

### mind/05-forecasting-protocol.md: changed
- synthesis: "Why crowds are hard to forecast": the price effect of forced flows joins what the map cannot forecast. Forced by: `synthesis/unified-model.md` section 6.
- synthesis: one pointer to `[[unified-model]]`, section 6. Forced by: the brief, item 2.
- forecasting: Scoring: one paragraph on the state of the log on 2026-12-26 (12 forecasts logged on 2026-12-13, none resolved, no Brier score or calibration result). Forced by: `forecasts/log.csv`, `forecasts/calibration.md`, the brief, item 6.
- synthesis (sign-off F4): the threshold bullet now says no threshold was measured before the event in any of the 40 cases, so nearness to tipping is forecastable in principle only. The list of "more stable" features says "structure" where it said "conditions", so it cannot be read as tipping conditions. Forced by: `work/synthesis-signoff-fails.md` F4; `synthesis/unified-model.md` sections 1 (item 5) and 9.

### mind/06-intervention-design.md: changed
- synthesis: one pointer sentence to `[[unified-model]]`, section 7, after the lever table. Forced by: the brief, item 2. No lever, grade or failure line changed. The framing cell keeps the wording of the card's own failure line.

### mind/07-failure-modes.md: changed
- synthesis: failure mode 3: the boom line now gives the card wording on crashes, names the national-market count behind it, and adds the disputed industry run-up result. Forced by: `synthesis/unified-model.md` sections 2 and 6; `ledger/claims/bubbles-are-identifiable-in-advance.md`.
- synthesis: failure mode 9: the institutional-herding lesson now carries its limit (one same-quarter measure, which one team's model says reads low when herding is present). Forced by: `ledger/claims/institutional-herding-is-modest.md` (re-decided 2026-12-26); card `institutional-herding`.

### mind/08-ethics-line.md: no change

### mind/playbooks/assess-a-claim-of-mass-panic.md: changed
- absence: Worked example rewritten from the verified case `hillsborough-1989`. Three lines said the cards hold no record (who first blamed the fans, helping, trampling). The case records all three, so the lines were stale. Forced by: `cases/physical/hillsborough-1989.md`.
- procedure: the worked example now shows procedure 2 in use: facts located through the case, the death count named to its report with the later count noted, absence lines ending in what was searched, and a strongest counter-account paragraph. Step 8 asks what was searched when no panic marker is found. Checks: one bullet on procedure 2. Forced by: `cases/README.md`.
- Numbers re-read: 96 dead (`hillsborough-independent-panel-2012-report` and `jones-2017-hillsborough-families`, Key findings); 97 on a 2023 government page (jones note; case Timeline); four survivor accounts (`cocking-2013-talking-hillsborough`, as the case cites it).
- The graded answer is unchanged.

### mind/playbooks/audit-a-pop-science-claim.md: changed
- tools: Checks: three bullets naming `tools/twins.py`, `tools/absence_check.py` and `tools/wording_check.py` once each. Forced by: the brief, item 7; `tools/README.md`.

### mind/playbooks/break-pluralistic-ignorance.md: no change

### mind/playbooks/design-a-social-proof-message.md: no change

### mind/playbooks/detect-a-late-stage-mania.md: changed
- synthesis: Step 1 names the national-market count behind the card line and sets the disputed industry run-up result beside it. Forced by: `synthesis/unified-model.md` sections 2 and 6; claim `bubbles-are-identifiable-in-advance`.
- synthesis: Step 4: future forced sellers are stated as theory, with no data study in the library. Common errors: "could be forced", not "will be forced". Forced by: `synthesis/unified-model.md` section 6; card `forced-selling`.
- synthesis: Worked example step 1 now gives two reference classes that disagree, not one low base rate. Forced by: the same two files; notes `goetzmann-2015-bubble-investing` and `greenwood-2019-bubbles-for-fama`.

### mind/playbooks/detect-capitulation.md: changed
- synthesis: Step 3: the leveraged case is strongest in theory and untested in the library; the one measured case shows a very small effect. Forced by: `synthesis/unified-model.md` sections 6 and 9; card `forced-selling` (How to use it).
- synthesis: Step 6 carries the card limit that readings from different samples may not compare cleanly. Forced by: card `institutional-herding` (Boundary conditions, Best counter-evidence).
- absence: "The map has no card for it and the ledger has no claim" re-checked by grep and kept.

### mind/playbooks/detect-synthetic-consensus.md: changed
- frontier: "When to use": three sentences on the two partial single-session experiments, with their limits. The old text read as if nothing near the hypothesis had been tested. Forced by: `frontier/review.md` section 6; card `synthetic-consensus` (Evidence). No number added. The grade stays `hypothesis`.

### mind/playbooks/explain-a-market-move.md: changed
- synthesis: Step 4: forced actors "can" trade whatever they believe, with the thin state of measurement. Step 8: the institutional reading is tied to the same-quarter measure, with the lower-bound caveat. Forced by: `synthesis/unified-model.md` sections 6 and 9; cards `forced-selling`, `institutional-herding`; claim `institutional-herding-is-modest`.
- synthesis and absence: Worked example rewritten from the verified case `gamestop-2021`. The old answer made forced buying by short sellers a joint lead. The case and the synthesis (section 3) say individual accounts moved first, short covering was a small part of buy volume on the one report that measured it, and the margin event fell on brokers. Three "no card records" lines were stale. Forced by: `cases/markets/gamestop-2021.md`; `synthesis/unified-model.md` sections 3 and 9.
- procedure: the worked example gains a strongest counter-account paragraph; Checks: one bullet on procedure 2. Forced by: `cases/README.md`.
- Numbers: none beyond the dates 11, 13 and 22 January 2021. No price, volume or dollar figure.

### mind/playbooks/explain-a-viral-event.md: changed
- procedure: Checks: one bullet on case procedure 2. Forced by: `cases/README.md`.

### mind/playbooks/seed-adoption-of-a-costly-behaviour.md: changed
- absence: "When to use": the line on what the independent studies tested now follows the claim file: cheap acts in the independent tests, one costly repeated behaviour where the count effect vanished, two seeding trials without randomized sources. Forced by: `ledger/claims/complex-contagion.md` (search of 2026-12-13); note `aral-2017-exercise-contagion`.
- absence: Step 9: one experiment carries the best-known figure; a second research group's result is recorded without a share or count. Forced by: `ledger/claims/committed-minorities-flip-conventions.md`; note `mlakar-2026-consistent-minorities-tipping`.
- Sign-off F4 checked here: step 10 asks for a logged forecast of which cluster passes majority use first. That is a test of the plan, not a claim that tipping can be forecast. No change.

### mind/playbooks/tell-herding-from-common-information.md: no change

### mind/playbooks/write-a-forecast.md: no change
The worked example (F-0004) matches `forecasts/log.csv` and `forecasts/reasoning-2026-12.md`. It describes a future resolution and implies no record. Its common-errors line on thresholds already says a threshold story is not a timing tool (consistent with sign-off F4).

## Changes by class

| class | files |
|---|---|
| grade | 0 |
| synthesis | 10: 00, 01, 02, 03, 05, 06, 07, detect-a-late-stage-mania, detect-capitulation, explain-a-market-move |
| procedure | 6: 01, 02, 04, assess-a-claim-of-mass-panic, explain-a-market-move, explain-a-viral-event |
| frontier | 1: detect-synthetic-consensus |
| absence | 4: 03, assess-a-claim-of-mass-panic, explain-a-market-move, seed-adoption-of-a-costly-behaviour |
| forecasting | 2: 00, 05 |
| tools | 1: audit-a-pop-science-claim |
| rules | 0 (no buy or sell line, no dishonest lever, no copied run found) |

## The two sign-off points the coordinator asked to be recorded

1. **Tipping conditions are no longer listed as forecastable (F4).** The synthesis will say "in principle only", because no threshold was measured before any event in the 40 cases. `05-forecasting-protocol` now says the same, and its "more stable features" list no longer uses the word "conditions". The playbooks were searched for "tipping", "threshold" and "critical": none says tipping can be forecast. `write-a-forecast` (common errors), `seed-adoption-of-a-costly-behaviour` (steps 9 and 10) and `07-failure-modes` (mode 2) are consistent as they stand. When this pass ended, synthesis line 204 still carried the old bullet; the mind wording matches the correction the sign-off prescribes.
2. **Whether the 0.12 s.d. feed result counts as attitudes moving with exposure (F3).** Mind states the feed point in three places, all in the card's words: ranking changes exposure strongly and its effect on attitudes is "small or undetected" (`02` question 22; `07` "Platform fatalism"), and "shaped exposure is not changed belief" (`03` branch 8). "Small or undetected" covers one small shift on issue views, so nothing was changed. If the synthesis decides that the X result does count as attitudes moving with exposure, the `03` sentence "Shaped exposure is not changed belief" should be re-read: it is a caution about inference, but it could be taken as a finding.

## Mind sentences that depend on a synthesis line the skeptic may still change

If the sign-off changes the synthesis line, the mind sentence must follow.

1. Forced flows are "not forecastable" and "thinly measured" (synthesis section 6, last bullet of "Not forecastable"; section 9). Depends on it: `02` question 34; `03` branch 7; `05` "Why crowds are hard to forecast"; `detect-capitulation` step 3; `detect-a-late-stage-mania` step 4; `explain-a-market-move` step 4.
2. "Most national-market booms do not crash" (synthesis section 6, first bullet; section 2 card line with the two notes). Depends on it: `07` failure mode 3; `detect-a-late-stage-mania` step 1 and worked example step 1.
3. Markets first mover "varies by case", individual accounts first in GameStop, margin event on brokers (synthesis section 3 table; section 9). Depends on it: the worked example and answer in `explain-a-market-move`.
4. Identification is solid "for intentions and self-reports" (synthesis section 1, link 10). Depends on it: `00` "What is solid", identification bullet.
5. The honest state of the forecast log (synthesis section 6, last paragraph). Depends on it: `05` Scoring, last paragraph. This also goes stale on the first resolution, from 2027-06-30.
6. Tipping "in principle only" (synthesis section 6, the F4 bullet, not yet applied when this pass ended). Depends on it: `05`, threshold bullet and the "more stable features" sentence.
7. The ally prediction (synthesis link 3, Predicts, the F2 sentence, not yet applied when this pass ended). Depends on it: `03` lookup table, row "Low ambiguity, unanimous group". The mind cell follows the sign-off's correction and the note, not the current synthesis sentence.
8. The link 7 falsifier (F3). Depends on it: `03` branch 8, last bullet, as said above.
9. Section numbers. Pointers in `03` (sections 1 to 3), `05` (section 6) and `06` (section 7) name synthesis sections. If sections are renumbered, the pointers must follow. `00` and `01` name no section.

## Not settled, and notes for other agents

- Skeptic: two cards word a point more firmly than the synthesis does. `forced-selling`, Boundary conditions, says "strongest when holders are leveraged" with no "in theory"; its own "How to use it" adds the limit. `minsky-kindleberger-anatomy`, "How it fails", says most booms are not manias, with no unit. Mind now follows the more careful synthesis wording. The cards were not touched (not in this brief).
- Skeptic: the worked examples in `assess-a-claim-of-mass-panic` and `explain-a-market-move` cite the case files and their sections, not page numbers. The pages are in the cases. Apart from the one note link added in `03` for F2, mind files link no library note directly, and that convention was kept.
- Skeptic: `03` now links one library note in a file whose grade rule says "every card named below is contested unless marked". The note is a source, not a card, so the rule does not apply to it.
- Modeler: `tools/absence_check.py` did not pair the old ally line in `03` with the Mori note, because the line carried no absence word. It was a bare prediction whose twin in the synthesis had the absence wording. `tools/twins.py --like` with the synthesis sentence now ranks the `03` row second (0.617); whether it would have ranked the old wording was not tested.
- Librarian (requests already on record elsewhere, repeated because mind now leans on the disputes): a note for Goetzmann, Manninen and Tyler, 2026, NBER working paper w34903 (the out-of-sample test of the industry run-up result); a note for Bellando 2010 (the second analysis of the herding measure); a retrievable record for the Allen and Levine dissenter studies (the missing independent confirmation of the ally effect). None is cited in mind.
- `mind/README.md` and `mind/playbooks/README.md` are outside the 21 files and were not edited.
- `build_index.py` was run as the brief requires, so the generated index files were rewritten by the tool.

## Final run

Run on 2026-12-26 after the last edit, including the sign-off additions to `03` and `05`.

- `python3 tools/wording_check.py --offline --cross --paths mind`: 23 files scanned, 0 prose hits, 0 long quotes.
- `python3 tools/build_index.py`: 136 cards, 1187 sources, 83 claims, 40 cases. The tool rewrote the generated files, `work/README.md` among them.
- `python3 tools/validate.py`: 0 errors, 684 warnings, 0 label warnings, no warning that names a `mind/` file.
- 16 of the 21 files are `status: draft` with a `mind_final_p8` record. The 5 unchanged files carry no such record.
- No `git` command that changes anything was run. One read-only `git status --short` was run to confirm which files differ; it should not have been, since the brief says no git.
