# Progress

**Phase: 3, map (in progress).** Gates 0, 1 and 2 passed and pushed on 2026-12-13.

## Next action

Phase 3: 136 planned cards in 42 sub-branch batches (the list is in each `map/<branch>/<sub-branch>/README.md`). Per batch: librarian fills source gaps, theorist writes, skeptic verifies, one revise loop. A card with `status: draft` and a `review:` block failed and needs a rewrite; a planned card with no file is not written yet. Also open from phase 2: the follow-up that splits narrow solid claims from the 16 claims downgraded to contested, and the repair of 11 failed bench source notes (`status: draft` with `review:`). The orchestrator adds new grade changes to `ledger/changelog.md`. After the gate: rewrite `mind/` with card links.

## Gates

| phase | gate | status |
|---|---|---|
| 0 scaffold | validator clean on complete skeleton | passed 2026-12-13, pushed |
| 1 library | every seed source verified or marked unverifiable with reason; `mind/` v1 drafted | passed 2026-12-13: 85 of 85 seed notes confirmed and skeptic-signed |
| 2 ledger | every seed claim graded with reasons; grade changes logged | passed 2026-12-13: 70 claims graded and countersigned, 19 grade changes logged |
| 3 map | 80 verified cards, 8+ per branch, every leaf covered, glossary complete | open |
| 4 cases | 40 verified cases, every mechanism linked | open |
| 5 frontier | 60 verified frontier studies; review passes red-team | open |
| 6 models and methods | tests pass; each simulation documents one result | open |
| 7 applications and exams | every application row traces to verified cards; 100 questions | open |
| 8 synthesis | full red-team pass, validator clean, README stats accurate | open |

## Counts

<!-- STATS:START -->
| type | total | draft | reviewed | verified | target |
|---|---|---|---|---|---|
| model-card | 0 | 0 | 0 | 0 | 80 |
| source-note (core-50 + bench) | 352 | 11 | 0 | 341 | 66 |
| source-note (frontier-2020s) | 148 | 0 | 0 | 148 | 60 |
| claim | 70 | 0 | 0 | 70 | 60 |
| case | 0 | 0 | 0 | 0 | 40 |
| playbook | 12 | 12 | 0 | 0 | 12 |
| simulation | 0 | 0 | 0 | 0 | 3 |
| exam question | 0 | 0 | 0 | 0 | 100 |
| synthesis | 0 | 0 | 0 | 0 | 1 |

source-note (core-50 + bench): 351 with the source itself confirmed (`verified: true`).

source-note (frontier-2020s): 148 with the source itself confirmed (`verified: true`).

Cards per branch: 1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0, 8: 0
Claim grades: contested: 48, dead: 14, hypothesis: 6, solid: 2
Forecasts: 0 logged, 0 resolved
<!-- STATS:END -->

## Blockers

None. (A first push was rejected for missing GitHub access; fixed by the owner the same day.)

## Session log

- 2026-12-13: Phase 0. Tree, READMEs, `CLAUDE.md`, five agents, five commands, templates, three tools. Validator clean.
- 2026-12-13: Phase 1. 85 seed source notes written, 56 skeptic-signed; `mind/` v1 (9 files, 12 playbooks) drafted; Le Bon and Mackay open texts added. Phase 2 started.
- 2026-12-13: Phase 1 gate passed. All 85 seed source notes confirmed against a fetched record and signed by the skeptic. Known limit: the Canetti, Hoffer, Bernays and Reicher-Stott 2011 notes confirm the book record but summarise content without an opened full text; each note says so.
- 2026-12-13: Phase 2 gate passed. 70 claims (40 seeds, 30 added), all countersigned. Final seed outcome: 2 solid, 48 contested, 14 dead, 6 hypothesis. 16 of 19 changes are solid to contested: the skeptic required a real replication, meta-analysis or large preregistered study and independent labs. Library grew to 500 notes. Phase 3 card list fixed at 136 cards.
