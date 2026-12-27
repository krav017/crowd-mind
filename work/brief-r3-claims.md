# Phase 8, step 5, R3: carry-back sweep of the ledger (skeptic writes, librarian countersigns)

Read `work/brief-carryback.md` first: its steps 1 to 5 and 7 apply to claims as they do to cards. Date 2026-12-27 unless the task says otherwise. Git: read-only only.

## Skeptic: per claim in your list

1. **Audit findings.** If the claim is in `work/redteam-r1-K1.md` as fail or minor, apply the finding, judgement calls included, written from the source and not from the auditor's wording.
2. **Handed-on twins.** `grep -n "<slug>" work/redteam-r1-known-lines.md work/redteam-fix-r1-LA.md work/redteam-fix-r1-LB.md work/carryback-cards-*.md work/r2-notes-for-r3.md`: apply every line that names this claim.
3. **Carry-back.** `python3 tools/carryback.py --unit <slug> --min-score 3`. Try every thin line. Open every candidate at score 5 or more, and lower ones that bear on a thin line. Carry in what replicates, fails to replicate, corrects, critiques, extends or limits a listed study, or tests the claim directly: slug in `supporting` or `opposing` (only `verified: true` notes) and one or two sentences in the body, from the note, with its hedges.
4. **Card and claim agree** on what evidence exists. The cards were swept first, so a study the card carries and the claim lacks usually belongs in the claim.
5. **Recount independent units** (`independence_group`, `shares_authors_with`, author lists) for `supporting` and `opposing`, and correct any count the body states.
6. **Grade.** Now decide it, on the evidence as it stands: the rule in `CLAUDE.md`, lower grade when in doubt. Grade doubts are listed in the "Grade doubts" sections of the reply files named above. If the grade moves, add a `grade_history` entry and say so in your result; the orchestrator writes `ledger/changelog.md`. If it does not move, no entry.
7. "What would change the grade" still names a checkable test, and not one that a held study has already run.

A claim you change: `status: draft`, `reviewer_agent` cleared, `last_checked: <today>`, one record `carryback_p8: {date, added: [<slugs>], thin_lines_changed: <n>}`. An unchanged claim keeps its status. Touch only your claims.

## Librarian countersign: per changed claim in your list

Someone else wrote the change. `git diff 81371a7 -- <path>` shows it. Check each changed sentence and each added slug against its note (opened) and, where the note is thin or the sentence strong, against the abstract by DOI. Recount the independent units yourself. Check the grade against the rule. Try every absence line that is left. Run `python3 tools/carryback.py --unit <slug> --min-score 5`: a remaining candidate that bears on the claim and is not carried in any form is a fail. `python3 tools/wording_check.py --offline --cross --paths <path>`.

- **pass** or **minor** (wording only, fixed in place): `status: verified`, `reviewer_agent: librarian`, `last_checked: <today>`, record `librarian_carryback_p8: {date: <today>, checked: "<what you compared>", verdict: pass|minor}`.
- **fail**: leave `draft`, exact correction with its source.

Finish with `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`.
