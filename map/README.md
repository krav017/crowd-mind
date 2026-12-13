# map: what the expert knows

## Purpose

The mind map as folders. Eight branches. Each leaf of the map is at least one model card at `map/<branch>/<sub-branch>/<card>.md`. Owned by the theorist. Cards may cite only sources the librarian has verified.

Evidence grades:

- `solid`: replicated, with known limits. Needs at least two verified, independent sources (different first authors or labs), at least one of them a replication, a meta-analysis or a large preregistered study.
- `contested`: real evidence on both sides, or a single famous study without independent confirmation. Hold loosely.
- `dead`: the claim as popularly stated failed replication, was refuted by archival work, or has no traceable evidence. Describe it; never cite it as fact.
- `hypothesis`: plausible, mostly post-2020, not yet tested directly. Must come with a proposed test.

## File template

```
---
id: <slug, equal to the file name>
type: model-card
title: <short name of the model>
branch: <1-8>
grade: solid | contested | dead | hypothesis
sources: [<library slugs, verified only>]
related: [<card slugs>]
status: draft | reviewed | verified
author_agent: theorist
reviewer_agent:
last_checked: <YYYY-MM-DD>
glossary: {}            # optional extra terms: {term: one-line definition}
---
## Claim
One sentence.
## Mechanism
How it works, step by step.
## Boundary conditions
When it holds, when it fails.
## Evidence
Key studies, design, size of effect if verified. Cite as [[source-slug]].
## Best counter-evidence
## Rival explanations
## Real example
## How to use it
Trading, marketing, sales, where relevant. No buy or sell instructions.
## How it fails or backfires
## Diagnostic questions
What to ask to detect this in the wild.
```

Current count: 136
