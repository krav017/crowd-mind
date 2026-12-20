# Phase 8, step 2: re-sign of draft library notes (skeptic)

Read `CLAUDE.md` (cross-checking protocol; rules 1 to 3) and HANDOFF.md W34, W44, W50, W55. You do not run git except the read-only `git diff ebc3b01 -- <path>` and `git show ebc3b01:<path>`. Today is 2026-12-20.

Every library note with `status: draft` in your letter range was verified before today and was changed today by a librarian in the phase 8 sweep. Commit `ebc3b01` is the state before any of today's library edits. Your job is the second key on today's changes, note by note.

List your notes: `grep -l '^status: draft' library/*/<letters>*.md`. For each:
1. `git diff ebc3b01 -- <path>`. Classify each changed line.
   - Rewording (record `librarian_wording_p8`): the new sentence must say exactly what the old one said: same numbers and units, names, dates, direction, comparison group and hedges; nothing added, nothing dropped. Where the old sentence and the new one differ in meaning, the abstract decides: `python3 tools/wording_check.py --offline --notes <slug>` confirms the cache has the text; re-fetch the abstract (OpenAlex or Crossref by DOI) to read it.
   - Substance (record `librarian_fix_p8`, or a new or changed sentence under "Replication and critique", a new wikilink, a corrected figure, `shares_authors_with`, `independence_group`): check it against the linked note Y and, for any number or design fact, against the abstract or page of the source it describes. A later item must be described as what it is (replication, failed replication, critique, reply, correction, reanalysis) and with the finding Y's note or abstract states.
   - Stored old wording replaced by a pointer: nothing to check.
2. `python3 tools/wording_check.py --offline --notes <slug>` must show 0 prose hits and 0 quote-rule hits.
3. The frontmatter must parse and keep every required field.
4. Verdict. Pass: set `status: verified`, `reviewer_agent: skeptic`, `last_checked: 2026-12-20`, and add the frontmatter record `skeptic_resign_p8: {date: 2026-12-20, checked: "<what you compared>", verdict: pass}`. Minor (a wording slip you fix in place without changing substance; say what): same, `verdict: minor`. Fail (meaning changed, a number moved, an unsupported addition, a later item mis-described): leave `draft`, add `skeptic_resign_p8` with `verdict: fail` and the reasons, and list it in `work/resign-<part>-fails.md` with the exact correction needed. Do not fix substance yourself (W34).
5. A note that is new today (no version at `ebc3b01`) gets the full from-scratch source check: record confirmed by a fetched page, every number and design fact against the opened text, later items searched.

Work through all notes in your range; batch the mechanical parts with a script, but read every changed sentence yourself. Do not edit notes outside your range or any file outside `library/`. Finish with `python3 tools/validate.py` (0 errors).

Final message under 150 words: notes re-signed (pass, minor), notes failed with one line each, anything you could not check.
