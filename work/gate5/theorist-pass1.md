Today is 2026-12-14. Repo /home/user/crowd-mind. Do not run git.

Edit only:
- frontier/ files;
- map/ cards.

Do NOT edit library/ or ledger/. A skeptic is doing the ledger side in parallel. A librarian and a skeptic are working on library notes.

TASK: theorist fix pass 1 for gate 5. The findings are in these four files, in /tmp/claude-0/s/508112642927/scratchpad/xfile/:
- r5-fixlist.md
- triage-R-result.md
- triage-T1-result.md
- triage-T2-result.md

Line numbers in them are approximate, so find each statement by its text. Where a later section of a file corrects an earlier proposal (for example "Librarian corrections" or "Skeptic review ..."), the later section wins.

IN SCOPE for pass 1. Everything in those files EXCEPT the pass-2 items below. That includes:
- the round 5 fails:
  - review.md s2 outside-US (Asimovic 2021 and 2023, now verified notes: asimovic-2021-facebook-deactivation-bosnia, asimovic-2023-deactivation-replication-cyprus);
  - s6 machine-written inputs (benjamin-2023-hybrid-forecasting);
  - s6 and gen-AI detection on a live platform (wang-2026-tiktok-ai-label-deepfakes: abstract only, direction of the moderation not stated, who applied the labels not stated);
  - gen-AI overt persuasion over weeks (carrillo-2026-talk2ai-dataset and carrillo-2026-talk2ai-llm-persuasion: a critiquing model, not directed advocacy; same topic for all 4 weeks; no control group; self-rated outcomes; so NARROW, do not call it answered);
  - the feeds outside-US Unknown;
- the twins:
  - map/3-emotion-identity/needs/need-to-belong.md about line 47 (ernst-2022);
  - gen-AI "edge fades" one-sitting scope (liu-2025);
  - Bluesky engagement split in review.md, the feeds theme, and hypothesis-hostility-edge-from-ranking (check it);
  - feeds and review.md "leaving lowers polarization" plus the Bosnia worsening;
  - hypothesis-ai-persuasion-edge-fades (Talk2AI notes now exist and the design is critiquing, not directed; the hackenburg Table S9 and the S64 follow-up as nearest tests, and why each leaves the same-persuader weekly claim open);
- review.md #17, #19, #26 and the ireland/hackenburg twins:
  - map/7-media-digital-crowds/ai/ai-persuasion.md about lines 59 and 76;
  - gen-AI about line 103;
  - review.md about line 308;
  - hypothesis-science-trust-fall-is-partisan;
  - review.md about line 383;
  - pandemic theme about lines 137 and 163;
- review.md #2, #4, #8, #29, #31;
- the feeds stale "no note" records (alsharawy, ibrahim, reuning, klinger, Hotham);
- the collective-intelligence benjamin twin and CI:87 (Quadri);
- pandemic:149 and review.md:209 (vaccination);
- the movements YouTube alignment;
- the retail run-channel nit;
- the crowd-safety advisories (forssberg-2019 lead, dialogue-policing narrowing);
- optional advisories (Diel 2024, prri-2022, Westgate 2023 as an outside find) at your judgement.

OUT OF SCOPE (pass 2: their notes are still being written or reviewed; do not touch these statements):
- gen-AI companion bot (Kirk 2025) and its twins in review.md;
- movements platform bans (Thomas and Wahedi 2023) and the superspreader hypothesis link;
- movements and review.md radicalization acts (wolfowicz-2021);
- collective-intelligence adaptive networks and feedback (almaatouq-2020);
- crowd-safety deployed-system and review.md s9 (bhargavan-2026);
- misinformation per-user concentration outside the US (altay-2026) and review.md s12 twin;
- misinformation share of AI-written falsehood (dahlke-2026) and its review.md s12 twin.

RULES:
- Cite only notes with verified: true (check frontmatter: status verified and verified true).
- A study without a note may be named as an outside find, with its DOI or arXiv ID and "no note", never as support.
- Every number must come from a library note's text, with the note's location.
- Every Unknown or absence statement you touch ends with "(searched: ...)" naming what was searched.
- Shown items need solid support or a contested label.
- Keep review.md and the theme files saying the same thing (twins): when you change one, change the other.
- Plain short sentences, own words.
- For each file you change:
  - set status: draft;
  - set last_checked: 2026-12-14;
  - add a theorist_fix block listing the changes (use a new key name if one exists, e.g. theorist_fix_r5; no duplicate YAML keys; verify with a loader that rejects duplicates);
  - leave reviewer_agent as is.
- For review.md, if its table or header claims every hypothesis is verified, leave that; the recheck will restore statuses.
- Run python3 tools/build_index.py and python3 tools/validate.py at the end; there must be 0 errors.

Return a list of the files changed. For each item, give one line: done, or not done with the reason. Also list any new twin you found that you did not fix.
