# Progress

**Phase: 2, ledger (in progress).** Phase 0 and phase 1 gates passed and pushed on 2026-12-13.

## Next action

Phase 2: 66 claims in 14 groups (librarian sources, skeptic grades, librarian countersigns). When the agents finish: write `ledger/changelog.md` from the reported grade changes, rebuild indexes, validate, close the gate. Any claim file with `status: draft` still needs its countersign. Then phase 3: 80 model cards.

## Gates

| phase | gate | status |
|---|---|---|
| 0 scaffold | validator clean on complete skeleton | passed 2026-12-13, pushed |
| 1 library | every seed source verified or marked unverifiable with reason; `mind/` v1 drafted | passed 2026-12-13: 85 of 85 seed notes confirmed and skeptic-signed |
| 2 ledger | every seed claim graded with reasons; grade changes logged | open |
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
| source-note (core-50 + bench) | 76 | 0 | 0 | 76 | 66 |
| source-note (frontier-2020s) | 9 | 0 | 0 | 9 | 60 |
| claim | 0 | 0 | 0 | 0 | 60 |
| case | 0 | 0 | 0 | 0 | 40 |
| playbook | 12 | 12 | 0 | 0 | 12 |
| simulation | 0 | 0 | 0 | 0 | 3 |
| exam question | 0 | 0 | 0 | 0 | 100 |
| synthesis | 0 | 0 | 0 | 0 | 1 |

source-note (core-50 + bench): 76 with the source itself confirmed (`verified: true`).

source-note (frontier-2020s): 9 with the source itself confirmed (`verified: true`).

Cards per branch: 1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0, 8: 0
Claim grades: none
Forecasts: 0 logged, 0 resolved
<!-- STATS:END -->

## Blockers

None. (A first push was rejected for missing GitHub access; fixed by the owner the same day.)

## Session log

- 2026-12-13: Phase 0. Tree, READMEs, `CLAUDE.md`, five agents, five commands, templates, three tools. Validator clean.
- 2026-12-13: Phase 1. 85 seed source notes written, 56 skeptic-signed; `mind/` v1 (9 files, 12 playbooks) drafted; Le Bon and Mackay open texts added. Phase 2 started.
- 2026-12-13: Phase 1 gate passed. All 85 seed source notes confirmed against a fetched record and signed by the skeptic. Known limit: the Canetti, Hoffer, Bernays and Reicher-Stott 2011 notes confirm the book record but summarise content without an opened full text; each note says so.
