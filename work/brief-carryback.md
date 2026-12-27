# Phase 8, step 5: the carry-back sweep (owners)

Read `CLAUDE.md`, `HANDOFF.md` section 4 (W34, W48 to W55), `work/brief-redteam-fix.md` (its rules 1 to 7 and 9 apply here unchanged) and the "carryback" lines of `tools/README.md`. You do not run git. Use today's date.

## Why

Red-team round 1 failed. Half the sampled cards and claims, both always-sampled files (the synthesis and the frontier review) and several cases failed the same way: **the file is behind the library.** It says "untested", "only a same-lab replication", "one clear success", "no source note", or it omits a later replication, failed replication, critique, correction, reply or official report, while a library note holds it. Grades and numbers were right; the evidence shown was thinner or older than what the repository holds. Fixing the sampled units alone would leave the same defect in the rest, so every unit of your type is swept.

## What to do, per unit in your list

1. Run `python3 tools/carryback.py --unit <slug> --min-score 3`. It prints **thin lines** (the unit's own "only one / untested / same-lab / no replication" lines) and **candidates** (held notes that answer one of the unit's sources and that the unit does not link), with score, route and the sentence that carries the link, plus **inline** items (studies named inside a cited note's critique section).
2. **Every thin line**: try it. Grep `library/`, `ledger/claims/` and `map/` for the topic, the study's slug and first author; read the "Replication and critique" section of the cited note. If a held note answers the line, rewrite the line to what the library holds. If nothing answers it, keep it.
3. **Every candidate at score 5 or more, and any lower one that bears on a thin line**: open the candidate note. Carry it in only if it bears on the unit's own claim: it replicates, fails to replicate, corrects, critiques, extends or limits a study the unit uses as evidence, or it tests the unit's claim directly. Then add one or two sentences in the right section (card: Evidence or Best counter-evidence, sometimes Boundary conditions; claim: body, and `supporting` or `opposing`; case: Strongest counter-account or the mechanism paragraph; frontier: the right bin), written from the candidate note with its hedges, design and size as the note gives them, linked as `[[slug]]`. A card's `sources` list takes the slug only if the note is `verified: true`. Not relevant: skip it, no record needed beyond the count.
4. **Sibling check.** A card and the ledger claim on the same topic must not disagree about what evidence exists. Where the claim lists a study the card lacks (or the reverse), carry it across.
5. **Corrections and publication status.** For each source the unit leans on, read its note's "Replication and critique" for a correction, erratum, retraction or published version, and make the unit agree.
6. **Do not change a grade.** If what you carried in makes the grade doubtful (for example a `contested` card now has two independent units with one replication, or a `solid` one lost independence), list it under "grade doubts" for the skeptic.
7. Known wrong or stale lines found by the audit are in your task message: fix each twin in your units from the source.

Keep additions short. A card is not a literature review: one sentence per carried study is usually right. Do not add outside studies (no new library notes).

A unit you change: `status: draft`, `reviewer_agent` cleared, `last_checked: <today>`, one record `carryback_p8: {date, added: [<slugs>], thin_lines_changed: <n>}`. A unit that needs no change keeps its status; count it.

## Output

`work/carryback-<your part>.md`: one line per unit (unchanged, or slugs carried in and thin lines changed), grade doubts, twins for other owners, anything you could not settle.

Finish with `python3 tools/build_index.py && python3 tools/validate.py` (0 errors) and `python3 tools/wording_check.py --offline --cross --paths <your folder>` (no real copied run in what you wrote).

Final message under 150 words: units swept, units changed, studies carried in, thin lines rewritten, grade doubts.

## Added 2026-12-27, after the card check: where the misses were

The first half of the card check failed 28 of 67 swept cards. In nearly every one, a held study that answers, contradicts or repeats a study of the card sat outside the list the owner looked at. So owners and skeptics both look in four places for every unit:

1. `python3 tools/carryback.py --unit <slug> --min-score 3`, not 5. Read the first lines of each candidate, open those that touch the unit's own statements.
2. The "Replication and critique" section of **every** note the unit cites, including studies recorded there without a note of their own. Word those "the <slug> note records"; they carry no weight on a grade.
3. The sibling files on the same topic: the card, the ledger claim, the frontier file, the case. A study one of them carries and the other lacks is the commonest miss.
4. Every absence or "only one / the one / first / no independent" line in the whole file, tried by grep over `library/`, not only the lines that changed.

Fail (skeptic) only what would mislead a reader: a false or stale line, or a missing held item that bears on the file's own statement or on a study its grade leans on. A nice-to-have is an advisory.
