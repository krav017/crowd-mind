---
description: Run the skeptic's full check on a file or folder
---

Run the skeptic's check on: $ARGUMENTS

1. Act as the skeptic (`.claude/agents/skeptic.md`). You must not be the author of the file.
2. Apply every item of the check in `CLAUDE.md` under "Cross-checking protocol". Re-fetch abstracts when in doubt.
3. Pass, fail or downgrade. Write the `review:` block on failure. Log grade changes in `ledger/changelog.md`.
4. Run `python3 tools/build_index.py && python3 tools/validate.py`.
5. Report: verdict per file, with reasons.
