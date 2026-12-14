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

## Case procedure, version 2 (from 2026-12-13)

Version 1 cases failed a strict audit at 6 of 12. Their numbers and dates mostly traced. What failed was attribution: who said what, where in the source, and how much of each source had been read. Version 2 fixes the process. `procedure: 2` in the frontmatter means the case follows every rule below. `tools/validate.py` checks rules 1, 2, 4 and 5 on every case that carries it.

### Rules for the analyst

1. **Located citations in the Timeline.** Every Timeline bullet cites at least one library source *with a location*: `([[source-slug]], <locator>)`. A locator names the exact place read: `abstract`, `p. 12`, `pp. 4-6`, `section 3.2`, `para 14`, `chapter 5`, `table 2`, `figure 1`, `appendix B`, `executive summary`, `finding 3`, `timeline`, `record` (a catalogue or registry record). Several sources go in one bracket, separated by semicolons: `([[a]], abstract; [[b]], p. 3)`.
2. **Located citations for who moved first.** Every claim in `## Who moved first` about who acted, in what order, carries a located citation in the same form. If no opened source gives the order, the section says so and lists what was searched (rule 4).
3. **Every clock time, number and quote names its report.** Write "the inquiry report gives 14:52" or "per `[[slug]]`, section 4, ...". Do not leave a number or time with no source attached in the same sentence or bullet. When two reports differ on a time or count, give both and name each.
4. **Absence claims list what was searched.** Any statement that something is not known, not shown, not found or not in the library ("no source shows X", "no evidence of X", "not established") ends with `(searched: [[a]], full text; [[b]], abstract; ...)`, naming each source and how much of it was read. If not every relevant source was read, narrow the claim to what was read: "the three abstracts read do not report X", not "there is no evidence of X".
5. **Strongest counter-account.** A section `## Strongest counter-account` names the strongest official or primary account that disagrees with the case's reading (an inquiry, a court finding, a regulator's report, the participants' own published account, or the strongest scholarly rival) with a located citation, and states exactly where it disagrees and where it agrees. If the official account and the case agree, say so and give the strongest primary-source dissent instead. If no such account is in the library, ask the librarian for one; do not invent it.
6. **Read before you cite.** A locator is a claim that you or the librarian opened that place. If only the abstract was opened, the locator is `abstract` and the claim must fit the abstract. Book-only sources whose text was not opened are cited as `record` and may support only bibliographic facts (who, when, what the book is about).

### Rules for the skeptic

7. **Check every timeline entry, not a sample.** For each Timeline bullet and each Who-moved-first claim, open the cited source at the cited location (re-fetch the abstract, open the report section) and confirm it says what the bullet says. Record in `review:` how many entries were checked and how many were fixed.
8. **Check every number, time and quote** against the report it is attributed to.
9. **Check every absence claim** against its `searched:` list. If a listed source does contain X, or a relevant source in `sources` is missing from the list, narrow or fix the claim.
10. **Check the counter-account** is the strongest available, cited at a real location, and described fairly.
11. Verdicts: `pass` (no defect), `minor` (wording, no factual or attribution error; fixed in place), `fail` (any untraceable number, date, order or attribution; any absence claim wider than the search; a missing or weak counter-account). A fail goes back to the analyst with reasons in `review:`. Only a pass or a minor fixed in place earns `status: verified` and `procedure: 2`.

Current count: 40
