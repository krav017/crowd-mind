# Phase 8, step 2, item R4: recheck of draft cards, frontier files, cases, manuals and guides (skeptic)

Read `CLAUDE.md` (cross-checking protocol) and HANDOFF.md W27, W30, W34, W49, W50, W55. You do not run git except the read-only `git diff ebc3b01 -- <path>` and `git show ebc3b01:<path>`. Use today's date.

Every file in your list was `verified` before phase 8 and was changed in the phase 8 sweep by its owner (records `theorist_fix_p8`, `analyst_fix_p8`, `modeler_fix_p8` in the frontmatter). Commit `ebc3b01` is the state before those edits. You are the second key on the changes.

For each file in your list:
1. `git diff ebc3b01 -- <path>`. Read every changed sentence.
2. Check each changed sentence against the library note it cites, as the note stands today (all library notes are re-signed). For a number, a date, a design fact or a "no study / untested" line, open the note; when the note is thin, open its abstract (OpenAlex or Crossref by DOI). A fact must start from the source note, not from another file's paraphrase (W55). An absence line must end with what was searched and must not be contradicted by a note the repo holds (`python3 tools/absence_check.py` logic: grep the library for the topic).
3. Grade labels beside links must equal the linked file's grade today (`python3 tools/validate.py | grep labelled`).
4. `python3 tools/wording_check.py --offline --cross --paths <path>`: no prose run of 7 or more words shared with a source. A hit that is a name, a title, a number string or a common phrase is fine; a real restatement fails.
5. Cases: procedure 2 in `cases/README.md` for every changed Timeline bullet and who-moved-first line (located citation, number attributed, absence line with its search).
6. Verdict. Pass: `status: verified`, `reviewer_agent: skeptic`, `last_checked: <today>`, record `skeptic_recheck_p8: {date: <today>, checked: "<what you compared>", verdict: pass}`. Minor (a wording slip you fix in place with no change of substance; say what): same with `verdict: minor`. Fail (wrong fact, unsupported addition, stale grade, contradicted absence line, copied run): leave `draft`, record `verdict: fail` with the reasons, and write the exact correction in your fails file. Do not fix substance yourself (W34).

Do not edit files outside your list. Finish with `python3 tools/validate.py` (0 errors).

Final message under 150 words: files verified (pass, minor), files failed with one line each, anything you could not check.
