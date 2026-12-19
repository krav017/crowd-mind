Today is 2026-12-19. Repo /home/user/crowd-mind. Do not run git commands that change anything.

Edit only frontier/ files and map/ cards. Do NOT edit library/, ledger/ or cases/. In parallel, an analyst is rewriting cases/markets/silicon-valley-bank-run-2023.md and a librarian is adding values to the wolfowicz-2021 note.

TASK: theorist fix pass 2 for gate 5. Pass 1 is finished (17 files, all draft with theorist_fix_r5 blocks). Pass 2 covers the items that waited on library notes; those notes are now all verified.

Read, in work/gate5/:
- theorist-pass1.md: the rules (same rules apply), and its OUT OF SCOPE list, which is now your scope;
- triage-T1-result.md, triage-T2-result.md, triage-R-result.md: the original findings for those items;
- pass2-extra.md: ALL of it. It holds corrections that override the earlier proposals, the twins that pass 1 left for pass 2, and the downstream lines found by the note review of 2026-12-19.

Your items:
1. gen-AI companion bot (kirk-2025-relationship-seeking-ai) and its review.md twins (s5 and s7); add kirk-2025 to the searched list.
2. movements platform bans (thomas-2023-disrupting-hate-deplatforming, mccabe-2024) and the superspreader hypothesis: add thomas-2023 as the nearest test in hypothesis-superspreader-supply-substitution and in the misinformation theme grep list; fix the stale rathje "no note" record there.
3. movements and review.md radicalization acts (wolfowicz-2021), with the corrected wording (12 behaviour-only studies plus 9 survey samples with self-reported radical violence; 33 factors, 137 effect sizes; mostly not prospective).
4. collective-intelligence adaptive networks and feedback (almaatouq-2020), and the "719 and 702" line.
5. crowd-safety deployed-system Unknown and its review.md s9 twin (bhargavan-2026: title-only record); hypothesis-oscillation-onset-warning Searched line.
6. misinformation per-user concentration outside the US (altay-2026: use the pass2-extra wording; do NOT say "7 non-US studies") and its review.md s12 twin.
7. misinformation share of AI-written falsehood (dahlke-2026) and its review.md s12 twin; state the limits (US only, domain level, browser logs; 2020 baseline unexplained; registered after logging began).
8. The cipriani-2024 lines: retail theme, review.md s4 (two lines), hypothesis-run-chatter-follows-large-exits (add the panel VAR result to What is already tested; say what it leaves open; check whether the test design or Current grade needs a line).
9. pandemic theme: link westgate-2023-pandemic-boredom, without causal wording.
10. hypothesis-forum-fame-dilutes-signal locator (starts at p. 9).
11. map cards: affective-polarization (one line on the two non-US deactivation trials), hoffer-true-believer and arendt-mass-atomization ("no separate estimate" statements; cite wolfowicz numbers only if the note records them when you get there; do these two cards LAST).
12. hypothesis-hostile-content-dose: consider jaidka-2026-elite-effect as a near-test in What is already tested (never cite arm-level endline counts from that note).

Rules, as in pass 1:
- cite only notes with verified: true and status: verified; every number comes from the note's text, with the note's location;
- every Unknown or absence statement you touch ends with "(searched: ...)";
- keep review.md and the theme files saying the same thing; when you change one, change its twin;
- every file you change: status: draft, last_checked: 2026-12-19, and a theorist_fix_r5b block listing each change (no duplicate YAML keys; check with a strict loader);
- run python3 tools/build_index.py and python3 tools/validate.py; 0 errors required.

Return: one line per item (done / not done with the reason), the files changed, and any new twin found and not fixed.
