# Progress

**Phases 0 to 7 closed. Phase 8 resumed 2026-12-27 on the owner's order to finish it in one session: steps 1 to 4 done; step 5 (red-team) round 1 FAILED the gate; fix steps R1 to R5 are done and signed; step 0 (the 14 O3 notes) is done; R6 and the twins batch R6t are done and signed; red-team round 2 (the last round) is complete and FAILED its bar at 17.6%; the fixes are RUNNING, then the close.** Gates 0, 1, 2, 3, 4, 6 and 7 passed; gate 5 closed 2026-12-20 by owner decision with residual defects.

## Next action

> **RESUMED 2026-12-27 (owner order, DECISIONS 2026-12-27). Step 0 (the 14 O3 notes and every file they touch) is DONE and pushed. R6 (steps 1 to 4 below) is DONE and pushed: synthesis (two-skeptic attack, 26 defects applied), 5 exam files, 6 methods guides, 20 of 21 mind files changed, all 32 signed by a skeptic. R6t (the twins R6 handed on: 86 files changed and signed, 2026-12-28) is DONE and pushed, and `tools/dependents.py` now generates every note's dependents line (class W42 closed). Red-team round 2 is DONE: 61 of 347 failed (17.6%; DECISIONS 2026-12-30). **Running now: the round 2 fixes**, 14 parts (CARD3, LIB5 and TAIL hold only twins of corrected wrong facts), brief `work/brief-redteam-fix-r2.md`, lists `work/redteam-fix-r2-<part>.md`, state in the table below. At most 4 agents at once; commit and push after every part. When all 14 are signed: gate 8 is "closed by owner decision with residual defects", then step 6 (finish `work/FINAL.draft.md` as `FINAL.md`, HANDOFF, delete `work/`, push, stop). No round 3, no sweeps, no new notes.**
>
> | fix part | files | fixed | signed |
> |---|---|---|---|
> | LIB1 | 15 | yes | yes |
> | LIB2 | 15 | yes | yes |
> | LIB3 | 15 | yes | yes |
> | LIB4 | 15 | yes | yes |
> | CARD1 | 6 | yes | yes |
> | CARD2 | 6 | yes | yes |
> | SYNFRONT | 13 | yes | yes |
> | CASES | 10 | yes | yes |
> | CLAIMS | 15 | yes | yes |
> | MINDEX | 8 | yes | yes |
> | METH | 4 | yes | yes |
> | CARD3 | 23 | yes | yes |
> | LIB5 | 17 | yes | yes |
> | TAIL | 10 | yes | yes |
>
> Earlier order, kept for the record:
> 1. **R6a, synthesis and exams (theorist).** `synthesis/unified-model.md`: the 10 defects S1 to S10 in `work/redteam-r1-F1.md`, then its lines in `work/r6-leads.md`. The 5 exam files: findings in `work/redteam-r1-A1.md`, then their lines in `work/r6-leads.md`.
> 2. **R6b, mind (theorist).** `mind/00` to `08` and the 12 playbooks: findings in `work/redteam-r1-M1.md`, their lines in `work/r6-leads.md`, then a read against the corrected cards, `frontier/review.md` and the synthesis (`work/brief-mind-final.md`). `assess-a-claim-of-mass-panic` and `explain-a-market-move` were already corrected in R5.
> 3. **R6c, methods (modeler).** The 6 guides: `work/redteam-r1-M1.md` and `work/r6-leads.md` (known stale: `evidence-literacy` L60, 0.45 is now 0.43; `computational-social-science` L93 and `networks` L94, the 2018 false-news study did test stories no fact-checker chose).
> 4. **R6 second key.** A skeptic signs every changed file; fails go back once. Look in the four places of `work/brief-r5-frontier.md`, section "Added 2026-12-27".
> 5. **Red-team round 2**: seed 20261225, 20%, gate at 10%, details below. It is the last round.
> 6. **Step 6, the close**, details below.
>
> **Step 0 is done (2026-12-27):** 14 notes written and signed, 80 touched files updated and signed, one new claim, no grade moved (see O3 below).

Owner rules (DECISIONS 2026-12-20 and 2026-12-27): at most 4 agents in parallel (owner, 2026-12-30), never two on one file; commit and push to `main` after every batch; no new library notes except Dutta 2021 (written) and the 14 O3 papers; a fix that needs another new source narrows the sentence and records the search; skeptics write their own sign-offs.

### Where things stand (2026-12-27)

| step | what | state |
|---|---|---|
| 1 | Tools | **done**, plus `tools/carryback.py` (written after round 1) |
| 2 | Whole-repo sweep | **done** |
| 3 | Ledger gaps W3, W4 | **done**: 83 of 83 claims verified before the red-team |
| 4 | `synthesis/unified-model.md` and final `mind/` pass | **done**: synthesis and all 21 mind files verified before the red-team |
| 5 | Full-repo red-team, at most 2 rounds | **round 1 failed** (see below); fixes R1 to R5 done and signed, R6 and round 2 owed |
| 6 | Validator, tests, build_index, stats, README, PROGRESS, `FINAL.md`; delete `work/`; push | **not started** |

### Red-team round 1 (seed 20261224, 345 of 1,697 units; results in `work/redteam-r1-<part>.md`)

| part | units | fail | of which judgement calls |
|---|---|---|---|
| library notes L1 to L8 | 238 | 30 | about 10 |
| model cards C1, C2 | 28 | 14 | 7 |
| ledger claims K1 | 17 | 9 | 6 |
| cases S1, S2 | 8 | 8 | 5 |
| synthesis and frontier review F1 | 2 | 2 | 0 |
| mind, playbooks, methods M1 | 7 | 3 | 2 |
| application rows and exam questions A1 | 38 | 3 | 1 |
| frontier files F2 | 7 | 1 | 0 |

Well over the 10% gate with or without judgement calls. No wrong grade and no fabricated citation or number was found. One class dominates (W48, W49, W50): **the file is behind the library**. It says "untested", "only one" or "no independent test", or omits a later replication, critique, correction or report, while a library note holds it. Other classes: copied runs in notes whose abstract the wording tool had not cached; preprints since published; a few wrong facts (koont-2024 direction, novelli-2013 design, kim-2015 typed preregistered, shanks-2013 "independent team", one duplicate record). `work/redteam-r1-known-lines.md` lists them for the twin hunt.

### Fix plan (orchestrator decision, DECISIONS 2026-12-26): sweep whole unit types, not only the sampled units

Briefs: `work/brief-redteam-fix.md` (failed units), `work/brief-carryback.md` (sweep with `python3 tools/carryback.py --unit <slug>`).

- **R1. Library: DONE 2026-12-27.** 112 changed notes reviewed from their sources by eight skeptics: 88 signed at first pass, 24 failed, corrected by the librarian and signed on a second review (`work/r1-resign-results.md`, groups in `work/r1-resign-groups.md`, brief `work/brief-r1-resign.md`).
- **R2. Cards: DONE 2026-12-27.** All 136 cards swept against the library and signed by a skeptic who did not write them (first check: 80 signed, 55 failed and corrected, 1 unchanged; every fail signed on a second or third check). No grade changed. Results: `work/r2-sign-1to4.md`, `work/r2-sign-5to8.md`, `work/r2-close.md`; the later file wins where they differ (the da-2020 direction in `r2-sign-5to8.md` is wrong). Validator: 0 errors, 0 warnings.
- **R3. Claims: DONE 2026-12-27.** All 83 claims swept by the skeptic and countersigned by a librarian (65 at first countersign, 16 after a fix). Every grade doubt decided; no grade moved. Results: `work/r3-claims-sweep.md`, `work/r3-countersign.md`, `work/r3-close.md`. Validator: 0 errors, 0 warnings.
- **R4. Cases and applications: DONE 2026-12-27.** All 40 cases swept, every changed Timeline line checked at its source location, 40 signed (2 after a fix). All 90 application rows read against their cards; 34 corrected, 3 manuals signed. Results: `work/r4-second-key.md`; hand-on list: `work/r4-notes-for-r5.md`. Validator: 0 errors, 0 warnings.
- **R5. Frontier: DONE 2026-12-27.** All 33 files signed: 30 of 32 theme and hypothesis files at first check, 2 after a fix, then `frontier/review.md` (11 defects cured). With it, two batches cleared the library, card, claim, case and playbook lines that R4 and R5 had shown to be stale (98 and 40 files checked, 0 fails). No grade moved. Results: `work/r5-frontier-sign.md`, `work/r5-close.md`, `work/r5-last-twins.md`. Validator: 0 errors, 0 warnings; 297 tests pass.
- **R6. Synthesis, mind, methods, exams: NOT STARTED** (theorist; modeler for methods; 124 leads collected by file in `work/r6-leads.md`): synthesis (10 defects in F1), the M1 and A1 findings, twins from R1 to R5; then skeptic re-sign. Last, because they are written from the cards.
- **Round 2**: `python3 tools/redteam_sample.py --seed 20261225 --frac 0.2 --out work/redteam-r2`, split as in `work/redteam-r1-parts.md`, audited under `work/brief-redteam.md`. If it fails: fix every failed unit, mark gate 8 "closed by owner decision with residual defects", list rates and defect classes in HANDOFF.md.

### Open items

- **O1. Closed 2026-12-27.** The owner approved writing the skeptic's recorded verdicts into g-k notes that passed or were minor and had not changed since: 89 notes signed (`7ecb512`). The other 34 were reviewed afresh in R1.
- **O2. For the hand-off.** `mellers-2014-forecasting-tournament`: the 2014 full text answers with a bot check, and the permission system refused a search for other copies. The note rests on the abstract and the same team's 2012 report. A copy supplied by the owner would settle it.
- **O3. DONE 2026-12-27.** The 14 approved notes are written (9 from full text, 5 from the abstract, none skipped) and signed; 80 files they touch were updated and signed by a second key (batches N1 to N3; `work/o3-impact-<topic>.md`, `work/o3-apply-*.md`). No existing grade moved. `ego-depletion` stays `dead` and its behavioural half is the new claim `mental-effort-lowers-later-self-control` (`contested`); `network-contagion-of-obesity-and-happiness` was not split (both halves `contested`); `nonviolent-campaigns-succeed-more-often` stays `contested` at the low end. Open checks for the hand-off: the pooled registered figure of Dang 2025 (supplement and OSF answered 403); the full texts of Goetzmann 2026, Tannenberg 2021, Yakusheva 2011, Crabtree 2026 and the Chenoweth reply; outside finds named by the second keys (Calvo 2019, Yakusheva 2014, Becker 2025).
- **Step 6**: build_index, validate, tests, stats; README and PROGRESS counts; `FINAL.md`; move the open librarian requests into HANDOFF.md (206 note gaps, 18 unopened figures, the Kramer locator and effect sizes, 158 notes with no text to compare, the guess-2023 errata, the Ferguson erratum and p. 205, the 2018 trial's 15-minute screen, the stale "allcott-2020: only the abstract was read" line, class W42 dependents lines that name topics, `cases/README.md` count 41 against 40, outside finds with no note: Bellando 2010, Fujiwara 2023, Topic 2021, Usto 2019, Le and Caspar 2026, Prager 2011, Baron 2014, Khiani addendum 2; missing cards: endings, risk compensation, the attitude-to-behaviour step); O1; delete `work/`; push.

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
| 8 synthesis | full red-team pass, validator clean, README stats accurate | open: steps 1 to 4 done; red-team round 1 failed; R1 to R5 done and signed; R6, round 2 and the close owed (paused by the owner 2026-12-27) |

## Counts

<!-- STATS:START -->
| type | total | draft | reviewed | verified | target |
|---|---|---|---|---|---|
| model-card | 136 | 0 | 0 | 136 | 80 |
| source-note (core-50 + bench) | 733 | 0 | 0 | 733 | 66 |
| source-note (frontier-2020s) | 453 | 0 | 0 | 453 | 60 |
| claim | 83 | 0 | 0 | 83 | 60 |
| case | 40 | 0 | 0 | 40 | 40 |
| mind file | 9 | 0 | 0 | 9 | 9 |
| playbook | 12 | 0 | 0 | 12 | 12 |
| frontier file | 33 | 0 | 0 | 33 | - |
| methods guide | 6 | 0 | 0 | 6 | 6 |
| application manual | 3 | 0 | 0 | 3 | 3 |
| application row | 90 | 0 | 0 | 90 | - |
| exam question | 100 | 0 | 0 | 100 | 100 |
| simulation | 3 | 0 | 0 | 3 | 3 |
| synthesis | 1 | 0 | 0 | 1 | 1 |

source-note (core-50 + bench): 733 with the source itself confirmed (`verified: true`).

source-note (frontier-2020s): 453 with the source itself confirmed (`verified: true`).

Exam questions and application rows take the status of the file that holds them (5 exam files, 3 manuals).
Simulations: cascade: verified, contagion: verified, threshold: verified (status from each simulation README).
Cards per branch: 1: 17, 2: 19, 3: 18, 4: 18, 5: 12, 6: 18, 7: 20, 8: 14
Claim grades: contested: 56, dead: 14, hypothesis: 6, solid: 7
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
- 2026-12-27 (phase 8): R1 to R5 closed after the failed red-team round 1. Signed today: 112 library notes from sources, 136 cards, 83 claims, 40 cases, 3 manuals, 33 frontier files, plus three batches of handed-on lines. 686 files changed since round 1; no grade moved. Stopped before R6 at the owner's request.
