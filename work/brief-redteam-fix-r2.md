# Red-team round 2: fixing and signing (addendum to `work/brief-redteam-fix.md`)

Read `work/brief-redteam-fix.md` first; its rules 1 to 8 hold except where this file differs. Today is 2026-12-30. Git is read-only for you (`git diff`, `git log`, `git show`). Round 2 is the last round. **No new sweep, no new library notes.** Repair what is listed and nothing else.

## Owner

1. **Your work list** is `work/redteam-fix-r2-<part>.md`. Each entry gives the finding and the auditor's correction, sometimes a second look; the named audit part file holds the full evidence. A second look's correction wins over the auditor's; the source wins over both. Open the note, card, case or page the correction rests on and write the sentence from it. If a correction is wrong against its source, decline it with the evidence.
2. **FAIL** entries: repair every point of the finding. **MINOR, wrong fact only** entries: correct only the statement that is wrong. Leave the wording, hedge and cross-reference extras in that entry alone.
3. **Do not touch the generated "Cited by" line** under "Cards that depend on it" (rule 9's last sentence is void). **Do not run `tools/build_index.py` or `tools/dependents.py`.** Finish with `python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"` (other agents' files may show; yours must not).
4. **Record.** Each changed file: `status: draft`, `reviewer_agent:` cleared, `last_checked: 2026-12-30`, one record `redteam_fix_r2: {date: 2026-12-30, changed: "<one clause per change, own words, no old wording>"}`. Never duplicate a YAML key; keep earlier records. For a multi-unit file (manual, exam) one record for the file.
5. Edit only your files. A place in another file that repeats the same **wrong fact** goes in your return under twins (path:line, what is wrong, the corrected fact). Do not hunt for anything else.
6. A grade change is never yours alone: report it with the rule and the sources. (Claims: the skeptic may regrade under `CLAUDE.md` and reports it.)
7. Never work around a 403, a captcha or a bot check, and never reach a refused page by a second route: say "not opened" and narrow the sentence. Use a private scratch folder `<scratchpad>/fix-<part>/`.

Write `work/redteam-fix-r2-<part>-report.md`: per unit, what changed and the source it was written from; corrections declined, with evidence; twins; outside finds; grade doubts. In files under `work/`, write slugs in backticks, not as wikilinks.

## Second key

You did not write the change. `git diff HEAD -- <path>` shows it (or `git log -p -1 -- <path>` if the orchestrator has already committed it). Claims are signed by the librarian; every other file by the skeptic.

1. Each finding in the work list: cured from the source, or rightly declined. Not over-corrected.
2. Each changed or added sentence against what it rests on (the note; the abstract by DOI where the note is thin or the sentence is strong): direction, design, sample, number with unit, hedge.
3. A grade word or an absence line beside the change that the change makes stale. The grade against the rule where evidence was added.
4. `python3 tools/wording_check.py --offline --cross --paths <path>`.

- **pass** or **minor** (wording only, fixed in place): `status: verified`, `reviewer_agent: skeptic` (`librarian` for claims), `last_checked: 2026-12-30`, one record `skeptic_redteam_r2` (`librarian_redteam_r2` for claims) `: {date: 2026-12-30, checked: "<what you compared>", verdict: pass|minor}`.
- **fail**: leave `draft`; give the exact correction with its source. The owner fixes once; you check again.

Append your findings to the part's report under "Second key". Finish with `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`.
