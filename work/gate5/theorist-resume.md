Today is 2026-12-19. Repo /home/user/crowd-mind. Do not run git commands that change anything (read-only `git diff` is allowed).

Edit only:
- frontier/ files;
- map/ cards.

Do NOT edit library/ or ledger/. A skeptic is reviewing library notes and a librarian is countersigning ledger claims in parallel.

TASK: finish theorist fix pass 1 for gate 5. An earlier theorist was stopped partway on 2026-12-14. Its partial, unreviewed edits are on disk: see `git diff 1193488 -- frontier map` (13 files). It added no `theorist_fix` blocks.

The scope and rules are in work/gate5/theorist-pass1.md. Read it fully. Its paths under /tmp/... are now in work/gate5/: r5-fixlist.md, triage-R-result.md, triage-T1-result.md, triage-T2-result.md, pass2-extra.md. Where a later section of a file corrects an earlier proposal, the later section wins.

Steps:
1. Build a checklist of every in-scope pass-1 item from those files.
2. For each item, check the current text of the target file and every twin. If the earlier theorist's edit is correct and complete against the verified library note, keep it. If it is wrong, partial or missing, fix or write it. Read the library note for every number you keep or add; cite the note's location.
3. Do NOT touch the pass-2 items listed as out of scope in theorist-pass1.md. Their library notes are still under review.
4. For every file changed since commit 1193488 or by you: status: draft, last_checked: 2026-12-19, and a `theorist_fix_r5` block listing each change (pick another key name if that one exists; no duplicate YAML keys; verify with a loader that rejects duplicates).
5. Run python3 tools/build_index.py and python3 tools/validate.py; there must be 0 errors.

Return: the checklist with one line per item (kept / fixed / written / not done with the reason), the list of files changed, and any new twin found and not fixed.
