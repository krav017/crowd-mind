# Phase 8, step 5, R6t: twins handed on by R6 (owners fix, second key signs)

Read `CLAUDE.md`, `work/brief-redteam-fix.md` (rules 1 to 7 apply unchanged) and `HANDOFF.md` section 4 (W48 to W55). Date: 2026-12-27. Git is read-only for you: `git diff`, `git log`, `git show` only. **Do not run `tools/build_index.py` or `tools/dependents.py`** (the orchestrator runs them between batches). Touch only the files in your part file: other agents edit other files at the same time. Use a private scratch folder (`<scratchpad>/<your part>/`).

## Why

R6 owners and R6 skeptics found defects in files outside their own units and handed them on. Your part file (`work/r6t-<part>.md`) lists your files and, under each, the leads about it. Red-team round 2 is the last round and follows this batch.

## Owner, per file

1. **Each lead, from the source.** A lead is a pointer, not a ruling (W55). Open what the sentence rests on: the note, card, claim or case as it stands today, and the source's own page (abstract by DOI at Crossref or OpenAlex, or the open full text) where the lead turns on what the source says. Then apply it, mark it already done, or decline it with evidence. Never work around a 403, a captcha or a bot check: say "not opened" and narrow the sentence.
2. **Twins inside your files.** When you correct a sentence, grep your own files for the same statement and correct each one. A twin in a file that is not yours goes in your return under `twins_for_others` (path, line, what is wrong, the corrected fact). Do not edit it.
3. **No dependents work.** Leave "Cards that depend on it" sections alone: a tool regenerates them after this batch.
4. **Rules.** No new library notes; an outside find is named without weight, or the sentence is narrowed with `(searched: ...)`. Numbers only from an opened page. No buy or sell instruction. Honest persuasion only. Own words: `python3 tools/wording_check.py --offline --cross --paths <file>`. A grade change needs the grade rule in `CLAUDE.md`; report it under `grade_changes` and the orchestrator logs it.

A file you change: `status: draft`, `reviewer_agent:` cleared, `last_checked: 2026-12-27`, one frontmatter record `r6t_p8: {date: 2026-12-27, changed: "<the changes, one clause each, no old wording>"}` (never duplicate a YAML key; keep earlier records). A file that needs no change keeps its status and its signature.

Write `work/r6t-<part>-report.md`: per file, each lead as applied, already done or declined with evidence, and what you opened. Finish with `python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"`.

## Second key, per changed file

You did not write the change. `git diff HEAD -- <path>` shows it. Claims are signed by the librarian; every other file by the skeptic.

1. Each changed or added sentence against what it rests on; against the abstract by DOI where the note is thin or the sentence is strong. Direction, design, sample, number with unit, hedge.
2. Each lead for the file: cured, already done or rightly declined; not over-corrected.
3. The changed passages' neighbours: a grade word or an absence line the change makes stale.
4. `python3 tools/wording_check.py --offline --cross --paths <path>`.

Fail only what would mislead a reader. A nice-to-have is an advisory.

- **pass** or **minor** (wording only, fixed in place): `status: verified`, `reviewer_agent: skeptic` (`librarian` for claims), `last_checked: 2026-12-27`, one record `skeptic_r6t_p8` (`librarian_r6t_p8` for claims)`: {date: 2026-12-27, checked: "<what you compared>", verdict: pass|minor}`.
- **fail**: leave `draft`; exact correction with its source. The owner fixes once; you check again.

A file the owner left unchanged needs no signature. Finish with `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`.
