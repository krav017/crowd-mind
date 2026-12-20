---
id: sign-r6
type: note
title: Skeptic signing brief for librarian-changed notes (2026-12-20)
status: draft
author_agent: orchestrator
reviewer_agent:
last_checked: 2026-12-20
---

# Brief: sign librarian-changed notes

Today is 2026-12-20. Repo /home/user/crowd-mind. Do not run git (not even git status). Work in your own uniquely named scratch subdirectory under /tmp/claude-0/s/111493159849/scratchpad/.

SCOPE FREEZE (owner decision 2026-12-20): no new library notes are written. If a note needs a source the library does not hold, narrow the sentence to what is held; do not ask for a new note.

You are the skeptic. Each note in YOUR LIST is `status: draft` because the librarian changed it on 2026-12-19 (full-text extension under a `librarian_fix_r6s` block, a wording rewrite under `librarian_wording_r6b` / `review_wording_r6`, or both) or because it failed an earlier check. Diffs of the wording changes are in `work/gate5/wording-r6-diff.md` and `work/gate5/wording-r6b-diff.md`. The sweep reports that triggered the full-text extensions are `work/gate5/sweep-r6-g1.md`, `-g2.md`, `-g3.md`.

For each note:
1. Read the whole note and every review / fix block. Know what changed.
2. Re-fetch the record (Crossref or OpenAlex API for the DOI; arXiv; publisher or repository page). Title, authors, year, venue match; `verified_via` returns the record.
3. For every number, date, design detail and statement that was added or changed: open the page the note names (full text, PMC efetch, arXiv HTML, PDF) and confirm it at that location. A number not on an opened page is a fail of that line. For PDFs: count characters per page, read near-empty pages by eye, search with line breaks removed, then with spaces and hyphens removed.
4. Own words: no run of 7 or more consecutive words shared with the abstract or the passage the note paraphrases (titles and number strings exempt); at most one quote under 15 words.
5. `evidence_type`, `independence_group`, `access` are right.
6. Grep the slug across frontier/, map/, ledger/, cases/, applications/, exams/, mind/. List every citing sentence the change makes stale or false, with file:line and the fix. Do NOT edit those files; report them.

Verdicts:
- pass: set `status: verified`, `reviewer_agent: skeptic`, `last_checked: 2026-12-20`, and add a frontmatter block `review_r6sign:` {date, verdict, opened (URLs with HTTP status), checked (what you confirmed)}.
- minor, mechanical only (a locator, a typo, a word cut that narrows): fix in place, record it in `review_r6sign`, and sign verified.
- anything that needs new or changed substance (a new number, a new sentence, a changed claim): do NOT write it yourself. Leave `status: draft`, write `review_r6sign` with verdict fail, the exact line, the source location and the fix, and report it for the librarian. (Second-key rule: skeptic substance edits need a librarian countersign; it is cheaper for the librarian to make them.)

No duplicate YAML keys: check each edited file with a strict loader (PyYAML with a duplicate-key check). Never solve bot challenges, never spoof a user-agent, never request web-archive copies. Use a generic client name. If a page will not open, say so.

At the end run `python3 tools/build_index.py` and `python3 tools/validate.py` (0 errors required; report any error that is not yours).

## Return
A table: note, verdict, one line. Then per fail: the line, the location, the fix. Then the list of stale citing sentences (file:line, what is wrong, the fix). Then anything you could not open.
