# Phase 8, step 4: the skeptic's attack on the synthesis

Read `CLAUDE.md` (cross-checking protocol, evidence grades, rules 1 to 9), HANDOFF.md W27, W30, W48 to W55, and `work/brief-synthesis.md` (what the file was asked to be). You do not run git. Use today's date. You do not edit `synthesis/unified-model.md` in this task; you write an attack file. The theorist fixes; a skeptic signs afterwards.

`synthesis/unified-model.md` is the main deliverable of the repository: the one file a reader takes away. Attack it as the reader's advocate and as the adversary of every claim in it. Your part of the file is given in your task message.

For every sentence in your part:

1. **Grade labels.** Each `[[slug]] (grade)` must equal the `grade:` in that card's or claim's frontmatter today. Run `python3 tools/validate.py | grep -i labelled`, and also check by hand: the validator reads only labels in the standard form.
2. **Gloss after the grade.** A clause such as "(contested: the core process is inferred from outcomes, never measured)" must be what the card itself gives as its limit (Boundary conditions, Best counter-evidence, or its grade paragraph). A gloss the card does not support, or one that is weaker than the card's own strongest counter-evidence, is a defect.
3. **Claims about what a card says.** Open the card: Claim, Mechanism, Boundary conditions, Best counter-evidence. The synthesis sentence must not say more than the card, and must not turn a contested mechanism into a flat fact.
4. **Numbers.** Every number, unit, sample size, date and comparison is checked against the cited library note (which must be `verified: true`), and, when the note is thin or the sentence is strong, against the abstract re-fetched by DOI (OpenAlex or Crossref). The number must be attached to the right group, outcome and direction. Never work around a 403 or bot check; a figure you could not re-open is listed as "not re-opened", not failed.
5. **Case tests.** Open each cited case. Does the case say what the synthesis says it showed (supported, mixed, against)? Is the detail in the case, with a located citation there? Does the case list or name that mechanism? A case test the case does not support is a defect.
6. **Dead and contested.** Nothing graded `dead` may work as a mechanism anywhere. A `hypothesis` must be named as a guess with a test. A `solid` label must not be stretched beyond the narrow claim that is solid.
7. **Absence lines.** Every "no card", "no case", "no study", "never measured", "not shown" line: grep the repo (map, cases, library, frontier) for a file that answers it (`python3 tools/absence_check.py` logic). A contradicted absence line is the defect class that failed gate 5.
8. **Frontier bins.** Compare with `frontier/review.md` as it stands: nothing promoted, nothing in the wrong bin, each test link exists and says what is claimed.
9. **Rules.** No buy or sell instruction (rule 7). Persuasion rows use real proof only (rule 6). No run of 7 or more words from a source (`python3 tools/wording_check.py --offline --cross --paths synthesis`). Plain writing.
10. **Stale state.** Sentences about today's repo state (counts, what is in re-sign, forecasts) must be true now: check with `python3 tools/stats.py`, `ledger/LEDGER.md`, `forecasts/log.csv`.
11. **What is missing or misleading for the reader.** A link whose strongest rival or counter-evidence in the cards is left out; a table cell that would mislead someone acting on it; a section that does not let the reader explain, predict or act. Keep this to concrete, fixable points.

Write `work/synthesis-attack-<part>.md`: a table of defects, each with: line (first six words of the sentence), class (label, gloss, overclaim, number, case, absence, bin, rule, stale, missing), what the card, note or case actually says with its location, and the exact replacement sentence or cut. Then a short list of what you checked and found right (counts only), and anything you could not check.

Severity: mark each defect `must-fix` (wrong fact, wrong grade, unsupported claim, contradicted absence, rule breach) or `should-fix` (clarity, omission). Do not pad: a clean sentence is not listed.

Final message under 200 words: sentences checked, defects by class and severity, the three worst, anything unread.
