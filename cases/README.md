# cases: case autopsies

## Purpose

Autopsies of real crowd events in four domains: `physical/`, `markets/`, `digital/`, `movements/`. At least 10 per domain. `CASES.md` is generated. Owned by the analyst. Every mechanism named must link to an existing model card.

## File template

```
---
id: <slug>
type: case
title: <event name and year>
domain: physical | markets | digital | movements
event_date: <YYYY or YYYY-MM-DD>
mechanisms: [<card slugs>]
sources: [<library slugs, verified only>]
status: draft | reviewed | verified
author_agent: analyst
reviewer_agent:
last_checked: <YYYY-MM-DD>
---
## Timeline
## Who moved first
## Mechanisms that fired
Each mechanism as a [[card-slug]] link with the evidence that it operated.
## Rival explanations
## What was foreseeable
## What stayed unpredictable
## Lessons
## Sources
```

Current count: 41
