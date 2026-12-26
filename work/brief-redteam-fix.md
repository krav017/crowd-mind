# Phase 8, step 5: fixing the units that failed the red-team (owners)

Read `CLAUDE.md` and `HANDOFF.md` section 4 (W27, W34, W40, W48 to W55). You do not run git. Use today's date.

Your task message names the results files you work from (`work/redteam-r<round>-<part>.md`). Each lists failed and minor units with evidence and an exact correction. You fix **every failed unit and every minor unit** in your files, in the folders you own. Nothing else in a file changes.

## Rules

1. **Start from the source, not from the auditor's wording (W55).** Open the note, card, case or page the correction rests on and write the sentence from it. If the auditor's correction is wrong against that source, do not apply it: say so in your reply file with the evidence.
2. **Judgement calls are fixed too.** A held study that bears on the unit's claim goes into the unit (for a card: Best counter-evidence or Evidence, with its link added to `sources` only if the note is `verified: true`; for a note: Replication and critique; for a claim: `supporting` or `opposing` and the body). State what the held note says, with its hedges. Do not change a grade yourself: if the added evidence makes the grade doubtful, say so in your reply file (the skeptic decides).
3. **No new library notes** (owner rule; Dutta 2021 was the one exception). An outside find with no note is not cited. Where a line needs it, narrow the sentence to what the library holds and record what was searched. List every outside find in your reply file for HANDOFF.md.
4. **Absence lines.** Any "no study", "untested", "only one", "no independent", "no source note", "no journal version", "not peer reviewed" line you touch or write is tried first: grep `library/`, `map/`, `cases/`, `ledger/` for the topic, the study's slug and first author. Preprint-status lines carry the date they were checked.
5. **Twins (W49).** For every fact you correct, run `python3 tools/twins.py --slug <slug>` and grep for the old wording. Fix the twins in folders you own, from the source. List twins in other owners' folders in your reply file with path, line and the corrected fact (the orchestrator routes them).
6. **Numbers** come from a `verified: true` note or a page you open today. Never work around a 403, captcha or bot check.
7. **Wording.** Own words; no run of 7 or more words from a source (`python3 tools/wording_check.py --offline --notes <slug>` and `--cross --paths <file>`; where the cache holds no text, compare with the abstract by eye). At most one quote per source, under 15 words.
8. **Librarian only:** a duplicate record (two notes for one DOI) is merged into the older slug: carry over anything the newer note adds, delete the newer file, repoint every link (`grep -rl "<slug>"`), and say so. A wrong `evidence_type` or `independence_group` is corrected from the opened record, and every card and claim that counts that note toward `solid` is listed in the reply file.
9. Each file you change: `status: draft`, `reviewer_agent` cleared, `last_checked: <today>`, one frontmatter record `redteam_fix_r<round>: {date, changed: "<one line, no old wording>"}` (never duplicate a key; keep earlier records). "Cards that depend on it" lines that name topics only: replace with the files that do cite the note (`grep -rl "<slug>" map cases ledger frontier mind`), since you are in the file anyway.

## Output

`work/redteam-fix-r<round>-<your part>.md`: per unit, what changed and the source it was written from; corrections you declined, with evidence; twins for other owners; outside finds; grade doubts for the skeptic.

Finish with `python3 tools/build_index.py && python3 tools/validate.py` (0 errors).

Final message under 150 words: units fixed, corrections declined, twins handed on, grade doubts, outside finds.
