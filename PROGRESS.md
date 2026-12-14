# Progress

**Phases 4 and 7 closed 2026-12-13; phase 5 open (session of 2026-12-14).** Gates 0, 1, 2, 3, 4, 6 and 7 passed. Phase 8 is reserved for a later session.

## Next action

> **PAUSED 2026-12-14 at the owner's request, mid gate 5. Resume here.** Nothing is lost: everything below is committed, and the fix lists are in `work/gate5/`. Files that are **draft** right now, and why:
> - **Theorist fix pass 1 was stopped partway.** It changed body text in 11 files and had not yet added its `theorist_fix` blocks. The orchestrator set these to draft:
>   - frontier-collective-intelligence-and-forecasting, frontier-crowd-safety-and-dynamics, frontier-feeds-and-polarization, frontier-misinformation-and-correction, frontier-movements-and-mobilization, frontier-pandemic-collective-behaviour, frontier-retail-investors-and-social-finance;
>   - hypothesis-ai-persuasion-edge-fades, hypothesis-hostility-edge-from-ranking, hypothesis-science-trust-fall-is-partisan;
>   - map/3-emotion-identity/needs/need-to-belong.
>
>   `frontier/review.md` and `frontier/frontier-generative-ai-and-synthetic-crowds.md` are draft from the round 5 fails, and pass 1 had not reached them. Use `git diff 1193488 -- frontier map` to see the partial pass-1 edits. They are unreviewed: keep them or redo them.
> - **The skeptic review of 8 library notes was stopped.** wolfowicz-2021-radicalization-risk-factors, mitts-2022-anti-vaccine-removal, cipriani-2024-tracing-bank-runs, bradley-2024-wallstreetbets-research and rebechi-2024-loneliness-five-countries show `reviewer_agent: skeptic` but are draft. kirk-2025-relationship-seeking-ai, thomas-2023-disrupting-hate-deplatforming and westgate-2023-pandemic-boredom are new and unreviewed. All 8 need a full skeptic check before they are cited.
> - **The librarian countersign was stopped before it changed anything.** Four ledger claims wait for it: algorithms-drive-polarization, llms-persuade-as-well-as-humans, lasting-isolation-residue and trust-migration-from-institutions-to-in-groups. The skeptic's fixes are in; the librarian countersign is still owed.
>
> **Exact resume steps:**
> 1. A skeptic reviews the 8 library notes above.
> 2. The librarian countersigns the 4 ledger claims, and updates "Cards that depend on it" in the two Asimovic notes (they still say the polarization claim cites the DOI with no note).
> 3. A theorist finishes fix pass 1. The scope is `work/gate5/theorist-pass1.md`: check each in-scope item against the partial diff, do review.md and the gen-AI theme, and add `theorist_fix_r5` blocks.
> 4. Then the theorist runs pass 2, the 7 items that wait on notes:
>    - kirk-2025 (companion bot, plus review.md twins);
>    - thomas-2023 (platform bans; also check hypothesis-superspreader-supply-substitution);
>    - wolfowicz-2021 (radicalization acts, plus review.md twins);
>    - almaatouq-2020 (feedback);
>    - bhargavan-2026 (title-only record);
>    - altay-2026 (concentration outside the US; use the wording in `pass2-extra.md`);
>    - dahlke-2026 (share of AI-written falsehood; review.md s12 twin; also the collective-intelligence "719 and 702" fix).
> 5. A skeptic rechecks every file changed in steps 3 and 4, and every ledger claim the librarian countersigned.
> 6. Gate 5 round 6: `random.seed(20261222)`, same method (DECISIONS.md, round 4 and 5 rows). The gate is at most 1 fail of 18, all fixed.
> 7. Then step 5 of the session brief: run validate, pytest, build_index and stats; write HANDOFF.md from `work/HANDOFF-draft.md`; set the next action to "Phase 8: read HANDOFF.md, then synthesis."; delete `work/`; push; stop.


Session of 2026-12-13 (second): finishing phases 4, 5 and 7; phase 8 is reserved for a later session. Live state:

**1. Phase 4: gate 4 passed.** All 40 cases on case procedure version 2 and verified. Red-team round 2 (`random.seed(20261214)`): kony-2012, wall-street-crash-1929, capitol-january-6-2021, justine-sacco-2013, ice-bucket-challenge-2014, silicon-valley-bank-run-2023, bitcoin-bubble-2017, world-trade-center-evacuation-2001; all minor, 0 fails (3+4+5+3+3+2+4+5 = 29 mechanical fixes, wording and locators). `CASE_V2_REQUIRED = True`. Non-blocking librarian requests from the case audits go to HANDOFF.md.

**2. Phase 5 (gate 5 open).** Round 1 (seed 20261216) failed 2 of 18. Reopen: all 32 frontier files re-verified against the reopen bar. Round 2 (seed 20261217) failed 2 of 18 (ashery-2025, kakhbod-2023); both fixed with their citing files and rechecked. Round 3 (seed 20261219) failed 2 of 18 (hypothesis-hostile-content-dose, lu-2023-inoculation-meta); both fixed; a critique-and-revision scan of the 190 cited frontier-2020s notes then fixed 14 more notes and their citers. Round 4 (seed 20261220) failed 3 of 18 (review.md section 4 Unknown, hypothesis-superspreader-supply-substitution, allcott-2024-deactivation-2020-election); all three fixed and re-verified. A cross-file absence check (203 absence statements paired with studies recorded in other files, plus the 21 statements that say the library lacks something) found 10 statements wrong, too wide or resting on an unread study; all fixed, with their twin sentences in review.md, the theme files, one card, one case and one ledger claim, and rechecked. hypothesis-forum-fame-dilutes-signal failed two rechecks (test refuted by construction, then a floor set too low) and was re-posed with a 0.40% pre-surge signal precondition; verified. Round 5 (seed 20261221) failed 3 of 18 (review.md sections 2 and 6 Unknown, frontier-generative-ai-and-synthetic-crowds, frontier-feeds-and-polarization); all three are Unknown bullets already answered by studies recorded in library notes or other frontier files (Asimovic 2021 and 2023, Talk2AI, Wang 2026 HICSS, benjamin-2023). Part B found 0 fails and 5 minor fixes. Next: an exhaustive triage of all 96 live absence lines in review.md and the theme files, librarian notes for the round 5 studies, theorist fixes with twins, skeptic recheck, then round 6 with `random.seed(20261222)`; gate at 1 fail or fewer of 18, all fixed.

**3. Phase 7: gate 7 passed.** Trading, sales and marketing manuals verified and rechecked against procedure-2 cases; all five exam files verified (100 questions, every answer cites cards with grades). Red-team 38 of 190 units (seed 20261218): 0 fails (part A 20 questions: 14 pass, 6 minor; part B 18 rows: 16 pass, 2 minor).

**4. Handoff.** HANDOFF.md, then stop. Phase 8 is not to be started in this session.

## Gates

| phase | gate | status |
|---|---|---|
| 0 scaffold | validator clean on complete skeleton | passed 2026-12-13, pushed |
| 1 library | every seed source verified or marked unverifiable with reason; `mind/` v1 drafted | passed 2026-12-13: 85 of 85 seed notes confirmed and skeptic-signed |
| 2 ledger | every seed claim graded with reasons; grade changes logged | passed 2026-12-13: 70 claims graded and countersigned, 19 grade changes logged |
| 3 map | 80 verified cards, 8+ per branch, every leaf covered, glossary complete | passed 2026-12-13: 136 verified cards, 12+ per branch; red-team audited 225 files (27 cards, 16 claims, 182 sources), 10 failed (4.4%, under the 10% limit), all 10 fixed in place |
| 4 cases | 40 verified cases, every mechanism linked | passed 2026-12-13: all 40 cases converted to case procedure version 2 and strictly audited (verdicts pass or minor after at most one fix loop); red-team round 1 (earlier session) failed 2 of 8; round 2 (`random.seed(20261214)`, 8 cases re-audited from scratch, every timeline entry checked at its location) 0 of 8 failed, 29 mechanical fixes made in place; `CASE_V2_REQUIRED = True` in the validator |
| 5 frontier | 60 verified frontier studies; review passes red-team | open: 335 verified frontier notes; 8 of 32 frontier files verified; `review.md` not written |
| 6 models and methods | tests pass; each simulation documents one result | passed 2026-12-13: 85 tests pass, three simulations each with a reviewed surprising result, six methods guides, scoring script, 12 forecasts logged |
| 7 applications and exams | every application row traces to verified cards; 100 questions | passed 2026-12-13: 3 manuals (90 rows) and 5 exam files (100 questions) skeptic-verified; manuals rechecked against procedure-2 cases (15 fixes, 0 fails); red-team (`random.seed(20261218)`, 38 of 190 units = 20%) 0 fails, 8 mechanical fixes |
| 8 synthesis | full red-team pass, validator clean, README stats accurate | open |

## Counts

<!-- STATS:START -->
| type | total | draft | reviewed | verified | target |
|---|---|---|---|---|---|
| model-card | 136 | 0 | 0 | 136 | 80 |
| source-note (core-50 + bench) | 730 | 0 | 0 | 730 | 66 |
| source-note (frontier-2020s) | 335 | 0 | 0 | 335 | 60 |
| claim | 80 | 0 | 0 | 80 | 60 |
| case | 40 | 0 | 0 | 40 | 40 |
| playbook | 12 | 0 | 0 | 12 | 12 |
| simulation | 4 | 0 | 0 | 0 | 3 |
| exam question | 100 | 0 | 0 | 0 | 100 |
| synthesis | 0 | 0 | 0 | 0 | 1 |

source-note (core-50 + bench): 730 with the source itself confirmed (`verified: true`).

source-note (frontier-2020s): 335 with the source itself confirmed (`verified: true`).

Cards per branch: 1: 17, 2: 19, 3: 18, 4: 18, 5: 12, 6: 18, 7: 20, 8: 14
Claim grades: contested: 51, dead: 14, hypothesis: 6, solid: 9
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
