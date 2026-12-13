# Progress

**Phases 4, 5 and 7 are open at once (session paused 2026-12-13).** Gates 0, 1, 2, 3 and 6 passed. Gate 4 failed its first red-team and is reopened. No workflow is running: the three in flight were stopped by the orchestrator at the owner's request to wrap up. Workflow run ids cannot be resumed from a new session; continue from the file states below.

## Next action

Session of 2026-12-13 (second): finishing phases 4, 5 and 7; phase 8 is reserved for a later session. Live state:

**1. Phase 4 (gate 4 open).** Case procedure version 2 is in force (`cases/README.md`; validator checks it on `procedure: 2` cases).
- Converted and strictly audited under procedure 2, verified (18): tiktok-tics-2021, kony-2012, meta-election-studies-2020, war-of-the-worlds-1938, bitcoin-bubble-2017, crypto-cycle-2021, dot-com-bubble-2000, flash-crash-2010, gamestop-2021, silicon-valley-bank-run-2023, south-sea-bubble-1720, tulip-mania-1637, wall-street-crash-1929, hillsborough-1989, itaewon-crush-2022, mina-hajj-crush-2015, love-parade-2010, the-who-cincinnati-1979.
- In progress (chunk 3, 10 cases): london-riots-2011, st-pauls-riot-1980, black-lives-matter-2020, capitol-january-6-2021, gezi-park-2013, tahrir-square-2011, gilets-jaunes-2018, hong-kong-protests-2019, leipzig-monday-demonstrations-1989, occupy-wall-street-2011.
- Still owed (chunk 4, the 12 cases strictly audited in the first session; re-check against the version 2 rules only): facebook-emotional-contagion-2014, qanon-2017-2021, us-housing-bubble-2008, freedom-summer-1964, tea-party-2009, astroworld-2021, london-bombings-2005, world-trade-center-evacuation-2001, covid-infodemic-2020, ice-bucket-challenge-2014, ira-troll-farm-2016, justine-sacco-2013. Pass the DECISIONS.md "librarian requests from case audits" items with this chunk.
- Then: seeded red-team of 8 (`random.seed(20261214)` over the sorted case list); gate closes on 0 fails; on a fail, fix and redraw with a new seed. Then set `CASE_V2_REQUIRED = True` in `tools/validate.py`.
- Non-blocking librarian requests from the case conversions (page locators for report notes, extra official accounts) are collected per chunk; to be listed in HANDOFF.md.

**2. Phase 5 (gate 5 open).** 29 of 32 frontier files verified; 7 first-pass fails, all rewritten; last 3 (forum-fame, stockpiling, tic-wave) in skeptic re-review. `frontier/review.md` being written by the theorist. Then red-team: review.md always, plus a seeded 20% of the 32 frontier files, plus 10 frontier-2020s notes cited in review.md; gate closes at 10% or fewer fails, all fixed. About 30 new or edited library notes still need a skeptic signature (list in the next commit's PROGRESS update).

**3. Phase 7 (gate 7 open).** Owed: full skeptic review of applications/trading and applications/sales manuals and the five exam files; every manual row must trace to verified cards and cases; every exam answer must cite cards with grades. Known stale labels: applications/trading/crowd-patterns-in-markets.md (exchange-after-first-estimates-helps is now contested), methods/forecasting.md ~119, exams/exam-predict-and-forecast.md ~87. Then red-team 20%; gate at 10% or fewer fails.

**4. Handoff.** HANDOFF.md, then stop. Phase 8 is not to be started in this session.

## Gates

| phase | gate | status |
|---|---|---|
| 0 scaffold | validator clean on complete skeleton | passed 2026-12-13, pushed |
| 1 library | every seed source verified or marked unverifiable with reason; `mind/` v1 drafted | passed 2026-12-13: 85 of 85 seed notes confirmed and skeptic-signed |
| 2 ledger | every seed claim graded with reasons; grade changes logged | passed 2026-12-13: 70 claims graded and countersigned, 19 grade changes logged |
| 3 map | 80 verified cards, 8+ per branch, every leaf covered, glossary complete | passed 2026-12-13: 136 verified cards, 12+ per branch; red-team audited 225 files (27 cards, 16 claims, 182 sources), 10 failed (4.4%, under the 10% limit), all 10 fixed in place |
| 4 cases | 40 verified cases, every mechanism linked | reopened 2026-12-13: 40 cases written and first-pass verified; first red-team failed (2 of 8); strict re-audit done for 12 of 40 |
| 5 frontier | 60 verified frontier studies; review passes red-team | open: 335 verified frontier notes; 8 of 32 frontier files verified; `review.md` not written |
| 6 models and methods | tests pass; each simulation documents one result | passed 2026-12-13: 85 tests pass, three simulations each with a reviewed surprising result, six methods guides, scoring script, 12 forecasts logged |
| 7 applications and exams | every application row traces to verified cards; 100 questions | open: 3 manuals and 100 questions written; 1 of 8 files verified |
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
