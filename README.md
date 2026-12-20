# crowd-mind

The working mind of an expert crowd psychologist: a verified, navigable knowledge base plus the reasoning procedures used to explain, predict and influence collective behavior.

## What it lets you do

1. **Explain** any crowd event: name the mechanism and the two strongest rival explanations.
2. **Predict**: produce calibrated, dated, checkable forecasts about crowds.
3. **Intervene**: design an ethical message, offer or position that moves a crowd, and state how it fails.

Every factual claim carries an evidence grade (`solid`, `contested`, `dead`, `hypothesis`) and a verified source.

## How to use it

- Start with [mind/01-reasoning-protocol.md](mind/01-reasoning-protocol.md): the fixed sequence for any question.
- Find mechanisms in [INDEX.md](INDEX.md) and terms in [GLOSSARY.md](GLOSSARY.md).
- Check what is true in [ledger/LEDGER.md](ledger/LEDGER.md).
- Read comparable events in [cases/CASES.md](cases/CASES.md).
- In Claude Code: `/ask why did X go viral`, `/autopsy <event>`, `/forecast <question>`, `/verify <path>`, `/update-ledger <claim>`.

## Layout

| folder | holds |
|---|---|
| `mind/` | how the expert thinks: protocol, selector, questions, playbooks |
| `map/` | what the expert knows: model cards in eight branches |
| `ledger/` | graded claims and the changelog of grade changes |
| `library/` | one source note per work, with verification record |
| `cases/` | autopsies of real crowd events |
| `frontier/` | the post-2020 crowd: shown, suspected, unknown |
| `methods/`, `simulations/`, `forecasts/` | evidence literacy, runnable models, the scoreboard |
| `applications/`, `exams/`, `synthesis/` | field manuals, question bank, unified model |
| `tools/` | validator, index builder, stats |

## Current stats

<!-- STATS:START -->
Phases 0 to 7 are closed as of 2026-12-20. Gates 0 to 4, 6 and 7 passed. Gate 5 was closed by owner decision with residual defects: the last red-team round failed 4 of 30 units, against a 10% bar. All failed units were fixed. Weak spots are listed in [HANDOFF.md](HANDOFF.md). Phase 8 (synthesis) has not been started.

| type | total | draft | reviewed | verified | target |
|---|---|---|---|---|---|
| model-card | 136 | 0 | 0 | 136 | 80 |
| source-note (core-50 + bench) | 735 | 0 | 0 | 735 | 66 |
| source-note (frontier-2020s) | 452 | 0 | 0 | 452 | 60 |
| claim | 80 | 0 | 0 | 80 | 60 |
| case | 40 | 0 | 0 | 40 | 40 |
| playbook | 12 | 0 | 0 | 12 | 12 |
| simulation | 4 | 0 | 0 | 0 | 3 |
| exam question | 100 | 0 | 0 | 0 | 100 |
| synthesis | 0 | 0 | 0 | 0 | 1 |

source-note (core-50 + bench): 735 with the source itself confirmed (`verified: true`).

source-note (frontier-2020s): 452 with the source itself confirmed (`verified: true`).

Cards per branch: 1: 17, 2: 19, 3: 18, 4: 18, 5: 12, 6: 18, 7: 20, 8: 14
Claim grades: contested: 52, dead: 14, hypothesis: 6, solid: 8
Forecasts: 12 logged, 0 resolved
<!-- STATS:END -->

Build status and next action: [PROGRESS.md](PROGRESS.md). Standing rules: [CLAUDE.md](CLAUDE.md). Judgment calls: [DECISIONS.md](DECISIONS.md).

## Limits

This is a research knowledge base. It is not trading advice. Persuasion material covers real proof only; fabricated social proof is described only so it can be detected.
