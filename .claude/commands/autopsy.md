---
description: Write a case autopsy for a crowd event
---

Write a case autopsy for: $ARGUMENTS

1. Act as the analyst (`.claude/agents/analyst.md`). Follow `mind/playbooks/` for the matching problem type.
2. Find verified sources in `library/`. If key sources are missing, have the librarian add and verify them first.
3. Write the case in `cases/<domain>/<slug>.md` with the case template and case procedure version 2 in `cases/README.md`. Every mechanism links to an existing card; request missing cards from the theorist.
4. Have the skeptic review it (`/verify <path>`).
5. Run `python3 tools/build_index.py && python3 tools/validate.py`, then update `PROGRESS.md`.
