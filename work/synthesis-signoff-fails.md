# Synthesis sign-off, phase 8 step 4: fails

Date: 2026-12-26. Reviewer: skeptic. File: `synthesis/unified-model.md` (302 lines, as edited after `0e77b38`).

Verdict: **fail**. Two absence lines are answered by notes the library already holds (HANDOFF class W48). Both were written by the attack fixes. Two more items are internal tensions between sections; they are should-fix and would not fail the file alone.

Everything else passed: 68 of the 70 attack fixes are in the file and right against the card, note or case they rest on. The seven overrides (S1, S13, B2, B3, B11, B25, B29) are all decided for the file. `validate.py` prints nothing for the file and `wording_check.py --offline --cross --paths synthesis` gives 0 prose hits.

Line numbers are those of the file today.

## F1. Fail. Absence line answered by a library note (fix of B5)

- **Where.** Section 8, Unknown, line 258.
- **Text now.** "The path from a post to a withdrawal in a bank run: no study in the library sets posts against withdrawals, and no test is proposed."
- **What the library holds.** [[cookson-2026-social-media-bank-run]] (`verified: true`, status verified), Method: it relates each bank's Twitter exposure before the run to stock losses and to deposit outflows in the first quarter of 2023. Key findings: prior Twitter exposure combined with classic run risk predicts more severe runs and larger deposit outflows. That is a study that sets posts against withdrawals. The case [[silicon-valley-bank-run-2023]] cites it for the same point.
- **What the review says.** `frontier/review.md`, section 4, Unknown (line 744): three measured orders in time come near the path and none sets posts against withdrawals; the Twitter study's deposit outflows are quarterly and compared across banks. The review's absence is scoped to an order in time. The synthesis dropped that scope.
- **Exact correction.** Replace the sentence with:

  "The path from a post to a withdrawal in a bank run: no study in the library orders posts against withdrawals in time. The one that relates Twitter exposure to deposit outflows uses quarterly outflows compared across banks ([[cookson-2026-social-media-bank-run]]). No test is proposed."

  Keep the on-chain sentence that follows as it is.

## F2. Fail. Absence line answered by a library note, and counter-evidence left out (fix of S18)

- **Where.** Link 3, Predicts, line 59.
- **Text now.** "The drop with one dissenting ally is the textbook prediction; the library holds no independent test of it."
- **What the library holds.** [[mori-2010-asch-without-confederates]] (`verified: true`, status verified, evidence type replication), Key findings: with sincere majorities, whether the majority was unanimous made almost no difference to how often the minority conformed, which the note says contradicts Asch's unanimity result. The card [[normative-conformity]], Best counter-evidence, says the same and calls unanimity the best-known moderator. The claim [[conformity-under-ambiguity-and-unanimity]], Why this grade, gives this as the reason unanimity is not confirmed. So the library holds one independent test, and it went against the prediction. What the library lacks is an independent confirmation (the claim's own change rule asks for a test from another lab "that finds a dissenter cuts yielding").
- **Exact correction.** Replace the sentence with:

  "The drop with one dissenting ally is the textbook prediction. The library holds no independent confirmation of it, and the one independent test, with sincere majorities, found that unanimity made almost no difference ([[mori-2010-asch-without-confederates]])."

- **Twin, not mine to edit.** `mind/03-mechanism-selector.md`, line 106, states the same prediction with no limit ("Agreement drops on a private ballot or when one ally dissents"). The theorist should bring it into line in the same pass.

## F3. Should-fix. A falsifier that the file's own evidence may already meet

- **Where.** Link 7, line 110: "**Breaks if.** Attitudes move with exposure at scale; ..."
- **Tension.** Section 1, item 8, says an attitude shift is shown once, for issue views. Link 7, Evidence (line 97), reports that switching X's ranked feed on moved an index of policy and current-event views by 0.12 s.d. in a field experiment. "At scale" does not say whether that result meets the condition. Link 2 handles the same situation in the open ("already leans toward the second"). Link 7 does not. The sentence predates the attack; the Evidence line around it changed.
- **Exact correction.** Replace the first clause with:

  "**Breaks if.** A ranking change moves attitudes by clearly more than the one small shift on record above (0.12 s.d., issue views only), in more than one independent experiment; prices fail to recover when forcing ends; or injuries come before pressure."

  If the theorist means a different condition, state it, and say whether the X result counts toward it.

## F4. Should-fix. "Forecastable" set against "never measured"

- **Where.** Section 6, Forecastable, line 203: "Conditions near tipping. Say "near", and give a wide range: ..."
- **Tension.** Section 1, item 5 (no study in the library measured thresholds in a real crowd beforehand), the regimes table (observables "none tested prospectively") and section 9 (no threshold was measured before the event in any of the 40 cases) all say the input this forecast needs has never been measured ahead of an event. A reader of section 6 alone would not know that.
- **Exact correction.** Replace the bullet with:

  "- Conditions near tipping, in principle only. No threshold was measured beforehand in any case here (section 9). Say "near", and give a wide range: `simulations/threshold/` shows small errors in the spread flip the outcome."

## Noted, no change asked

- Link 9, Capitol: "whose findings were not tested at trial" matches the case file ([[capitol-january-6-2021]], Rival explanations, item 1). The library holds no note on the later criminal trials of the group's leaders, so the synthesis cannot say more. Request to the librarian and analyst: a source note for those verdicts, then a line in the case.
- Section 8, Unknown, synthetic majority: "about 16 points" is the gap between agreeing and opposing threads; there was no cell without comments ([[lewandowsky-2019-science-by-social-media]], Key findings). The line follows the note's own summary. Adding "between agreeing and opposing threads" would make it exact.

## What was compared

- `git diff 0e77b38` for the file, the two attack files and the reply, all 70 defect ids.
- Every changed sentence against the card, claim, case, hypothesis file or source note it names; all 14 rows of the dead table against the claim file or the note; the bins against `frontier/review.md` sections 2 and 4 to 11 as they stand today.
- Abstracts re-fetched at OpenAlex for 18 sources: Tiratelli 2021, Rubin 2005, Wolf 2025, Beaman 2021, Ziegelmeyer 2013, Agostini 2021, Mlakar 2026, Alexander 2022, van Zomeren 2008, Foxcroft 2015, Capewell 2024, Hölbling 2025, Becker 2019, Gauthier 2026, Everall 2025, Lee 2025, Reintgen-Kamphuisen 2026, Bailey 2022; no retraction flag on any. Greenwood 2019 and Kim 2015 return no abstract at OpenAlex or Crossref; their figures were checked against the notes only.
- Absence lines by grep of `library/`, `cases/`, `map/`, `frontier/` and `ledger/`. Recounts: 15 cards on the Cards lines named in no case; four of five solid cards in no case; 64 of 136 cards in no case's mechanisms list; 12 forecasts, none resolved; the 18 unopened figures (none quoted in the file).
- One full read, start to end, for contradictions between sections.

## To re-sign

Fix F1 and F2 (and F3, F4 if accepted). The skeptic then rechecks the four lines and the twin in `mind/03-mechanism-selector.md`; no full re-audit is needed if nothing else changes.

## Second pass

Date: 2026-12-26. State checked: the file after `9eea0bf`. Verdict: **minor**. The file is signed (`skeptic_signoff_2_p8`).

- F1 confirmed. Line 259 now scopes the absence to order in time and states what the Twitter study does relate, as the note and `frontier/review.md` section 4 have it.
- F2 confirmed. Line 60 says "no independent confirmation" and gives the one independent test and its result, as the note and the [[normative-conformity]] card have it.
- F3 confirmed. The falsifier is stated in units of the X result, and the file says that result does not meet it.
- F4 confirmed. The tipping bullet moved to "Not forecastable" and cites section 9.
- The 10 narrowed lines hold against their cards, notes and cases. None is now too narrow, and none adds an unsupported claim. "Two record a holder under pressure selling" was tried against all ten market cases.
- One fix in place, section 9: "Three notes quoted here ... await a sign-off record" became five. This pass added citations to [[go-2026-coordinated-llm-comments]] and [[kross-2019-counting-emotion-words]], both `verified: true` with `status: draft`.

The twin in `mind/03-mechanism-selector.md` (one-ally line) now carries the same limit.

Still open, not blocking: `validate.py` gives 5 warnings and 0 errors for the file, one for each cited note with `status: draft` (the five named in section 9). They clear when those notes are signed.
