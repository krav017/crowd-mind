# Progress

**Phases 0 to 7 closed. Phase 8 is in progress and PAUSED at the owner's request (2026-12-20), mid step 2.** Gates 0, 1, 2, 3, 4, 6 and 7 passed; gate 5 closed 2026-12-20 by owner decision with residual defects.

## Next action

> **Resume phase 8 at step 2, item R1 below (the rechecks). Do not re-run the tools' builds or the triage; they are done.**

Owner rules (DECISIONS 2026-12-20): at most 4 agents in parallel; commit and push to `main` after every batch; no new library notes except Dutta 2021 (written); a fix that needs a new source narrows the sentence and records the search.

### Where things stand

| step | what | state |
|---|---|---|
| 1 | Tools | **done**, pushed, tests pass. `tools/wording_check.py`, `tools/twins.py`, `tools/absence_check.py`, `tools/redteam_sample.py`; W1 and W2 fixed in `stats.py` and `validate.py`. Usage: `tools/README.md` |
| 2 | Whole-repo sweep | triage **done**; owner fixes **done**; **rechecks owed** (R1 to R7 below) |
| 3 | Ledger gaps W3, W4 | drafted by the skeptic (3 new claims, `draft`); **librarian countersign owed** (R3) |
| 4 | `synthesis/unified-model.md` and final `mind/` pass | **not started** |
| 5 | Full-repo red-team, at most 2 rounds | **not started** |
| 6 | Validator, tests, build_index, stats, README, PROGRESS, `FINAL.md`; delete `work/`; push | **not started** |

### What the sweep found (all in `work/`, see DECISIONS 2026-12-20)

- Copied runs (`work/wording-report.md`): 406 of 1,188 notes had 609 runs of 7 or more words shared with their abstract or open full text. All reworded in four batches; the library now shows 0 prose hits. 158 notes had no text to compare and are unchecked.
- Absence claims (`work/absence-report.md`, `work/absence-triage-T1.md`, `-T2.md`, `-T3.md`): 119 of 486 live statements failed. All fixed by their owners.
- Twins (`work/twins-report.md`, `work/twins-triage-TW1.md`, `-TW2.md`, `-TW3.md`): 606 hits read, 1 defect (fixed), 206 note gaps (left as open librarian requests), 18 figures not opened (SEC GameStop report 13, Kramer paper 5).
- Grade events: `loss-aversion` solid to contested; three new claims (two contested, one solid). All four are in `ledger/changelog.md`.

### Owed, in order

Files are `draft` only because of today's edits. `python3 tools/validate.py` lists every verified file that links a draft file; the count must reach 0 warnings before step 4.

- **R1. Re-sign draft library notes** (skeptic; brief `work/brief-resign-library.md`; base commit for diffs `ebc3b01`). Done: l-p (93 of 94 verified) and q-z (97 of 97 verified). **Owed: three parts, 267 notes: a-b (79), c-f (85), g-k (103)**; one skeptic per part, same brief, fails file `work/resign-<part>-fails.md`. The Dutta note (`library/frontier-2020s/dutta-2021-ira-contact-behavior.md`) is new and gets a full source check. Then: (a) librarian applies the correction to `lakonishok-1992-institutional-trading` in `work/resign-l-p-fails.md` once `frey-2014` is re-signed, and a skeptic signs it; (b) a second key (librarian) on the two substance edits a skeptic made in place: `wermers-1999` (a false line about frey-2014 cut) and `schkade-2010` ("724 partisans and 86 discussion groups"; 658 were in a discussion), listed in `work/resign-q-z-fails.md`.
- **R2. Theorist pass 3** (small; brief `work/brief-fix-common.md`). Apply: the stale loss-aversion labels listed in `work/fix-skeptic-ledger-handoffs.md` "For the theorist" (2 cards, `mind/00-identity.md`, 2 playbooks, one exam answer, the obedience card's "meta-analysis" wording); the 4 stale "no ledger claim" lines in `work/fix-skeptic-ledger-2-handoffs.md`; from `work/fix-librarian-A-handoffs.md`: `institutional-herding` card line 72 (frey-2014 now gives the bias direction), `deindividuation-and-side` lines 62 and 73, `affective-polarization` line 101; from `work/fix-librarian-B-handoffs.md`: a copied run in the `loss-aversion-model` card and the hubs card's stale Beaman caution.
- **R3. Skeptic, ledger** (33 claims are `draft`). First the open ledger lines: (a) re-decide the grade of `institutional-herding-is-modest` (lines 60, 70): `frey-2014` now records that the same-quarter measure understates herding (working-paper section 2.2.1; size not read), and the claim's "dead" test asked for exactly that direction; (b) `retail-attention-herds-predict-poor-returns` line 41 and the Kramer effect size in `emotional-contagion-through-feeds` (the claim says the paper is unread; the case cites d = 0.001), both in `work/fix-librarian-A-handoffs.md`; (c) cut the "6 against 5" sentence in `llms-persuade-as-well-as-humans` (`work/fix-librarian-B-handoffs.md`; the supporting side now counts 5 units); (d) decide the two solid-rule questions in `work/fix-theorist-2-handoffs.md` (engagement-ranking card on the affective-polarization null; group-polarization card for free discussion). Any grade change gets a `ledger/changelog.md` row from the orchestrator. Then **librarian countersign of every draft claim** (`grep -l '^status: draft' ledger/claims/*.md`), each `skeptic_fix_p8` change checked against the library note; the three new claims (`consistent-minorities-convert-private-judgment`, `two-systems-fast-and-slow`, `time-ordered-feed-leaves-affective-polarization-unchanged`) get a full check. Open on the solid one: the two errata to guess-2023 returned 403; if they touch the result the grade is contested.
- **R4. Skeptic recheck of every draft card, frontier file, case, manual and methods guide** changed by `theorist_fix_p8`, `analyst_fix_p8` or `modeler_fix_p8` (`grep -rl '^status: draft' map frontier cases applications methods mind exams`). Check each changed sentence against the library note; cases under procedure 2. Analyst handoff: an 8-word copied run in `cases/physical/world-trade-center-evacuation-2001.md` about line 40. After the three hypothesis files are re-signed, set their rows in the `frontier/review.md` hypothesis table back to verified.
- **R5. Cross-source wording hits** (`work/wording-cross-report.md`; re-run with `python3 tools/wording_check.py --offline --cross --paths library map ledger cases frontier mind applications exams methods --report work/wording-cross-report`). Untriaged counts on 2026-12-20: library 47 runs in 43 notes (5 are known generic coincidences, listed in `work/wording-flags-4.md`); outside the library 285 runs, never scanned before: cases 136, map 73, frontier 39, ledger 29, exams 4, methods 3, mind 1. A skeptic triages first (common phrase, a name or title, or a real restatement of a source); owners reword the real ones; re-sign with R1 and R4. This is a bigger job than R2 or R3; budget one triage agent and up to four fix agents.
- **R6. Skeptic sign-off of the three simulations** (`simulations/cascade`, `contagion`, `threshold`; now `status: reviewed` in their READMEs): code, seeded tests and the documented result.
- **R7. Orchestrator**: `abrams-1990-knowing-what-to-think` and `abrams-1990-self-categorization-influence` are one paper with one DOI (librarian and skeptic both confirmed). With no agent running: keep one slug, repoint every link, delete the other, or set `shares_authors_with` between them so they count as one source; log the choice in DECISIONS. Then `python3 tools/build_index.py && python3 tools/validate.py` must give 0 errors and 0 warnings, `python3 -m pytest tools simulations -q` must pass. Commit, push.
- **Step 4** (after R1 to R7): theorist writes `synthesis/unified-model.md`: one model linking the 8 branches, built only from verified cards with each grade shown beside its link, the cases that test each link, and the frontier review's Shown, Suspected and Unknown bins; written for a reader who wants to understand, predict and act on crowds; plain and dense. Skeptic attacks it; theorist fixes; skeptic signs. Then the final `mind/` pass: 00-08 and the 12 playbooks brought into line with case procedure 2, `frontier/review.md`, the corrected grades and the synthesis; skeptic signs.
- **Step 5**: `python3 tools/redteam_sample.py --seed 20261224 --frac 0.2 --out work/redteam-r1` (about 343 units of 1,693, stratified by type; `frontier/review.md` and the synthesis always included). Skeptics re-audit from scratch in batches of 4 agents; check each gate 5 defect class on purpose (W48 to W55); gate at 10% fails, all fixed. If round 1 fails, fix and draw round 2 with seed 20261225. If round 2 fails, fix every failed unit, mark gate 8 "closed by owner decision with residual defects" and list rates and defect classes in `HANDOFF.md`.
- **Step 6**: build_index, validate, tests, stats; README and PROGRESS counts; `FINAL.md` (what the mind now knows, where it is weakest, how to use it); move the open librarian requests (the 206 note gaps, the 18 unopened figures, the Kramer paragraph locator, the 158 notes with no text to compare) into `HANDOFF.md`; delete `work/`; push; stop.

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

