# Phase 8, step 5: full-repo red-team (skeptic)

Read `CLAUDE.md` (cross-checking protocol, red-team pass, evidence grades, rules 1 to 9), `HANDOFF.md` section 4 (W27, W30, W40, W44, W48 to W55: the defect classes that failed gate 5) and `cases/README.md` (procedure 2) if your part holds cases. You do not run git. Use today's date.

The sample is `work/redteam-r<round>.md` (seeded, 20% of every unit type). Your part of it is given in your task message. You re-audit each unit **from scratch**, as if it had never been reviewed. You do not look at earlier review records to decide; they are not evidence. You edit **no repo file**: you write one results file. Owners fix afterwards.

## What to do per unit type

**Source note.** (1) Confirm the record: fetch Crossref or OpenAlex by DOI (or the `verified_via` page; Open Library for books) and compare title, authors, year, venue. (2) Read the abstract or open page and check every sentence under Thesis, Method and Key findings: numbers, units, sample, design, direction, comparison group, hedges. A number not on a page you opened is "not re-opened" (report it), not a fail, unless the page you opened contradicts it. (3) Later items (W50): search for retraction, correction, erratum, failed replication, reply or critique (the record's `updated-by` or `is_retracted` fields, OpenAlex title search, and the library itself by grep). A later item that the library already holds in another note, or that the record itself flags, and that this note does not mention, is a fail. One you find only outside, with no note, is reported as an outside find (W40), not a fail. (4) Absence lines in the note ("no replication", "not tested", "no abstract", "could not be opened"): try them; a line that is false today is a fail (W48, W52). (5) `python3 tools/wording_check.py --offline --notes <slug>` and `--cross --paths <file>`: a real copied run of 7 or more words is a fail (W54); names, titles, number strings and common phrases are not. More than one quote, or a quote of 15 or more words, is a fail. (6) "Cards that depend on it" must name files that do cite it.

**Model card.** Every sentence under Evidence, Best counter-evidence and Boundary conditions against the cited library notes (open each note; when the note is thin, its abstract). The grade against the rule, counted in independent units (`independence_group`, `shares_authors_with`); `solid` needs two independent units, one a replication, meta-analysis or large preregistered study. Search the library by grep for failed replications and critiques of each key study that the card omits (W50), and for studies that answer any "no study" line (W48). Every source in `sources` is `verified: true`. Grade labels beside links equal the linked file's grade. No buy or sell instruction. Wording check as above.

**Claim.** `supporting` and `opposing` exist, are `verified: true`, and say what the claim uses them for (open each note). Grade against the rule in independent units. "What would change the grade" names a checkable test. `grade_history` matches `ledger/changelog.md`. Absence lines and later items as above.

**Case (procedure 2).** Every Timeline bullet and who-moved-first claim against its located citation: open the source note and, where the report is open, the page. Every number and time attributed to its report. Every absence claim ends in `(searched: ...)` and is not contradicted by a held source. Each mechanism links a card and gives evidence that it operated. The strongest counter-account is the strongest one the sources allow.

**Frontier file.** Shown, Suspected and Unknown lines against the library (W48, W51, W52): a hypothesis already tested by a held study, an Unknown that a held study answers, or a Shown that rests on one unreplicated study worded as settled, is a fail. `frontier/review.md` is always in the sample: audit every bin of every section.

**Synthesis.** `synthesis/unified-model.md` is always in the sample: the eleven checks in `work/brief-synthesis-attack.md`, over the whole file.

**Mind file, playbook, methods guide.** Every factual sentence and every grade label against the card, claim or note it links; steps consistent with case procedure 2 and the forecasting protocol; no number without a source; absence lines tried.

**Application row, exam question.** The sample names the file and the row or question number. The row's mechanism links a card and its grade label is right; the "how it fails" cell agrees with the card; no fabricated proof, no buy or sell instruction. The model answer agrees with the cards, claims and notes it cites as they stand today, including grades and numbers.

Never work around a 403, a captcha or a bot check. A page you could not open is "not re-opened".

## Verdicts

- `pass`: nothing wrong.
- `minor`: a slip that changes no meaning (a typo, a missing locator where the fact is right, a stale date, a "Cards that depend on it" line that is thin).
- `fail`: a wrong fact or number; a wrong or unjustified grade; a claim the source does not support; a later item the library or the record holds that the unit omits; an absence line that is false; a real copied run or a quote-rule breach; a case line whose location does not hold it; a hypothesis already tested; a rule breach. Give the class (W-number where one fits), the evidence with its URL or file, and the exact correction.

A unit with one `fail` finding is a failed unit. Be strict and be fair: do not fail a unit for a defect you cannot show on an opened page or a repo file.

## Output

Write `work/redteam-r<round>-<part>.md`: a table with one row per unit (path or row id, verdict, class, one-line finding), then one block per failed or minor unit with evidence and the exact correction, then "not re-opened" figures and outside finds. Start the file with counts: units, pass, minor, fail, fail rate.

Final message under 150 words: units audited, pass, minor, fail, fail rate, fails by class, the three worst, anything you could not audit.
