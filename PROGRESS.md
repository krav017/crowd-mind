# Progress

**Phase: 3, map (in progress).** Gates 0, 1 and 2 passed and pushed on 2026-12-13.

## Next action

Close the phase 3 gate: wait for the red-team pass (seeded 20% sample: 27 cards, 16 claims, 182 source notes; sample list regenerable with `random.seed(20261213)` over sorted file lists). If more than 10% of audited files fail, phase 3 reopens; otherwise fix the fails, log any grade change in `ledger/changelog.md`, close the gate. In flight at the same time: `mind/` v2 rewrite with card links (then skeptic review), and phase 6 (three simulations, six methods guides, forecast scoring script and 12 seed forecasts). Next after the gate: phase 4, 40 case autopsies (10 per domain, required cases listed in `cases/*/README.md`), then phase 5 `frontier/review.md` and hypothesis files (the 60-study target is already met), phase 7, phase 8.

## Gates

| phase | gate | status |
|---|---|---|
| 0 scaffold | validator clean on complete skeleton | passed 2026-12-13, pushed |
| 1 library | every seed source verified or marked unverifiable with reason; `mind/` v1 drafted | passed 2026-12-13: 85 of 85 seed notes confirmed and skeptic-signed |
| 2 ledger | every seed claim graded with reasons; grade changes logged | passed 2026-12-13: 70 claims graded and countersigned, 19 grade changes logged |
| 3 map | 80 verified cards, 8+ per branch, every leaf covered, glossary complete | content complete 2026-12-13 (136 verified cards, 12+ per branch); red-team pass running |
| 4 cases | 40 verified cases, every mechanism linked | open |
| 5 frontier | 60 verified frontier studies; review passes red-team | open |
| 6 models and methods | tests pass; each simulation documents one result | open |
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
| simulation | 0 | 0 | 0 | 0 | 3 |
| exam question | 0 | 0 | 0 | 0 | 100 |
| synthesis | 0 | 0 | 0 | 0 | 1 |

source-note (core-50 + bench): 634 with the source itself confirmed (`verified: true`).

source-note (frontier-2020s): 277 with the source itself confirmed (`verified: true`).

Cards per branch: 1: 17, 2: 19, 3: 18, 4: 18, 5: 12, 6: 18, 7: 20, 8: 14
Claim grades: contested: 51, dead: 14, hypothesis: 6, solid: 9
Forecasts: 0 logged, 0 resolved
<!-- STATS:END -->

## Blockers

None. (A first push was rejected for missing GitHub access; fixed by the owner the same day.)

## Session log

- 2026-12-13: Phase 0. Tree, READMEs, `CLAUDE.md`, five agents, five commands, templates, three tools. Validator clean.
- 2026-12-13: Phase 1. 85 seed source notes written, 56 skeptic-signed; `mind/` v1 (9 files, 12 playbooks) drafted; Le Bon and Mackay open texts added. Phase 2 started.
- 2026-12-13: Phase 1 gate passed. All 85 seed source notes confirmed against a fetched record and signed by the skeptic. Known limit: the Canetti, Hoffer, Bernays and Reicher-Stott 2011 notes confirm the book record but summarise content without an opened full text; each note says so.
- 2026-12-13: Phase 2 gate passed. 70 claims (40 seeds, 30 added), all countersigned. Final seed outcome: 2 solid, 48 contested, 14 dead, 6 hypothesis. 16 of 19 changes are solid to contested: the skeptic required a real replication, meta-analysis or large preregistered study and independent labs. Library grew to 500 notes. Phase 3 card list fixed at 136 cards.
- 2026-12-13: Phase 3 content complete. 136 cards written and skeptic-verified (126 contested, 4 solid, 3 dead, 3 hypothesis approx; see INDEX.md). Library at 911 verified notes. Phase 2 follow-up added 10 narrow claims; ledger at 80 claims (9 solid). Red-team for gates 1 to 3 launched as one pass. Phase 6 started early because it does not depend on the map.
