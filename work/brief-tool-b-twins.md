# Tool B: `tools/twins.py` (twin finder, W27, W49, W55)

Read `work/brief-tools-common.md` first.

## Purpose
The same fact is told in a source note, a theme file, a card, a ledger claim, a case and an exam answer. A fix made in one copy often does not reach the others (the yang-2024 chain reached 7 files; bail-2020 had 5 twins). The tool lists every copy of a fact so a fix reaches all of them, and sweeps the repo for copies that already disagree.

## Design
Index every statement (sentence, list item, table row) in every `.md` file outside `work/`, generated indexes (INDEX, GLOSSARY, LEDGER.md, BIBLIOGRAPHY, CASES.md) and the two prompt files. For each statement keep: file, line, section heading, whether it is body or a frontmatter record, the source slugs it cites (`[[slug]]`; a statement inside a source note also belongs to that note's own slug), and its figures (normalise: strip thousands commas; `13.3%` = `13.3 percent`; keep the unit word; ignore years 1500-2100 when used as dates, page, paragraph, section, table and figure locators, list numbers, DOIs and ids).

Modes:
- `--slug S`: every statement that cites S or sits inside note S, grouped by file, figures shown. This is the list a fixer works through.
- `--figure 13.3`: every statement carrying that figure.
- `--like "text"` and `--line FILE:N`: the top-k statements most similar to a sentence across the repo (TF-IDF cosine written with the standard library; idf over statements).
- `--sweep`: whole-repo report with two classes.
  1. `conflict`: two statements in different files that cite the same source slug, are similar (cosine at or above a threshold you tune), and disagree: a figure in one that the other replaces with a different figure of the same unit, or opposite direction or negation words (raise against lower, more against fewer, null against effect, "no" against none). Rank by similarity.
  2. `orphan-figure`: a statement that cites exactly one source slug and carries a figure that occurs nowhere in that source note (body or frontmatter). This is the "numbers traceable to an opened page" check done by machine. Skip trivial integers below 10 and the exemptions above.
- `--report PATH` writes `.md` and `.json`. Group hits by source slug so one fixer can take a slug with all its files.

Tune thresholds on the real repo so the report is usable: aim for high recall on real disagreements, and say in the report how many pairs each threshold yields. Known true positives you can test recall on are in git history: `git show b775415:work/gate5/r7-results.md` and the yang-2024, bail-2020, katsagounos-2021 chains in DECISIONS.md.

## Deliverables
- `tools/twins.py`, `tools/tests/test_twins.py` (statement splitting, figure normalisation and exemptions, slug grouping, conflict detection, orphan detection, on a synthetic mini-repo in `tmp_path`).
- A full sweep: `work/twins-report.md` and `work/twins-report.json`, with counts by class and by folder (library, map, ledger, cases, frontier, mind, applications, exams, methods).
