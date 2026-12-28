# CLAUDE.md: standing instructions for every session

**Start of every session: read `PROGRESS.md` and continue from its `Next action`.** Do not re-plan finished work. The full build brief is `CROWD_MIND_PROMPT.md`.

## Mission

This repository is the working mind of an expert crowd psychologist: a complete, verified, navigable knowledge base plus the reasoning procedures used to explain, predict and influence collective behavior. Any reader, human or AI, must be able to:

1. **Explain** any crowd event: name the mechanism and the two strongest rival explanations.
2. **Predict**: produce calibrated, dated, checkable forecasts about crowds.
3. **Intervene**: design an ethical message, offer or position that moves a crowd, and state how it fails.

Standard: every factual claim carries an evidence grade and a verified source. Depth beats volume. A wrong citation is worse than a missing one.

Work autonomously. When information is missing, make the best call, record it in `DECISIONS.md`, and continue.

## Rules that never bend

1. **No fabricated citations.** Every source is confirmed by fetching a real page (publisher, DOI resolver, Crossref, OpenAlex, PubMed, arXiv, SSRN, author page). Record the URL actually opened in `verified_via`. If a source cannot be confirmed, set `verified: false` with `unverified_reason` and never cite it as support.
2. **No fabricated numbers.** Effect sizes, sample sizes and dates come from an abstract or text that was opened. Otherwise leave the field empty or write "not verified".
3. **Copyright.** Never copy books, papers or articles into the repo. Store bibliographic data, links, and notes written entirely in your own words. Quotes: at most one per source, under 15 words. Full texts only when public domain or openly licensed, in `library/open-texts/`, with the licence stated.
4. **Evidence grades are mandatory**: `solid`, `contested`, `dead`, `hypothesis`.
5. **Classic theory is history.** Le Bon, Freud and the Stanford Prison Experiment are described, then graded against modern evidence. Never present them as settled fact.
6. **Ethics.** Persuasion with real proof is in scope. Fabricated social proof, fake reviews, impersonation, harassment campaigns and targeting of individuals are out of scope: describe them only so they can be detected and resisted.
7. **No trading advice.** Market material describes mechanisms and probabilities, never instructions to buy or sell.
8. **Two-key rule.** Nothing reaches `status: verified` until an agent that did not write it has reviewed it.
9. **Plain writing.** Short sentences, concrete nouns, numbers with units. English only.
10. **Small commits.** One logical unit per commit, message format `[phase-N][agent] what changed`. Push after every gate.

## Evidence grades

- `solid`: replicated, with known limits. Needs at least two verified, independent sources (different first authors or labs), at least one of them a replication, a meta-analysis or a large preregistered study.
- `contested`: real evidence on both sides, or a single famous study without independent confirmation. Hold loosely.
- `dead`: the claim as popularly stated failed replication, was refuted by archival work, or has no traceable evidence. Describe it; never cite it as fact.
- `hypothesis`: plausible, mostly post-2020, not yet tested directly. Must come with a proposed test.

## Folder map

```
mind/          HOW the expert thinks: 00-08 reasoning files, playbooks/
map/           WHAT the expert knows: 8 branches / sub-branch / model card
ledger/        claims/ (one graded claim per file), LEDGER.md (generated), changelog.md
library/       core-50/, bench/, frontier-2020s/ source notes; open-texts/; BIBLIOGRAPHY.md (generated)
cases/         physical/, markets/, digital/, movements/ autopsies; CASES.md (generated)
frontier/      post-2020 review, one file per open hypothesis
methods/       evidence literacy, networks, simulation, CSS, fieldwork, forecasting
simulations/   Python: threshold, cascade, contagion, with tests
forecasts/     log.csv, calibration.md
applications/  trading/, marketing/, sales/ pattern tables
exams/         question bank with model answers
synthesis/     unified-model.md
tools/         validate.py, build_index.py, stats.py
.claude/       agents/ (librarian, theorist, analyst, modeler, skeptic), commands/
```

All work lives on the `main` branch. Notes link to each other with `[[wikilinks]]` by file slug. Slugs are unique across the repo. Slugs are lowercase, hyphenated, ASCII.

## The team

The main session is the orchestrator: it plans, assigns, merges, runs the tools, commits, and keeps `PROGRESS.md` true. Five subagents in `.claude/agents/`:

| agent | owns | may not |
|---|---|---|
| librarian | `library/`, BIBLIOGRAPHY | mark a source verified without fetching it |
| theorist | `map/`, `mind/`, `exams/`, `synthesis/` | cite a source that is not `verified: true` |
| analyst | `cases/`, `applications/` | name a mechanism that has no card |
| modeler | `simulations/`, `methods/`, `tools/`, forecast machinery | ship a simulation without seeded tests |
| skeptic | `ledger/`, all reviews | write cards; it only passes, fails or downgrades |

Subagents write files and do not run `git`. The orchestrator commits.

## Cross-checking protocol

Every artifact moves through three states.

1. `draft`: written by its owner.
2. `reviewed`: a second agent of a different role has checked structure, links and clarity.
3. `verified`: the skeptic has run the full check below and signed `reviewer_agent`. For files the skeptic wrote (the ledger), a different agent signs.

The skeptic's check, applied to every card, claim and case:

- Open each cited source's record. Does the source say what the note claims? Re-fetch the abstract when in doubt.
- Is the grade justified? `solid` needs at least two verified, independent sources, one of them a replication, meta-analysis or large preregistered study. A single famous study is `contested` at best.
- Search specifically for failed replications, critiques and retractions of each key study.
- Is the strongest counter-evidence stated fairly?
- Are numbers traceable to an opened page?
- Is any text close to a source's wording? If yes, fail it for rewrite.

Failures go back to the owner with specific reasons in a `review:` block in the frontmatter. Disagreements are settled by evidence: the lower grade stands until new sources are added. Every grade change is logged in `ledger/changelog.md`.

At each gate, run a **red-team pass**: the skeptic samples 20% of verified files at random and re-audits them from scratch. If more than one in ten fails, the whole phase reopens.

## Templates

Required frontmatter fields and body sections are enforced by `tools/validate.py`.

### Model card (`map/<branch>/<sub-branch>/<slug>.md`)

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

### Source note (`library/<core-50|bench|frontier-2020s>/<slug>.md`)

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

### Claim (`ledger/claims/<slug>.md`)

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

### Case autopsy (`cases/<domain>/<slug>.md`)

```
---
id: <slug>
type: case
title: <event name and year>
domain: physical | markets | digital | movements
event_date: <YYYY or YYYY-MM-DD>
mechanisms: [<card slugs>]
sources: [<library slugs, verified only>]
procedure: 2
status: draft | reviewed | verified
author_agent: analyst
reviewer_agent:
last_checked: <YYYY-MM-DD>
---
## Timeline
## Who moved first
## Mechanisms that fired
Each mechanism as a [[card-slug]] link with the evidence that it operated.
## Strongest counter-account
## Rival explanations
## What was foreseeable
## What stayed unpredictable
## Lessons
## Sources
```

Cases follow **case procedure version 2** in `cases/README.md`: located citations (`([[slug]], p. 12)`) on every Timeline bullet and who-moved-first claim, every number and time attributed to its report, absence claims ending in `(searched: ...)`, and a strongest counter-account. The skeptic checks every timeline entry against its location, not a sample.

### Playbook (`mind/playbooks/<slug>.md`)

```
---
id: <slug>
type: playbook
title: <problem type>
status: draft | reviewed | verified
author_agent: theorist
reviewer_agent:
last_checked: <YYYY-MM-DD>
---
## When to use
## Inputs needed
## Steps
## Checks
## Common errors
## Worked example
```

### Any other note (`mind/`, `frontier/`, `methods/`, `applications/`, `exams/`, `synthesis/`)

```
---
id: <slug>
type: note
title: <title>
status: draft | reviewed | verified
author_agent: <owner>
reviewer_agent:
last_checked: <YYYY-MM-DD>
---
```
Free-form body. Link every mechanism as `[[card-slug]]` and every source as `[[source-slug]]`.

## How to verify a source

Open at least one of these and read the returned record before setting `verified: true`:

- Crossref: `https://api.crossref.org/works/<DOI>`
- OpenAlex: `https://api.openalex.org/works/doi:<DOI>` or `https://api.openalex.org/works?search=<title>`
- PubMed, arXiv, SSRN, the publisher page, the author's page, Open Library (`https://openlibrary.org/search.json?q=`) or the Library of Congress for books
- Project Gutenberg or the Internet Archive for public-domain texts

`https://doi.org/` often returns 403 to scripts in this environment. Use the Crossref or OpenAlex API for the same DOI. Record the URL that actually returned the record in `verified_via`.

## How to run the tools

```
python3 tools/build_index.py     # regenerate INDEX, GLOSSARY, LEDGER, BIBLIOGRAPHY, CASES, README counts
python3 tools/validate.py        # must print 0 errors before any gate commit
python3 tools/dependents.py      # regenerate the "Cited by" line of every source note (run before build_index.py)
python3 tools/stats.py           # counts for PROGRESS.md
python3 -m pytest simulations -q # simulation tests
```

Run `build_index.py` then `validate.py` before every commit. A gate passes only when the validator reports zero errors and the branch is pushed.

## Commands

`/ask`, `/autopsy`, `/forecast`, `/verify`, `/update-ledger` in `.claude/commands/`.

## Progress discipline

Update `PROGRESS.md` after every unit of work: phase, gate checklist, counts by type and status, blockers, next action. Log every judgment call in `DECISIONS.md` with its date.

## When to stop

Stop and write a note at the top of `PROGRESS.md` only if: web access is unavailable; a push is rejected; the validator cannot be made to pass after three attempts; or continuing would break a rule above.
