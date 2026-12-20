# Gate 5 red-team, round 7, the final round (2026-12-20)

Today is 2026-12-20. Repo /home/user/crowd-mind. Do not run git (not even git status). Work in your own uniquely named scratch subdirectory; the session scratchpad is shared between agents.

You are the skeptic running a red-team pass for gate 5 (frontier). A seeded random sample of 30 units was drawn (`random.seed(20261223)`): `frontier/review.md`, 12 other frontier files, and 17 library notes in `library/frontier-2020s/` that review.md cites. YOUR UNITS are in the message that pointed you here. Audit each from scratch, as if it had never been reviewed. Do not rely on its review blocks; they tell you what earlier reviewers checked, not whether the file is right.

The gate passes at 3 fails or fewer of 30 (10%). Six earlier rounds failed at 2 to 4 of 18. The defect classes that caused those fails, in order of frequency:
1. An Unknown or absence statement that a study already recorded in the repository answers (in a library note, inside a note's text, or in another frontier file).
2. A sentence that drifted from its source note after the note was updated (twin drift: review.md, theme, hypothesis, card and ledger claim disagree).
3. A source note that missed a later reply, correction, revision, companion trial or critique.
4. A hypothesis whose claim was already tested, or whose test cannot refute it.
5. An absence claim wider than its search, including PDF text searches that missed a phrase broken across lines or pages that were scanned images.
6. A direct test hidden in the open full text of a source the file already cites, where the note was written from the abstract (round 6).
7. Wording that shares a run of 7 or more words with a source abstract or text (round 6).
8. A twin chain started from a note's paraphrase instead of the opened page (2026-12-20: a "came from" read as a data source in yang-2024 was carried to seven files before a re-read caught it).

Owner scope freeze (DECISIONS.md 2026-12-20): no new library notes are being written. An outside study with no note may be named only as an outside find, never as support. Judge files by the rule above: an outside study that answers an Unknown counts against the file only if the statement claims more than its search, or more than "the library holds no such note".

## For a frontier theme file or review.md
- Every Shown item: open each cited note and check number, sign, unit, location, scope and direction. It needs solid support by the grade rules in CLAUDE.md or a contested label.
- Every Suspected item: evidence stated on both sides, each cited at a location.
- Every Unknown and absence statement: ends in "(searched: ...)"; is no wider than that search; and is not answered by any note in library/ (grep it yourself with at least three different term sets) or by a study named in another frontier file. Run at least one OpenAlex search for each Unknown you judge most exposed; an outside study that answers an Unknown counts against the file only if the statement claims more than "the library holds no such note".
- Twins: pick the claims that also appear in the theme files, hypothesis files, cards and ledger claims and check they agree on number, location and hedge. For review.md, check the hypothesis table against the 24 hypothesis files (status, grade, one-line claim).
- review.md is long. Audit every Unknown and absence statement, every number, and a full read of the sections you are assigned; do not sample within them.

## For a hypothesis file
- The reopen bar: a tested section with located citations; a genuinely untested claim (search the library and OpenAlex for a direct test; if one exists, that is a fail); the window inside the hypothesis sentence; numbered one-sided Confirms with Refutes as every other result; a not-run precondition; power with labelled assumptions; a Searched section.
- Every near-test statement checked against its note at the location given.
- Current grade says what each near-test changes. The grade is `hypothesis`.

## For a library note
- Re-fetch the record (Crossref or OpenAlex for the DOI; arXiv; publisher or repository page) and confirm title, authors, year, venue, and that `verified_via` is a URL that returns the record.
- Check every number and statement in Key findings against the abstract or the full text the note says it read. A number not on an opened page is a fail.
- Search for retractions, corrections, replies, failed replications, later versions and critiques: Crossref `update-to` and relation fields, OpenAlex `is_retracted` and a title screen of citing works, arXiv version history. A missed item that changes what the note may be cited for is a fail; one that does not is minor.
- `evidence_type`, `independence_group` and `access` are right. Own words; at most one quote under 15 words; no 7-word run shared with the abstract or text.
- Then check the files that cite the note (grep the slug): does any sentence say more than the note supports? Report with file:line; a citing sentence that is false against the note is a fail of that citing file only if it is one of the 30 units, otherwise report it for fixing.

## PDF searches
Before any absence claim that rests on a PDF, count extracted characters per page; read by eye any page whose text layer is near empty; search the rest with line breaks removed.

## Verdicts
- `pass`: no defect.
- `minor`: wording, a locator, a missing searched list whose claim is true, a small scope word. Fix it in place and record it.
- `fail`: any false or untraceable number, date, direction or attribution; an Unknown or absence statement answered by a study recorded in the repository or wider than its search in a way that makes it false; a missed retraction, correction, reply or revision that changes what a note supports; a hypothesis already tested or not refutable; a grade the rules do not allow; copied text. When in doubt between minor and fail, ask: would a reader relying on this sentence be misled about what is known? If yes, fail.

Do not soften a verdict because the fix is easy. Do not harden one because the file has failed before.

## What to write
- For a pass or minor: leave or set status: verified, reviewer_agent: skeptic, last_checked: 2026-12-20, and add a frontmatter block under the NEW key `redteam_r7` (verdict, what you opened, fixes made). No duplicate YAML keys; check with a strict loader.
- For a fail: set status: draft, add `redteam_r7` with verdict fail, the exact sentence, the source and location that contradicts it, and the fix needed. Do not fix a fail yourself beyond marking it; the owner fixes it and a recheck follows.
- Edit only your units. Report problems in other files with file:line.

Never solve bot challenges or spoof user-agents. Use a generic client name in requests, never the project name or any personal detail. If a site refuses automated clients, say so and do not work around it. Run python3 tools/build_index.py and python3 tools/validate.py at the end; 0 errors required.

## Return
A table: unit, verdict (pass / minor / fail), one line of reason. Then, per unit: what you opened, fixes made, and for each fail the exact sentence, the contradicting source with location, and the fix. Then problems in files outside your units with file:line, librarian requests, and anything you could not open.
