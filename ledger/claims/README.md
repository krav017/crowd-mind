# ledger/claims: one file per claim

## Purpose

Each file states one claim as popularly made, grades it, lists supporting and opposing verified sources, and says what would change the grade.

## File template

```
---
id: <slug>
type: claim
claim: <one sentence, as popularly stated>
grade: solid | contested | dead | hypothesis
supporting: [<library slugs>]
opposing: [<library slugs>]
status: draft | reviewed | verified
author_agent: skeptic
reviewer_agent:
last_checked: <YYYY-MM-DD>
grade_history:
  - {date: <YYYY-MM-DD>, grade: <grade>, reason: <why>}
---
## Why this grade
## What would change the grade
```

Current count: 80
