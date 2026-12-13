# Progress

**Phases 4, 5 and 7 are open at once (session paused 2026-12-13).** Gates 0, 1, 2, 3 and 6 passed. Gate 4 failed its first red-team and is reopened. No workflow is running: the three in flight were stopped by the orchestrator at the owner's request to wrap up. Workflow run ids cannot be resumed from a new session; continue from the file states below.

## Next action

Do these in order. Each list below is exact as of the last commit.

**1. Phase 4, finish the reopen (gate 4 is open).** The first red-team failed 2 of 8 sampled cases (25%, limit 10%). The stricter from-scratch re-audit then failed 4 of the first 4 further cases it checked (all fixed in place). So the first-pass case reviews are not reliable and every case needs the strict audit.
- Strict audit done, fixed in place (12): `facebook-emotional-contagion-2014`, `qanon-2017-2021`, `us-housing-bubble-2008`, `freedom-summer-1964`, `tea-party-2009`, `astroworld-2021`, `london-bombings-2005`, `world-trade-center-evacuation-2001`, `covid-infodemic-2020`, `ice-bucket-challenge-2014`, `ira-troll-farm-2016`, `justine-sacco-2013`.
- Strict audit still owed (28): every other file in `cases/`. They carry `status: verified` from the first pass only; treat that as provisional. `tiktok-tics-2021` was mid-audit when the run was stopped and holds partial edits: audit it first. `kony-2012`, `meta-election-studies-2020` and `war-of-the-worlds-1938` were also mid-audit (no edits saved).
- The audit brief to reuse is the `AUDIT` prompt in DECISIONS.md (entry "strict case audit brief").
- Then the librarian applies the source-note corrections listed in DECISIONS.md (entry "librarian requests from case audits") plus any new ones.
- Then a second red-team on a new seeded sample of 8 from all 40 (`random.seed(20261214)` over the sorted case list). Gate 4 closes only on 0 fails.

**2. Phase 5, finish the frontier (gate 5 is open).** All 8 theme files `frontier/frontier-*.md` and 24 `frontier/hypothesis-*.md` files are written. Skeptic-verified: the themes `feeds-and-polarization` and `misinformation-and-correction` with their 6 hypothesis files (8 files; in that review 4 of 8 had unsupported content removed or downgraded). Still `status: draft` and owed a full skeptic review: the other 6 theme files and 18 hypothesis files (`grep -L "status: verified" frontier/*.md`); two of these were mid-review when stopped, so re-review from scratch. Then: theorist writes `frontier/review.md` (shown, suspected, unknown; hypothesis table) from the verified theme files only; skeptic red-teams it. It does not exist yet.

**3. Phase 7, finish reviews (gate 7 is open).** Written: three field manuals and five exam files (100 questions, `### Q1` to `### Q100`). Skeptic-verified: `applications/marketing/crowd-patterns-in-marketing.md` only. Owed a full skeptic review (every row, every question): `applications/trading/crowd-patterns-in-markets.md`, `applications/sales/crowd-patterns-in-sales.md`, and all five `exams/exam-*.md`. Recheck manual rows that cite cases after gate 4 closes.

**4. Phase 8.** `synthesis/unified-model.md` (about ten pages), skeptic attack, final `mind/` pass, rebuild indexes, full-repo red-team, README stats block check.

Known small debts: `tools/stats.py` counts `simulations/forecast_scoring` as a fourth simulation and reports simulations with no status; a ledger claim on "consistent minorities change private attitudes" is still missing (would be `contested`).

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
