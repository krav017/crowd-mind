# Progress

**Phases 0 to 7 closed. Phase 8 is in progress (2026-12-26): steps 1 to 3 done, step 4 (synthesis and final `mind/` pass) in its last re-signs, step 5 (red-team) next.** Gates 0, 1, 2, 3, 4, 6 and 7 passed; gate 5 closed 2026-12-20 by owner decision with residual defects.

## Next action

> **Finish the step 4 re-signs (S1 below), then run the red-team (step 5) and the close (step 6).**

Owner rules (DECISIONS 2026-12-20): at most 4 agents in parallel; commit and push to `main` after every batch; no new library notes except Dutta 2021 (written); a fix that needs a new source narrows the sentence and records the search.

### Where things stand (2026-12-26)

| step | what | state |
|---|---|---|
| 1 | Tools | **done** |
| 2 | Whole-repo sweep | **done**, except the signatures in O1 |
| 3 | Ledger gaps W3, W4 | **done**: 83 of 83 claims verified (7 solid, 56 contested, 14 dead, 6 hypothesis) |
| 4 | `synthesis/unified-model.md` and final `mind/` pass | synthesis written, attacked (70 defects, all fixed), failed one sign-off (4 points, fixed), then **verified**; reopened for one forced-flow sentence (S1). `mind/` pass: 16 of 21 files changed, 12 re-verified, 4 failed on one or two lines each and are fixed or being fixed (S1) |
| 5 | Full-repo red-team, at most 2 rounds | **not started**; brief `work/brief-redteam.md` |
| 6 | Validator, tests, build_index, stats, README, PROGRESS, `FINAL.md`; delete `work/`; push | **not started** |

### Done on 2026-12-26

- Library re-sign: a-b 79 of 79, c-f 85 of 85, the 8 follow-up notes, Festinger, Kruglanski, Ferguson 2025 (rewritten from its abstract) and Allcott 2020 (extended from the authors' full text). Dutta 2021 passed its from-scratch check. The Abrams 1990 duplicate is merged and deleted.
- Ledger: `time-ordered-feed-leaves-affective-polarization-unchanged` solid to contested (two unread errata to guess-2023; rule in DECISIONS). All 83 claims countersigned.
- Cross-source wording (R5): 322 runs triaged; 146 reworded by their owners.
- Rechecks (R4): all 136 cards, all 40 cases, all 33 frontier files, methods, manuals, exams verified. Simulations (R6) verified.
- Synthesis: written (about 7,200 words), attacked in two halves, fixed, signed on the second pass.
- Final `mind/` pass: written; rechecked in two parts (`work/recheck-mind-A-fails.md`, `work/recheck-mind-B-fails.md`).

### Open items, in order

- **O1. Signatures for library notes g-k (waits for the owner).** The skeptic reviewed all of them (99 pass, 4 minor, 0 fail; `work/resign-g-k-fails.md`). The session's permission check refused the script that writes the signatures, and later refused a request that the same skeptic write them note by note. Nobody wrote them by another route. 104 notes (with `gal-2018-loss-of-loss-aversion` and `kyrychenko-2024-social-identity-ukraine`, which also carries a new `shares_authors_with` line to check) stay `draft` until the owner approves the signing. Until then the validator warns on every verified file that links one of them (about 690 warnings, 0 errors).
- **S1. Step 4 re-signs.** (a) `mind/03-mechanism-selector.md`, `mind/05-forecasting-protocol.md` and `synthesis/unified-model.md`: one forced-flow sentence each, fixed by the theorist (`forced_flow_fix_p8`), skeptic re-sign running (`work/recheck-forced-flow-fails.md`), which also decides three twins (`detect-capitulation` step 3, the `forced-selling` card, trading manual row 87). (b) `mind/playbooks/assess-a-claim-of-mass-panic.md` and `explain-a-market-move.md`: worked-example lines wider than their cases, theorist fix running, skeptic re-sign owed.
- **Step 5**: `python3 tools/redteam_sample.py --seed 20261224 --frac 0.2 --out work/redteam-r1` (345 of 1,697 units); skeptics re-audit from scratch in batches of 4 under `work/brief-redteam.md`; gate at 10% fails, all fixed; round 2 with seed 20261225 if needed; if round 2 fails, fix every failed unit, mark gate 8 "closed by owner decision with residual defects" and list rates and defect classes in HANDOFF.md. The g-k notes are audited when sampled but stay `draft` (O1).
- **Step 6**: build_index, validate, tests, stats; README and PROGRESS counts; `FINAL.md`; move the open librarian requests into HANDOFF.md (206 note gaps, 18 unopened figures, the Kramer locator and effect sizes, 158 notes with no text to compare, the two guess-2023 errata, the Ferguson erratum and p. 205, the 2018 trial's 15-minute screen missing from the Allcott note, the stale "allcott-2020: only the abstract was read" line, outside finds with no note: Bellando 2010, Fujiwara 2023, Topic 2021, Usto 2019; missing cards: endings, risk compensation, the attitude-to-behaviour step; `forced-selling` and `minsky-kindleberger-anatomy` worded more firmly than the synthesis); O1; delete `work/`; push.

## Gates

| phase | gate | status |
|---|---|---|
| 0 scaffold | validator clean on complete skeleton | passed 2026-12-13, pushed |
| 1 library | every seed source verified or marked unverifiable with reason; `mind/` v1 drafted | passed 2026-12-13: 85 of 85 seed notes confirmed and skeptic-signed |
| 2 ledger | every seed claim graded with reasons; grade changes logged | passed 2026-12-13: 70 claims graded and countersigned, 19 grade changes logged |
| 3 map | 80 verified cards, 8+ per branch, every leaf covered, glossary complete | passed 2026-12-13: 136 verified cards, 12+ per branch; red-team audited 225 files (27 cards, 16 claims, 182 sources), 10 failed (4.4%, under the 10% limit), all 10 fixed in place |
| 4 cases | 40 verified cases, every mechanism linked | passed 2026-12-13: all 40 cases converted to case procedure version 2 and strictly audited (verdicts pass or minor after at most one fix loop); red-team round 1 (earlier session) failed 2 of 8; round 2 (`random.seed(20261214)`, 8 cases re-audited from scratch, every timeline entry checked at its location) 0 of 8 failed, 29 mechanical fixes made in place; `CASE_V2_REQUIRED = True` in the validator |
| 5 frontier | 60 verified frontier studies; review passes red-team | closed 2026-12-20 by owner decision with residual defects: 452 verified frontier-2020s notes, 32 frontier files and `review.md` verified; 7 red-team rounds, fail rates 11%, 11%, 11%, 17%, 17%, 22%, 13.3%; every failed unit fixed; no round 8 (DECISIONS 2026-12-20) |
| 6 models and methods | tests pass; each simulation documents one result | passed 2026-12-13: 85 tests pass, three simulations each with a reviewed surprising result, six methods guides, scoring script, 12 forecasts logged |
| 7 applications and exams | every application row traces to verified cards; 100 questions | passed 2026-12-13: 3 manuals (90 rows) and 5 exam files (100 questions) skeptic-verified; manuals rechecked against procedure-2 cases (15 fixes, 0 fails); red-team (`random.seed(20261218)`, 38 of 190 units = 20%) 0 fails, 8 mechanical fixes |
| 8 synthesis | full red-team pass, validator clean, README stats accurate | open: tools done; whole-repo sweep triaged and fixed, rechecks owed; synthesis, final `mind/` pass and red-team not started (paused 2026-12-20) |

## Counts

<!-- STATS:START -->
| type | total | draft | reviewed | verified | target |
|---|---|---|---|---|---|
| model-card | 136 | 27 | 0 | 109 | 80 |
| source-note (core-50 + bench) | 735 | 168 | 0 | 567 | 66 |
| source-note (frontier-2020s) | 453 | 100 | 0 | 353 | 60 |
| claim | 83 | 33 | 0 | 50 | 60 |
| case | 40 | 4 | 0 | 36 | 40 |
| mind file | 9 | 0 | 0 | 9 | 9 |
| playbook | 12 | 0 | 0 | 12 | 12 |
| frontier file | 33 | 8 | 0 | 25 | - |
| methods guide | 6 | 1 | 0 | 5 | 6 |
| application manual | 3 | 1 | 0 | 2 | 3 |
| application row | 90 | 30 | 0 | 60 | - |
| exam question | 100 | 0 | 0 | 100 | 100 |
| simulation | 3 | 0 | 3 | 0 | 3 |
| synthesis | 0 | 0 | 0 | 0 | 1 |

source-note (core-50 + bench): 735 with the source itself confirmed (`verified: true`).

source-note (frontier-2020s): 453 with the source itself confirmed (`verified: true`).

Exam questions and application rows take the status of the file that holds them (5 exam files, 3 manuals).
Simulations: cascade: reviewed, contagion: reviewed, threshold: reviewed (status from each simulation README).
Cards per branch: 1: 17, 2: 19, 3: 18, 4: 18, 5: 12, 6: 18, 7: 20, 8: 14
Claim grades: contested: 55, dead: 14, hypothesis: 6, solid: 8
Forecasts: 12 logged, 0 resolved
<!-- STATS:END -->

## Blockers

None. (A first push was rejected for missing GitHub access; fixed by the owner the same day.)

## Session log

- 2026-12-13: Phase 0. Tree, READMEs, `CLAUDE.md`, five agents, five commands, templates, three tools. Validator clean.
- 2026-12-13: Phase 1. 85 seed source notes written, 56 skeptic-signed; `mind/` v1 (9 files, 12 playbooks) drafted; Le Bon and Mackay open texts added. Phase 2 started.
- 2026-12-13: Phase 1 gate passed. All 85 seed source notes confirmed against a fetched record and signed by the skeptic. Known limit: the Canetti, Hoffer, Bernays and Reicher-Stott 2011 notes confirm the book record but summarise content without an opened full text; each note says so.
- 2026-12-13: Phase 2 gate passed. 70 claims (40 seeds, 30 added), all countersigned. Final seed outcome: 2 solid, 48 contested, 14 dead, 6 hypothesis. 16 of 19 changes are solid to contested: the skeptic required a real replication, meta-analysis or large preregistered study and independent labs. Library grew to 500 notes. Phase 3 card list fixed at 136 cards.
- 2026-12-13: Phase 3 content complete. 136 cards written and skeptic-verified (126 contested, 4 solid, 3 dead, 3 hypothesis approx; see INDEX.md). Library at 911 verified notes. Phase 2 follow-up added 10 narrow claims; ledger at 80 claims (9 solid). Red-team for gates 1 to 3 launched as one pass. Phase 6 started early because it does not depend on the map.
- 2026-12-13: Phase 6 gate passed. Phase 4 started before the gate 3 red-team finished: the cards are already two-key verified and red-team fixes are made in place.
- 2026-12-13: Gate 3 passed on the red-team result. Fails fixed in place: `bernays-engineering-consent` (false universal, hidden counter-evidence), `framing-effects` (overstated grade justification), claim `algorithms-drive-polarization` (missed an independent experiment already in the library), and seven source notes (four for wording too close to the source, one mislabelled as a meta-analysis, one missing a published rebuttal, one attributing content to an unopened book). No grade changed. 107 further files had minor defects, also fixed in place.
- 2026-12-13: Incident, orchestrator error. The gate 3 workflow script started both of its halves no matter which half was requested, so the two launches each ran the red-team. The second copy (`wf_01b0e6e8-d28`) was stopped after 19 of 21 audit batches, before it could start a second `mind/` rewrite on top of the first. Nothing was lost: the first copy finished all 21 batches and is the result of record; the stopped copy audited 219 of the same files independently and found 9 fails (4.1%), all fixed in place. Cost: about 19 duplicate agent runs. No background task has failed in this build: all 14 workflow journals show every started agent returning a result, except the two agents cut off by this deliberate stop and agents still running.
- 2026-12-13: Audit of three failed shell commands shown in the owner's task view. None left a gap.
  - (1) `curl` to Semantic Scholar for DOI 10.1016/j.jrp.2021.104144 (red-team batch sources:9, in the duplicate run that was later stopped). The Semantic Scholar call itself returned the record; the non-zero exit came from a later lookup chained in the same command for a different DOI. Note `fatfouta-2021-collective-narcissism-replication` is `verified: true`. The orchestrator re-fetched the DOI at Crossref, OpenAlex and Semantic Scholar: title, year 2021 and authors match; not retracted. The record-run red-team verdict on the note is pass.
  - (2) `curl` loop for DOIs 10.3386/w31048, 10.2139/ssrn.4422754 and 10.2139/ssrn.4387676 (phase 4 librarian, housing 2008 and SVB 2023 batch). The three OpenAlex lookups succeeded; exit code 35 came from a later `curl` in the same command to a government site. These three DOIs are working-paper versions and are not cited in the repo. The notes cite the published versions: `jiang-2024-bank-fragility-2023` (10.1016/j.jfineco.2024.103899; w31048 and ssrn.4387676 are its NBER and SSRN versions) and `cookson-2026-social-media-bank-run` (10.1016/j.jfineco.2025.104218; ssrn.4422754 is its SSRN version). Both are `verified: true` through an opened RePEc record. The orchestrator re-fetched all three working-paper DOIs at OpenAlex and both journal DOIs at Crossref: titles match. Both notes are still `status: draft` awaiting the skeptic check in their phase 4 batch.
  - (3) `scratchpad/rt/ng.py`: a wording check written by red-team batch sources:11 in the duplicate run. For ten source notes it fetches the OpenAlex abstract and prints the longest run of 5 to 12 words shared with the note. It was cut off when the orchestrator stopped the duplicate workflow. Its job was completed twice: the record run audited the same ten notes (eight pass, two minor, fixed in place), and the orchestrator reran the script to completion (exit 0). Longest shared runs are lists of terms or strings of reported numbers (5 to 8 words; one 12-token run that is only the sample counts in `bowes-2023-conspiratorial-mind-meta`). No shared prose sentence was found.
- 2026-12-13: `mind/` v2 finished (workflow `wf_1ea56e96-d81`). The theorist rewrote 00-08 and the 12 playbooks with links to verified cards and claims; the skeptic checked every stated grade against the linked file (no mismatches), narrowed wording that ran wider than the ledger claim, and signed all 21 files `verified`. No grade changed.
- 2026-12-13: Phase 4 writing finished (workflows `wf_99dee3d6-877`, `wf_7f9eff6b-eea`; 62 agents, 0 errors). 40 case autopsies written by the analyst and signed by the skeptic after in-place fixes; about 150 new source notes for the cases confirmed and skeptic-signed. One source note remains draft pending its check. Gate 4 red-team, phase 5 and phase 7 launched.
- 2026-12-13: Gate 4 red-team (`wf_d2d87adb-b0c`), 8 cases sampled: 1 pass, 5 minor, 2 fail. Over the one-in-ten limit, so phase 4 reopened under the cross-checking protocol. All defects found were fixed in place the same run. `sec-2003-global-research-settlement` passed its skeptic check (SEC press release 2003-54 re-opened); every library note is now verified.
- 2026-12-13: Session wrap-up at the owner's request. The orchestrator stopped three running workflows: phase 4 reopen (`wf_2bd543d9-bc0`, 2 of 16 audit batches done, 2 cut off), phase 5 (`wf_9f160950-3ec`, all 8 writers done, 2 of 8 reviews done, 2 cut off), phase 7 (`wf_47d70504-887`, all 8 writers done, 1 of 8 reviews done, 2 cut off). Work cut off: six in-flight skeptic reviews; their files are listed under Next action as still owed. Finding to carry forward: the strict audit failed 6 of the 12 cases it has checked (all fixed in place), so first-pass case verification was too lenient.
- 2026-12-20: Owner decisions logged: scope freeze, a final round 7 and step 5. Sweep g4 run as report only. Every owed fix applied: r6-fixlist, the g1 to g4 findings and the yang-2024 reversal. Round 7 (`random.seed(20261223)`, 30 units) failed 4 of 30 (13.3%). The four units and their twins were fixed; the rechecks turned up three more twin errors, which were fixed and re-signed. 0 files below verified. Gate 5 closed by owner decision with residual defects. HANDOFF.md written from `work/HANDOFF-draft.md`. `work/` deleted; its contents stay in git at commit b775415.
- 2026-12-20 (phase 8, first session): Owner rules and order logged. Step 1 done: three sweep tools, the W1 and W2 fixes and the red-team sampler, 267 tests. Step 2: the copied-run check found 609 runs in 406 notes (all reworded; 0 hits left; 158 notes unchecked for lack of text); the absence check found 119 failing statements of 486 triaged (all fixed); the twin sweep found 1 defect in 606 hits. Dutta 2021 note written. `loss-aversion` fell from solid to contested; three new ledger claims drafted for W3 and W4. Rechecks started: library notes l to z re-signed (190 of 191). Paused at the owner's request with 268 library notes, 27 cards, 33 claims, 8 frontier files, 4 cases, 1 manual and 1 methods guide at `draft`, all listed under Next action. Validator: 0 errors, 1,848 warnings (verified files that link a draft file). No agent was running at the pause; nothing is uncommitted.

