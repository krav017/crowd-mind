# Phase 8, step 0, N2: what the new notes change (skeptic, read-only)

The owner approved 14 new source notes (`work/brief-o3-notes.md`). They are written and signed. Until today the repo named these papers as outside finds "without weight". Now they are held, so every file that bears on them is behind the library until it is updated. Your job is to list every such file for one topic and to rule on grades. Date: 2026-12-27. No git.

You write **one file**: `work/o3-impact-<topic>.md`. You edit no other file.

## 1. Find every affected file (four routes, all of them)

1. **By name.** `grep -rIn` for each paper's first author, DOI and the phrases the repo uses for it, over `map ledger cases frontier applications library mind methods exams synthesis`.
2. **By the studies it answers.** For each held note the new note replicates, tests, critiques or replies to: `python3 tools/twins.py --slug <held-slug>` and `grep -rl "<held-slug>"`. Every file that leans on that held study is a candidate. Also `python3 tools/carryback.py --unit <slug> --min-score 3` for the sibling card and claim.
3. **Siblings.** The card, the ledger claim, the frontier theme file, any hypothesis file, `frontier/review.md`, the cases, and the application rows that link the card (`grep -n "<card-slug>" applications/*.md`).
4. **Absence and thinness lines** on the topic anywhere: "untested", "only one", "no independent", "no randomized", "outside find", "no note", "not in the library", "without weight", "(searched: ...)" lists that now miss a held note.

Open each candidate and read the lines. A file is affected only if a statement in it is now false, stale, thinner than the library, or names the paper without a link.

## 2. Per affected file: the exact change

Give the path, the owner (card and frontier: theorist; claim: skeptic; case and application row: analyst; library note: librarian), the line numbers, what the line says now, what the new note says (design, sample, direction, size, hedges, exactly as the note has them), and what the file must say after the change. Facts, not final prose: the owner writes the sentence from the note. Say where a link `[[slug]]` goes and whether the slug joins `sources`, `supporting` or `opposing`.

## 3. Grade rulings

For every card and claim whose grade could move, rule. Count independent units with `independence_group`, `shares_authors_with` and the author rule (DECISIONS 2026-12-27). Apply the evidence grades in `CLAUDE.md` and the claim's own "What would change the grade". State: stays or moves, from what to what, and the reason in two sentences. On real doubt the lower grade stands. Where a compound claim's halves now deserve different grades, rule on a split (DECISIONS 2026-12-13: the narrow statement becomes a new claim linked to its parent): give the new claim's slug (check it is unique: `grep -rl "^id: <slug>" .`), its one-sentence claim, grade, `supporting`, `opposing` and reason. A card and its sibling claim may differ in scope but must not contradict each other.

## 4. R6 leads

Lines in `synthesis/`, `mind/`, `methods/` and `exams/` that the notes change: path, line, what changes. They are fixed in R6, not now.

## Output file

```
# O3 impact: <topic>
## Notes
## Affected files
### <path>  (owner: <role>)
- L<n>: now says ... / the note says ... / must say ...
## Grade rulings
## New claims (splits)
## R6 leads
## Checked and not affected
```

Final answer: the structured list asked for in your task message. Every path must exist; check with `ls`.
