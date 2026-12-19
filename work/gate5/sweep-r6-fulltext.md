---
id: sweep-r6-fulltext
type: note
title: Gate 5 round 6 class sweep, hidden direct tests in unread full texts
status: draft
author_agent: orchestrator
reviewer_agent:
last_checked: 2026-12-19
---

# Brief: full-text sweep of hypothesis files (report only)

## Why

Gate 5 red-team round 6 failed two hypothesis files for one cause. Each cites a source in "What is already tested" whose note was written from the abstract. The open full text of that source holds data that tests the hypothesis (monthly rates with a peak date; ratings of true as well as false items). The file called the question untested or called the data absent.

This sweep looks for the same defect in every other hypothesis file before the next seeded round.

## What to do, for each hypothesis file in your group

1. Read the whole file: the hypothesis sentence, What is already tested, the Confirms and Refutes conditions, and Searched.
2. List the notes cited in What is already tested and in Searched. For each one whose note says the full text was not read (abstract only, record only), and for which an open full text exists (PMC through NCBI efetch db=pmc, arXiv, a publisher open-access page, a repository copy), open the full text.
   - Do not solve bot challenges, do not spoof a user-agent, do not request web-archive copies. If a text will not open, record it as unopened and move on.
   - Use a generic client name in requests.
   - PDFs: extract text; search with line breaks removed, then with spaces and hyphens removed; count text per page and read near-empty pages by eye.
3. Ask of each full text:
   - (a) Does it report data that already meets, or already contradicts, any numbered Confirms or Refutes condition of the hypothesis, in whole or in part?
   - (b) Does it report data at a finer grain than the file says exists (monthly against annual, by arm, by subgroup, true and false items, follow-up waves)?
   - (c) Does the file describe the study's design or scope wrongly (what was measured, on whom, when)?
   - (d) Does the paper make public the data that would let the hypothesis be tested by reanalysis, when the file says no such data exist?
   - (e) Does any sentence in the file that cites this note say something the full text contradicts?
4. Also check each statement in What is already tested against the note at the place cited. A mismatch with the note is a finding.

## What not to do

- Do not edit any file under `frontier/`, `library/`, `map/`, `ledger/` or `cases/`. This sweep reports; owners fix.
- No git commands, not even `git status`.
- Do not widen the task to a general audit. Stay on the question: does an unread full text change what this file says is tested or untested.

## Output

Write your findings to `work/gate5/sweep-r6-<group>.md` (frontmatter as in this file, `author_agent: skeptic`) and return the same content as your report. For each hypothesis file:

- verdict: `clean` (every full text opened, nothing changes), `finding` (something must change), or `partial` (some texts unopened; say which);
- for each full text: the URL opened and HTTP status, what was read (sections, tables, pages);
- for each finding: the file's sentence, the location in the full text that contradicts or extends it, the numbers with locators, whether it touches the hypothesis sentence or only a description, and the minimal fix for the librarian (note) and for the theorist (file);
- twin sentences: other files that repeat the affected statement (grep `frontier/`, `map/`, `ledger/`, `cases/` for the note slug).

Severity: mark a finding `fatal` if the hypothesis as posed is already answered, `material` if a tested-section statement or a not-tested claim is wrong, `minor` if only a detail or locator is off.
