# Phase 8, step 5, R6: synthesis, exams, mind, methods (owners fix, skeptic signs)

Read `CLAUDE.md`, `HANDOFF.md` section 4 (W27, W34, W40, W48 to W55), `work/brief-redteam-fix.md` (rules 1 to 7 apply unchanged) and the last section of `work/brief-carryback.md` ("where the misses were"). Date: 2026-12-27. Git is read-only for you: `git diff`, `git log`, `git show` only. **Do not run `tools/build_index.py`** (the orchestrator runs it between batches). Touch only the files in your task message: other agents edit other files at the same time.

## Why

Red-team round 1 failed on one class: **a file that is behind the library.** These four folders are written from the cards, claims, cases and frontier files. Those were all swept and re-signed since (R1 to R5: 686 files changed), and today 14 new source notes were added and the files they touch were updated, some with new grades. Your files have not been swept yet. Round 2 of the red-team is the last round, and `synthesis/unified-model.md` is always in its sample.

## Owner (theorist: synthesis, exams, mind; modeler: methods), per file

1. **Audit findings.** Synthesis: the 10 defects S1 to S10 in `work/redteam-r1-F1.md`. Mind and methods: `work/redteam-r1-M1.md` (failed units and the observations on passed units). Exams: `work/redteam-r1-A1.md` (failed and minor questions, and "Finds outside the sample"). Apply each from the source it rests on, not from the auditor's wording. Decline a wrong finding with evidence.
2. **Leads.** Your file's section in `work/r6-leads.md` (124 leads from R1 to R5) and in `work/r6-o3-leads.md` (what the 14 new notes and today's grade changes alter). Leads are not sources: the note, card, claim, case or frontier file **as it stands today** wins, and a lead may already be done.
3. **Read the file against the repo as it stands today.** For every card, claim, case, frontier file and note your file links:
   - the grade label beside the link, and every sentence that calls it solid, contested, dead or a hypothesis, equals today's grade (`python3 tools/validate.py | grep -i labelled`; `ledger/changelog.md` rows dated 2026-12-27; read for labels the validator cannot see);
   - `git diff --stat <BASE> -- <path of the linked file>` (BASE is in your task message: the state your file was last checked against) shows whether the linked file changed since. For each one that changed, read its diff and make your sentence agree where it depends on a changed line. Do this for every linked card, claim, case and frontier file; for linked notes do it where your sentence states a number, a design or a "replicated / not replicated" fact from the note.
   - a gloss after a grade ("contested: one lab", "contested: correlational only") must be the limit the card or claim gives today.
4. **Absence and thinness lines.** Every "no study", "untested", "unknown", "never measured", "only one", "the one", "first", "no independent", "no replication", "no card", "no case", "no note" line in the whole file is tried: grep `library/`, `map/`, `ledger/claims/`, `cases/`, `frontier/` for the topic, the slug and the first author, and read the "Replication and critique" section of the cited note. A line a held file answers is rewritten to what the repo holds.
5. **Numbers.** Any number you touch or that sits in a sentence you change is re-read in its `verified: true` note or its case.
6. **Mind files only:** also the nine checks of `work/brief-mind-final.md`, against `synthesis/unified-model.md` as corrected and signed today. **Exams only:** each model answer must agree with the cards, claims, cases and notes it cites as they stand today; a question whose premise a grade change has overturned is rewritten, not deleted (the bank stays at 100 questions, 20 per file). **Methods only:** worked figures and commands must match the tools and notes today (`python3 tools/<tool> --help`); known stale lines are named in `work/r6-leads.md`.
7. **Rules.** No new library notes; an outside find is named without weight or the sentence is narrowed with `(searched: ...)`. No buy or sell instruction. Honest persuasion only. Own words: `python3 tools/wording_check.py --offline --cross --paths <file>`.

A file you change: `status: draft`, `reviewer_agent:` cleared, `last_checked: 2026-12-27`, one frontmatter record `r6_p8: {date: 2026-12-27, changed: "<the changes, one clause each, no old wording>"}` (never duplicate a YAML key; keep earlier records). A file that needs no change keeps its status; say so in your report with what you checked.

Write `work/r6-<part>.md`: per file, each audit finding and lead as applied, already done, or declined with evidence; the linked files whose diffs you read; absence lines tried (kept or rewritten); anything you could not settle. Finish with `python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"`.

## Skeptic, second key, per changed file

You did not write the change. `git diff <BASE> -- <path>` shows it.

1. Each changed or added sentence against the note, card, claim or case it rests on; against the abstract by DOI where the note is thin or the sentence is strong. Direction, design, sample, number with unit, hedge.
2. Each audit finding for the file (F1, M1 or A1) and each lead in `work/r6-leads.md` and `work/r6-o3-leads.md`: cured, already done or rightly declined; not over-corrected.
3. Whole file, not only the changed lines: every grade label and grade word equals today's grade; every absence and thinness line tried by grep over `library/`, `map/`, `ledger/claims/`, `cases/`, `frontier/`. This is the class that failed.
4. The four places of `work/brief-r5-frontier.md`, section "Added 2026-12-27", for the cards and claims the file leans on most: a held study that contradicts a sentence of this file and is not carried is a fail.
5. Synthesis only: checks 1, 4, 5, 7, 8 and 10 of `work/brief-synthesis-attack.md` over the whole file. Mind only: no contradiction with the synthesis as signed. Exams only: every changed model answer against today's cards and claims.
6. `python3 tools/wording_check.py --offline --cross --paths <path>`.

Fail only what would mislead a reader: a false or stale line, a wrong grade word, a missing held item that bears on the file's own statement. A nice-to-have is an advisory.

- **pass** or **minor** (wording only, fixed in place): `status: verified`, `reviewer_agent: skeptic`, `last_checked: 2026-12-27`, one record `skeptic_r6_p8: {date: 2026-12-27, checked: "<what you compared>", verdict: pass|minor}`.
- **fail**: leave `draft`; exact correction with its source. The owner fixes once; you check again.

A file the owner left unchanged: confirm the owner's report by trying its grade labels and absence lines yourself; if you find a defect, fail it with the correction (the owner then edits it). Finish with `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`.
