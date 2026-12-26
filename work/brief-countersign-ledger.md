# Phase 8, step 3: librarian countersign of draft ledger claims

Read `CLAUDE.md` (two-key rule: the skeptic writes the ledger, so a different agent signs; cross-checking protocol; evidence grades) and HANDOFF.md W34, W49, W55. You do not run git except the read-only `git diff ebc3b01 -- <path>` and `git show ebc3b01:<path>`. Use today's date. You are the librarian: you know the source notes, and your check is whether each claim says what the library holds.

List: `grep -l '^status: draft' ledger/claims/*.md`. Every one was changed by the skeptic in phase 8 (records `skeptic_fix_p8`). Commit `ebc3b01` is the state before phase 8.

For each claim that existed at `ebc3b01`:
1. `git diff ebc3b01 -- <path>`. Read every changed sentence.
2. Check each changed sentence against the library note it cites as the note stands today: numbers, units, direction, design, who found what, and whether a later item is described as what it is. For a number or a "no study" line open the note; where the note is thin, open its abstract by DOI (OpenAlex or Crossref). Never work around a 403 or a bot check.
3. `supporting` and `opposing` lists: every slug exists and is `verified: true`; a source listed as support does support the claim as worded.
4. Grade: does it follow the rule in CLAUDE.md, counted in independent units (the validator's solid rule uses `independence_group` and `shares_authors_with`)? If you think a grade is wrong, do not change it: fail the claim and say why. The lower grade stands until settled.
5. A grade change needs its `grade_history` row with date and reason.
6. `python3 tools/wording_check.py --offline --cross --paths <path>`: no real copied run.

The three claims new in phase 8 have no version at `ebc3b01` and get the full check from scratch (every sentence against its notes, grade, lists, "What would change the grade" names a real, checkable test): `consistent-minorities-convert-private-judgment`, `two-systems-fast-and-slow`, `time-ordered-feed-leaves-affective-polarization-unchanged`.

Verdict per claim. Pass: `status: verified`, `reviewer_agent: librarian`, `last_checked: <today>`, record `librarian_countersign_p8: {date: <today>, checked: "<what you compared>", verdict: pass}`. Minor (a wording slip you fix in place with no change of substance; say what): same with `verdict: minor`. Fail: leave `draft`, record `verdict: fail` with the reasons, and write the exact correction in `work/countersign-ledger-fails.md`. Do not fix substance yourself.

Write the signature fields with the Edit tool, one claim at a time, each record stating what you compared for that claim.

Do not edit any file outside `ledger/claims/` and your fails file. Finish with `python3 tools/build_index.py && python3 tools/validate.py` (0 errors).

Final message under 150 words: claims signed (pass, minor), claims failed with one line each, any grade you dispute, anything unread.
