# Phase 8, step 5, R4: cases and application manuals (analyst fixes, skeptic signs)

Read `work/brief-carryback.md` (steps 1 to 6), `cases/README.md` (procedure 2) and `work/brief-redteam-fix.md` (rules 1 to 7 and 9). No git for the analyst. Date: 2026-12-27 unless the task says otherwise.

## Analyst, per case

1. **Audited cases** (`work/redteam-r1-S1.md`, `-S2.md`): apply every defect, judgement calls (J) included, each written from the source, not from the auditor's wording. If a finding is wrong against the source, decline it with the evidence.
2. **Handed-on twins**: grep the case slug and its sources in `work/redteam-r1-known-lines.md`, `work/redteam-fix-r1-LA.md` (section 8), `work/redteam-fix-r1-LB.md`, `work/r1-resign-results.md`, `work/carryback-cards-*.md`, `work/r2-notes-for-r3.md`, `work/r3-notes-for-r4.md`. Fix each from the note as it stands today.
3. **Carry-back**: `python3 tools/carryback.py --unit <slug> --min-score 5`. Try every thin line and open every candidate. A case takes a held study or report only where it bears on this event or on whether a named mechanism fired in it: a later official report, inquiry, court finding, critique, re-analysis, failed replication of the mechanism study the case leans on.
4. **Mechanism cards and claims**: open each card in `mechanisms` and compare the case's use of it with the card's Claim, grade and counter-evidence as they stand now.
5. **Procedure 2 stays whole**: every Timeline bullet and who-moved-first line keeps its location; every number keeps its report; every absence line ends in `(searched: ...)` and says no more than that search covers.

A case you change: `status: draft`, `reviewer_agent` cleared, `last_checked: <today>`, one record `carryback_p8: {date, added: [<slugs>], thin_lines_changed: <n>}`; an audited case also `redteam_fix_r1: {date, changed: "<one line>"}`. Never a duplicate key.

**Application manuals** (`applications/*/`): only rows whose card, claim or source changed since commit `81371a7` in a way that touches the row's own wording, plus rows named in the twin lists. No buy or sell instruction (rule 7).

## Skeptic, per changed file

`git diff 81371a7 -- <path>`. Each changed sentence against its source at the stated location (open the page, report or note). Every changed Timeline line at its location. Is each audit finding cured and not over-corrected? Try every absence line that is left. `python3 tools/carryback.py --unit <slug> --min-score 5`: a remaining candidate that bears on the event and is not carried is a fail. Grade labels equal today's grade. `python3 tools/wording_check.py --offline --cross --paths <path>`.

- **pass** or **minor** (wording only, fixed in place): `status: verified`, `reviewer_agent: skeptic`, `last_checked: <today>`, record `skeptic_carryback_p8: {date: <today>, checked: "<what you compared>", verdict: pass|minor}`.
- **fail**: leave `draft`, exact correction with its source.

Finish with `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`.
