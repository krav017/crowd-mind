# library: the sources

## Purpose

One source note per work. `core-50/` holds the fifty core works (some entries pair two works, each gets its own note). `bench/` is the next tier. `frontier-2020s/` holds studies from 2020 onward. `open-texts/` holds full texts only when public domain or openly licensed. `BIBLIOGRAPHY.md` is generated. Owned by the librarian.

## File template

```
---
id: <slug: firstauthor-year-keyword>
type: source-note
title: <full title>
authors: [<Surname, Given>, ...]
year: <YYYY>
venue: <journal, publisher or series>
doi_or_url: <DOI or stable URL>
verified: true | false
verified_via: <the URL actually opened that confirmed the record>
verified_on: <YYYY-MM-DD>
unverified_reason:        # required when verified is false
access: open | paywalled | book
tier: A | B | C | D | E | F | G | bench | frontier
evidence_type: primary-study | replication | meta-analysis | large-preregistered | review | book | theory | critique | dataset | report
independence_group:       # optional: same value for papers that share one dataset or lab
status: draft | reviewed | verified
author_agent: librarian
reviewer_agent:
last_checked: <YYYY-MM-DD>
---
## Thesis
## Method
## Key findings
Numbers only if read on an opened page.
## Replication and critique
Retractions, failed replications, major critiques, with links to their source notes where they exist.
## What it changes in the map
## Cards that depend on it
```
Own words only. At most one quote, under 15 words.

Current count: 1189
