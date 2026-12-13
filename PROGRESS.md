# Progress

**Phase: 3, map (in progress).** Gates 0, 1 and 2 passed and pushed on 2026-12-13.

## Next action

Three things are in flight. (1) Red-team for gates 1 to 3 (seeded 20% sample: 27 cards, 16 claims, 182 source notes, `random.seed(20261213)` over sorted file lists): if more than 10% fail, phase 3 reopens; otherwise fix fails, log grade changes, close gate 3. (2) `mind/` v2 rewrite with card links, then skeptic review. (3) Phase 4: 40 case autopsies in 20 batches of two (librarian sources, analyst writes, skeptic verifies, one revise loop); a case with `status: draft` and a `review:` block needs a rewrite; planned slugs are in the phase 4 workflow and `DECISIONS.md`. After these: phase 5 (`frontier/review.md`, one file per open hypothesis; the 60-study count is met), phase 7 (applications, 100 exam questions), phase 8 (synthesis, final red-team).

## Gates

| phase | gate | status |
|---|---|---|
| 0 scaffold | validator clean on complete skeleton | passed 2026-12-13, pushed |
| 1 library | every seed source verified or marked unverifiable with reason; `mind/` v1 drafted | passed 2026-12-13: 85 of 85 seed notes confirmed and skeptic-signed |
| 2 ledger | every seed claim graded with reasons; grade changes logged | passed 2026-12-13: 70 claims graded and countersigned, 19 grade changes logged |
| 3 map | 80 verified cards, 8+ per branch, every leaf covered, glossary complete | content complete 2026-12-13 (136 verified cards, 12+ per branch); red-team pass running |
| 4 cases | 40 verified cases, every mechanism linked | open |
| 5 frontier | 60 verified frontier studies; review passes red-team | open |
| 6 models and methods | tests pass; each simulation documents one result | passed 2026-12-13: 85 tests pass, three simulations each with a reviewed surprising result, six methods guides, scoring script, 12 forecasts logged |
| 7 applications and exams | every application row traces to verified cards; 100 questions | open |
| 8 synthesis | full red-team pass, validator clean, README stats accurate | open |

## Counts

<!-- STATS:START -->
| type | total | draft | reviewed | verified | target |
|---|---|---|---|---|---|
| model-card | 136 | 0 | 0 | 136 | 80 |
| source-note (core-50 + bench) | 634 | 0 | 0 | 634 | 66 |
| source-note (frontier-2020s) | 277 | 0 | 0 | 277 | 60 |
| claim | 80 | 0 | 0 | 80 | 60 |
| case | 0 | 0 | 0 | 0 | 40 |
| playbook | 12 | 12 | 0 | 0 | 12 |
| simulation | 4 | 0 | 0 | 0 | 3 |
| exam question | 0 | 0 | 0 | 0 | 100 |
| synthesis | 0 | 0 | 0 | 0 | 1 |

source-note (core-50 + bench): 634 with the source itself confirmed (`verified: true`).

source-note (frontier-2020s): 277 with the source itself confirmed (`verified: true`).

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
