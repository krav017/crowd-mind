# crowd-mind

The working mind of an expert crowd psychologist: a verified, navigable knowledge base plus the reasoning procedures used to explain, predict and influence collective behavior.

## What it lets you do

1. **Explain** any crowd event: name the mechanism and the two strongest rival explanations.
2. **Predict**: produce calibrated, dated, checkable forecasts about crowds.
3. **Intervene**: design an ethical message, offer or position that moves a crowd, and state how it fails.

Every factual claim carries an evidence grade (`solid`, `contested`, `dead`, `hypothesis`) and a verified source.

## How to use it

- Owner summary: [FINAL.md](FINAL.md). What the mind knows, where it is weakest, how to use it for trading, marketing and sales.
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
All nine phases (0 to 8) are closed as of 2026-12-30. Gates 0 to 4, 6 and 7 passed. Gates 5 and 8 were closed by owner decision with residual defects: the last full-repo red-team round failed 61 of 347 units (17.6%), against a 10% bar. Every failed unit was fixed and signed. Start with [FINAL.md](FINAL.md): what the mind knows, where it is weakest, how to use it. Weak spots and open requests are in [HANDOFF.md](HANDOFF.md).

| type | total | draft | reviewed | verified | target |
|---|---|---|---|---|---|
| model-card | 136 | 0 | 0 | 136 | 80 |
| source-note (core-50 + bench) | 736 | 0 | 0 | 736 | 66 |
| source-note (frontier-2020s) | 464 | 0 | 0 | 464 | 60 |
| claim | 84 | 0 | 0 | 84 | 60 |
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

source-note (core-50 + bench): 736 with the source itself confirmed (`verified: true`).

source-note (frontier-2020s): 464 with the source itself confirmed (`verified: true`).

Exam questions and application rows take the status of the file that holds them (5 exam files, 3 manuals).
Simulations: cascade: verified, contagion: verified, threshold: verified (status from each simulation README).
Cards per branch: 1: 17, 2: 19, 3: 18, 4: 18, 5: 12, 6: 18, 7: 20, 8: 14
Claim grades: contested: 57, dead: 14, hypothesis: 6, solid: 7
Forecasts: 12 logged, 0 resolved
<!-- STATS:END -->

Build status and next action: [PROGRESS.md](PROGRESS.md). Standing rules: [CLAUDE.md](CLAUDE.md). Judgment calls: [DECISIONS.md](DECISIONS.md).

## Limits

This is a research knowledge base. It is not trading advice. Persuasion material covers real proof only; fabricated social proof is described only so it can be detected.
