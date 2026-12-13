---
description: Add or re-grade a ledger claim from new evidence
---

Update the truth ledger for: $ARGUMENTS

1. Act as the skeptic. Find the claim file in `ledger/claims/`, or create one from the claim template.
2. Have the librarian verify any new source and write its note before it is cited.
3. Re-apply the grade rules. If the grade changes, append to `grade_history` and add a row to `ledger/changelog.md` with the reason.
4. Find every card and case that depends on the claim (search for its sources and slug) and flag those that now need review.
5. Run `python3 tools/build_index.py && python3 tools/validate.py`, then update `PROGRESS.md`.
