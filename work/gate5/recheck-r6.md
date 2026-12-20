---
id: recheck-r6
type: note
title: Skeptic recheck brief for theorist and analyst fixes (2026-12-20)
status: draft
author_agent: orchestrator
reviewer_agent:
last_checked: 2026-12-20
---

# Brief: skeptic recheck of fixed files

Today is 2026-12-20. Repo /home/user/crowd-mind. Do not run git. Scratch: your own subdirectory under /tmp/claude-0/s/111493159849/scratchpad/.

SCOPE FREEZE (owner decision 2026-12-20): no new library notes. A sentence that needs a source the library does not hold must be narrowed, with an outside study named only as an outside find and a `(searched: ...)` record. Do not fail a file for lacking a note the freeze forbids; fail it if it says more than the library holds.

Each file in YOUR LIST is `status: draft` with a `theorist_fix_r6` (or `analyst_fix_r6`) block. The findings it answers are in `work/gate5/r6-fixlist.md`, the sweep reports `work/gate5/sweep-r6-g1.md` to `-g4.md`, and `work/gate5/sign-r6-results.md` / `librarian-r6-results.md`. The fixer's own summary is in `work/gate5/theorist-r6-results.md`.

For each file:
1. Every finding assigned to it is resolved, or narrowed with a stated reason. List any not handled.
2. Every changed sentence: open the cited note at the location given; number, sign, unit, scope and direction match. Cited notes are `verified: true` and `status: verified`.
3. For a hypothesis file, the reopen bar still holds: located tested section; genuinely untested claim (grep the library with three term sets for a direct test); window in the hypothesis sentence; numbered one-sided Confirms with Refutes as every other result; not-run precondition; power with labelled assumptions, recomputed if an input changed (re-run the arithmetic); Searched section; Current grade says what each near-test changes; grade `hypothesis`.
4. Every Unknown or absence statement touched ends in "(searched: ...)" and is no wider than the search; PDF rule: count characters per page, read near-empty pages by eye, search with line breaks removed.
5. Twins: grep the same study or claim in frontier/, map/, ledger/, cases/. Report disagreements with file:line (do not edit other files).
6. Own words; no 7-word run shared with a source.

Verdicts:
- pass: `status: verified`, `reviewer_agent: skeptic`, `last_checked: 2026-12-20`, block `recheck_r6:` {date, verdict, checked, opened}.
- minor, mechanical (locator, typo, a cut that narrows): fix in place, record in `recheck_r6`, sign verified.
- fail (a false or untraceable statement, a finding not handled, a broken reopen bar, or a fix that needs new substance): leave draft, write `recheck_r6` with verdict fail, the exact sentence, the location and the fix needed. Do not write substance yourself; the owner fixes.

No duplicate YAML keys (strict loader). No bot workarounds, generic client name. Run `python3 tools/build_index.py` and `python3 tools/validate.py` at the end (0 errors; report errors that are not yours).

Return: table (file, verdict, one line); per fail the sentence, location and fix; twins outside your list (file:line).
