# R6, mind part F: four market playbooks (theorist, owner)

Date: 2026-12-27. Files: `mind/playbooks/explain-a-market-move.md`, `detect-a-late-stage-mania.md`, `detect-capitulation.md`, `tell-herding-from-common-information.md`. All four changed and are `draft` with `reviewer_agent` cleared and one `r6_p8` record each. BASE for linked files: 81371a7. Skeptic's diff base for these files: e38ced7.

No outside page was opened. Every changed sentence was written from a `verified: true` note, a card, a claim or a case as it stands today, and from `synthesis/unified-model.md` as signed today (record `skeptic_r6_p8`).

## Method, all four files

- Grade labels: `python3 tools/validate.py` reports 0 errors, 0 warnings, no label line. Every label and grade word was also read against the linked file's `grade:` (75 link rows across the four files, list built by script). `ledger/changelog.md` has one row dated 2026-12-27, a new claim that none of the four files links. No label changed.
- Linked files changed since 81371a7: 43 of the linked cards, claims, cases and notes. The body diff of each was read (word-level diff, frontmatter lines dropped). Unchanged since the base: the five mind files linked and `ardia-2025-revisiting-retail-order-imbalance`.
- Four places: `tools/carryback.py --unit <slug> --min-score 3` on each playbook (one candidate, bradley-2024, already carried through the case); the Replication and critique section of every note cited after this pass; the sibling card, claim and case for each statement changed; every absence and thinness line, by grep and by a fresh run of `tools/absence_check.py` into scratch.
- Wording: `python3 tools/wording_check.py --offline --cross --paths <the four files>`: 0 prose hits, 0 long quotes.
- Rules: no buy or sell instruction in any file; each output is a description with a probability.

## 1. `mind/playbooks/explain-a-market-move.md`: changed

Audit (M1): passed, with one observation on step 4 ("thinly measured"). Kept. The absence line was tried again: library grep for margin call, fire sale, forced sale, liquidation and deleveraging finds six notes that mention margin calls, none a data study of margin calls forcing sales by leveraged holders. The forced-selling card states the same absence with its own search of 2026-12-27, and synthesis section 6 says the same.

Leads (`work/r6-leads.md`, 13):
- "Commitment rose before the first surge", old line 98 (9 leads): already done in R5. Step 6 says the tenfold rise fell on 14 January, the day the price first jumped in the study's data, and that commitment clearly led only the second surge. Re-read against the case and the lucchini-2022 note today.
- Retail-flow line without the 2016 to 2021 re-run, old line 88 (3 leads): already done in R5, both halves given.
- lucchini-2022 dependents list (1 lead): already done; the note lists this playbook.
- `work/r6-o3-leads.md`: no lead for this file.

Changes, each from the file named:
- Step 7: the price limit on copying is "not absolute". Source: `drehmann-2005-herding-contrarian-internet`, Replication and critique (a 2012 priced experiment, no note of its own); the claim `lab-cascades-form-but-subjects-under-follow` and the cards `informational-cascades` and `institutional-herding` carry the same line since the base.
- Common errors: retail is not one group. Source: `jones-2025-retail-trading-china`, Key findings; the `noise-traders` card added it since the base.
- Worked example, step 6: the two sources date the first jump a day apart (case, Who moved first); the stake posts carry proof of a position (case, Who moved first).
- Step 8: the study's authors judge identity unlikely to be the origin (case, Mechanisms that fired; note, Key findings).
- Answer: the committed core "came first in the conversation but not clearly ahead of the price" (case, Who moved first, first sentence); the fall had an outside cause in the buying limits of 28 January (case, Mechanisms that fired; `meme-stocks` card, Real example).

Checked and left: steps 4, 5, 6, 8, 9, 10; the Checks bullet on case procedure 2; the worked example line by line against `cases/markets/gamestop-2021.md` as it stands (opening, steps 2, 4 and 5, 11, the counter-account's four points, the six and five and three sources in the search lines). "One re-analysis puts balanced tasks near 1" against the `loss-aversion` claim and card (about 1.07).

Absence and thinness lines tried: "the library holds no data study of margin calls forcing sales" (kept); "The case found no trace of forced sales among holders" (kept, equals the case); "do not link forum users to the accounts that bought first" (kept, six sources, equals the case); "the tipping reading untested" (kept, equals the case); "such data ... not reported" (kept, equals the case); "the short-covering finding rests on one staff report" (kept, equals the case); "the link from posts to trades is missing" (kept; the lucchini note names one study of brokerage accounts, Hasso 2022, whose abstract could not be opened, so it carries nothing).

## 2. `mind/playbooks/detect-a-late-stage-mania.md`: changed

Audit (M1): not in the sample.

Leads:
- `work/r6-leads.md` (1), "itself disputed" must not rest on the 2026 paper alone: applied. Step 1 keeps the claim link and gives the 2026 paper with both halves of its abstract, as neither a confirmation nor a refutation.
- `work/r6-o3-leads.md`, line 51 (4 leads): applied. The national-market line now names both counts as one unit (goetzmann-2015, goetzmann-2026), links the industry study, and asks for a chance of a further large rise as well as a large fall. Probabilities only.
- `work/r6-o3-leads.md`, line 81 (4 leads): applied. The worked example links the note and says the in-sample objection is not answered.
- `work/r6-o3-leads.md`, line 57 (1 lead, "no change"): agreed. Issuance, volatility and turnover are in the claim as they were (greenwood-2019, Key findings).

Other changes:
- Step 4: "could fall without a banking crisis", marked as an inference from the model. Source: `minsky-kindleberger-anatomy`, Boundary conditions, changed since the base.
- Step 9: a measure can drift or flip sign. Source: `sentiment-measures`, Boundary conditions.
- Step 11, absence line: "No study has measured it" became a line scoped to the library with the card's search. Source: `collective-euphoria`, Claim and grade paragraph. The card now holds crowd-joy surveys and a pooled analysis, all self-report, so the unscoped line was wider than the repo.
- Worked example, step 9: the efficient-markets reply with its figures (1518, 1739, about 15%, December 1996, March 2003) from `fama-2014-two-pillars`, Key findings, with the note's caveat that the author chose the case and the date.
- Steps 8 and 10: the second team on who bought and who sold. Source: `griffin-2011-tech-bubble`, Key findings; `positioning-and-crowding`, Real example.
- Step 12: the calibrated-model rival (`pastor-2006-nasdaq-bubble`, Key findings and its limit) and the critique of the dating test that the claim file records (Harvey and colleagues 2016, no note of its own, worded as recorded).
- Answer: a chance for a further large rise.

Numbers re-read in their notes: 1792 to 2024 and 1871 to 1938 (goetzmann-2026); 1926 to 2014 (greenwood-2019); mid-1995 (phillips-2011); March 2000 (griffin-2011); the Fama figures.

Absence and thinness lines tried: step 4 "the library holds no data study of that case" (kept, as in file 1); step 11 (rewritten); "A study of hedge fund holdings" (a second team is held, added).

## 3. `mind/playbooks/detect-capitulation.md`: changed

Audit (M1): not in the sample. Leads: none in either leads file.

Changes:
- Step 6 and the worked example: the old wording put the concentration in small, illiquid, speculative-grade bonds on the herding itself. The card (Boundary conditions, changed since the base) and the `cai-2019-bond-herding` note put it on the price distortion that follows sell herds. Rewritten from the note: herding above the levels reported for shares, sell herds stronger and longer-lasting, distortion worst in those bonds and in the crisis. The worked example adds the card's caution that the study measures selling together, not selling under force (`forced-selling`, Evidence).
- Flash crash contrast: the flat one-seller line contradicted the synthesis (link 7 and link 8) and the `liquidity-cascades` card, both of which now give the first mover as contested. Rewritten from the case `flash-crash-2010` (Who moved first; Timeline; Mechanisms that fired) and the notes `cftc-2015-sarao-spoofing-complaint` and `menkveld-2019-flash-crash-fragmented`. "No funding loop" is now tied to its three grounds.
- Step 3: the fund-outflow result is stated with the corrected measure, as synthesis section 6 has it (`wardlaw-2020-flow-pressure`).

Absence and thinness lines tried: "The map has no card for it and the ledger has no claim" (kept; grep for capitulat over `map`, `ledger/claims`, `cases`, `frontier`, `library` finds only two public-domain open texts; `applications/trading/crowd-patterns-in-markets.md` says the same); "No card gives that number" for climax days (kept; grep for climax finds one open text); "The library holds no data study of that case" (kept); "Neither file tests the story that holders give up late" (kept; the `loss-aversion-model` card now says no source there tests it; grep for disposition effect finds one tier line in the kahneman-1979 note); "No card holds data on leveraged holders facing margin calls" (kept; `absence_check.py` pairs it with the wardlaw note, which states the same gap).

## 4. `mind/playbooks/tell-herding-from-common-information.md`: changed

Audit (M1): not in the sample.

Leads:
- `work/r6-leads.md` (1), old line 63 states the earnings-forecast lean flatly: applied. The Common errors line and the worked example now follow the card: two of the three held tests of direction show a lean away from the consensus, and `kim-2023-do-analysts-herd` reads the opposite.
- `work/r6-o3-leads.md`, line 48 ("label holds, no change needed"): the label holds. The gloss was changed all the same; see Declined.

Other changes:
- Step 7: the same "not absolute" line as in file 1, from the drehmann-2005 note.
- Worked example: source notes linked (welch-2000, jegadeesh-2010, bernhardt-2006, chen-2006); the open-platform test of seeing others' numbers (`da-2020-harnessing-wisdom-crowds`, Method and Key findings, no number given); the laboratory test of the reputational motive (`roider-2016-reputational-herding-lab`); the merger study stated with its result and limits (`kim-2023-do-analysts-herd`).
- Thinness line "One unreplicated study uses them" was true and silent on what the study found. It is the one held test that finds herding in earnings forecasts, so the weights paragraph now says so and holds the earnings-forecast weight loosely.

Absence and thinness lines tried: "none observes one investor copying another" (kept; the `retail-herding` card says the same of its sources); "no replication or meta-analysis ... in the library" (kept, scoped to analyst herding; the card's grade paragraph says the same; cipriani-2009 is typed replication but is a laboratory market, not analysts).

## Declined

- `work/r6-o3-leads.md`, tell-herding line 48, "no change needed": not followed for the gloss. The sentence said sorting "is why" the network claim is contested. The `homophily` card and the claim now give two reasons: the cohort method, and held assigned-roommate studies that disagree in sign for weight with no spread of happiness. Synthesis link 5 says the same. The label is untouched.
- Not added, as outside an alignment pass: the 40% against 7% crisis result of `greenwood-2022-predictable-financial-crises` in step 4 of the mania playbook; the phase 8 tool names (check 7 of the mind brief), since none of the four playbooks tells the reader how to check a wording.

## Twins for other owners

- `synthesis/unified-model.md:122` (advisory, not a contradiction): the gloss on `informational-cascades` reads "a moving price removes the gain from copying" with no hedge. The claim `lab-cascades-form-but-subjects-under-follow` and the cards now say the limit is not absolute (a 2012 priced experiment recorded in the drehmann-2005 note, no note of its own).

No other twin found. Greps run for the old wording of each corrected fact over `mind`, `exams`, `synthesis`, `applications`, `methods`, `frontier`, `map`, `ledger/claims` and `cases`; `tools/twins.py --slug cai-2019-bond-herding` (60 statements, 8 files, none repeats the old concentration line). `mind/07-failure-modes.md:45` already carries both counts.

## Could not settle

- No publisher page, abstract or PDF was opened today. The SEC staff report returned 403 to the last auditor; the GameStop page facts rest on the case and the SEC note as signed.
- The two sources date the first GameStop jump a day apart (13 January by the SEC closes, 14 January in the Reddit study). The playbook reports the gap and does not resolve it, as the case does.
- `frijters-2019-roommate-health-outcomes` is summed as "against" in step 10 of the herding playbook, after the claim and the synthesis. Its abstract words the result as no significant effect on weight gain; the claim reads its tables as a weak negative link.
- The 2012 priced experiment and the 2016 critique of the dating test have no notes. Both are worded as recorded in a held file and carry no weight.

## Final check

`python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"`: `validate: 0 error(s), 0 warning(s)`.

## Second pass

Date: 2026-12-27. One file, after the skeptic's fail (record `skeptic_r6_p8`, 3 reasons): `mind/playbooks/tell-herding-from-common-information.md`. It stays `draft`, `reviewer_agent` empty, `last_checked: 2026-12-27`. The `r6_p8` record was extended in place (one key). The `skeptic_r6_p8` record was left for the skeptic to replace.

Opened for this pass: `library/bench/roider-2016-reputational-herding-lab.md`, `library/frontier-2020s/kim-2023-do-analysts-herd.md`, the three sibling lines (`analyst-herding` line 59, `reputational-herding` line 45, `analysts-herd-for-career-reasons` line 43), and two abstracts at OpenAlex (`https://api.openalex.org/works/doi:10.1287/stsc.2023.0116`, `https://api.openalex.org/works/doi:10.1080/1226508x.2023.2230984`). Both notes are unchanged since 81371a7.

All three corrections hold against their sources and were applied.

1. Worked example, step 12 (fail): applied as given. The laboratory result is now followed by the 2025 field comparison of award-winning sell-side analysts with runners-up that the roider-2016 note records (Replication and critique): it points the other way, no effect size was read, it has no note of its own (grep for the DOI and the author over `library/` finds only the roider note), and it carries no weight.
2. Same sentence (wording): applied. "Its note found no replication" replaces the wider wording; the note says no replication was found in a Crossref and OpenAlex search on 2026-12-13.
3. Counter-case paragraph (wording): applied. The merger design is now "a natural experiment that changes how many analysts cover a firm", as the kim-2023 note (Method) and the abstract say. Neither says a forecaster is removed or that the cause is unrelated to the firm.

One change beyond the three, same class as point 2: the last sentence of the weights paragraph said the one held merger study "has not been repeated". The kim-2023 note says only that no replication was found. Reworded to "the note found no replication". The skeptic should check this line too.

Could not settle (not a reason to decline): the 2025 abstract states "less likely to herd when they have a high reputation" as the prediction of the author's model, and reports the comparison of award winners with runners-up as "consistent with" the mechanism overall. It does not state the measured direction in so many words. The playbook sentence is worded as what the note records, which is exact. The direction as a measured result rests on the note's reading; the same wording sits in the note and in the three siblings. Request to the librarian: confirm the direction from the paper's text if a copy can be opened, or reword the note to "model predicts, results consistent".

Checks: `python3 tools/wording_check.py --offline --cross --paths mind/playbooks/tell-herding-from-common-information.md`: 0 prose hits, 0 long quotes. Frontmatter parses, 10 keys, none duplicated. `python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"`: `validate: 0 error(s), 0 warning(s)`. No other file touched.
