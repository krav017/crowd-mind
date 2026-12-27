# Phase 8, step 5, R5: frontier files (theorist fixes, skeptic signs)

Read `work/brief-carryback.md` (steps 1 to 7), `work/brief-redteam-fix.md` (rules 1 to 7 and 9) and `HANDOFF.md` W48 to W55. No git for the theorist. Date: 2026-12-27 unless the task says otherwise.

## Theorist, per frontier file

1. **Audit findings**: `frontier/review.md` has 11 defects in `work/redteam-r1-F1.md`; the F2 files are in `work/redteam-r1-F2.md`. Apply each from the source. Decline a wrong finding with evidence.
2. **Handed-on twins**: grep the file name in `work/redteam-r1-known-lines.md`, `work/redteam-fix-r1-LA.md`, `work/redteam-fix-r1-LB.md`, `work/r1-resign-results.md`, `work/carryback-cards-*.md`, `work/r2-notes-for-r3.md`, `work/r3-notes-for-r4.md`, `work/r4-notes-for-r5.md`. The library note as it stands today wins over every list.
3. **Carry-back**: `python3 tools/carryback.py --unit <slug> --min-score 5`, every thin line tried, every candidate opened.
4. **Hypothesis files**: is the hypothesis still untested? A held study that ran the proposed test, in whole or part, must be named with its result (W51). The prediction, base rate and test stay checkable and dated.
5. **Theme files and the review** must not disagree with each other, with the cards, or with the ledger grade today.

A changed file: `status: draft`, `reviewer_agent` cleared, `last_checked: <today>`, one record `carryback_p8`. An unchanged file keeps its status.

`frontier/review.md` is swept last, from the corrected theme and hypothesis files.

## Skeptic, per changed file

`git diff 81371a7 -- <path>`. Each changed sentence against its note, and against the abstract by DOI where the note is thin or the sentence strong. Audit findings cured, not over-corrected. Every "untested / unknown / not shown / no study" line in the whole file tried by grep, not only the changed ones: this is the class that failed. `python3 tools/carryback.py --unit <slug> --min-score 5`: a remaining candidate that bears on the file's own statements and is not carried is a fail. Grade labels equal today's grade. `python3 tools/wording_check.py --offline --cross --paths <path>`.

- **pass** or **minor** (wording only, fixed in place): `status: verified`, `reviewer_agent: skeptic`, `last_checked: <today>`, record `skeptic_carryback_p8: {date: <today>, checked: "<what you compared>", verdict: pass|minor}`.
- **fail**: leave `draft`, exact correction with its source.

Finish with `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`.

## Added 2026-12-27, after the card check: where the misses were

The first half of the card check failed 28 of 67 swept cards. In nearly every one, a held study that answers, contradicts or repeats a study of the card sat outside the list the owner looked at. So owners and skeptics both look in four places for every unit:

1. `python3 tools/carryback.py --unit <slug> --min-score 3`, not 5. Read the first lines of each candidate, open those that touch the unit's own statements.
2. The "Replication and critique" section of **every** note the unit cites, including studies recorded there without a note of their own. Word those "the <slug> note records"; they carry no weight on a grade.
3. The sibling files on the same topic: the card, the ledger claim, the frontier file, the case. A study one of them carries and the other lacks is the commonest miss.
4. Every absence or "only one / the one / first / no independent" line in the whole file, tried by grep over `library/`, not only the lines that changed.

Fail (skeptic) only what would mislead a reader: a false or stale line, or a missing held item that bears on the file's own statement or on a study its grade leans on. A nice-to-have is an advisory.
