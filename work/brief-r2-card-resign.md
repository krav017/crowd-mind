# Phase 8, step 5, R2: second key on the carry-back sweep of the cards (skeptic)

A theorist swept every model card with `tools/carryback.py` (`work/brief-carryback.md`) and carried in held studies the cards did not cite. Your list of cards is in the task message. You are the second key. Date: 2026-12-27 unless the task says otherwise. Git: read-only `git diff`, `git show`, `git log`. The state before the sweep is commit `81371a7`: `git diff 81371a7 -- <path>` (uncommitted edits show too).

## Per card

1. **Every changed or added sentence**, against the library note it links, opened. Direction, design, sample, numbers with units, comparison group, hedges. Where the sentence is strong or the note is thin, open the abstract (OpenAlex or Crossref by DOI). A study the note only describes second-hand must be worded as "the note records", carry no link of its own, and bear no weight on the grade.
2. **Relevance.** A carried study must replicate, fail to replicate, correct, critique, extend or limit a study the card uses, or test the card's claim. An irrelevant one is a minor (cut the sentence).
3. **Thin lines.** Every line of the "only one / untested / no independent / no replication" kind that is still in the card: try it (grep `library/`, `ledger/claims/`, `map/` for the topic, the study's slug and first author; read the cited note's "Replication and critique"). A held note that answers it: fail.
4. **What is still missing.** Run `python3 tools/carryback.py --unit <slug> --min-score 5`. Open any remaining candidate that looks like a replication, failed replication, correction or critique of a study the card leans on. If it bears on the card's own Claim and the card does not carry the point in any form: fail. This is the defect that failed red-team round 1; it is the main thing to look for.
5. **Known lines.** `grep -n "<slug>" work/redteam-r1-known-lines.md work/redteam-r1-C1.md work/redteam-r1-C2.md work/redteam-fix-r1-LA.md work/redteam-fix-r1-LB.md work/carryback-cards-*.md`: is every finding or twin that names this card cured?
6. **Sibling.** The ledger claim on the same topic: do card and claim now disagree about what evidence exists? If the claim is the one that is behind, do not touch it: list it for R3.
7. **Frontmatter.** `sources` are all `verified: true` and each is cited in the body. The grade is unchanged. Count independent units for any `solid` card.
8. **Grade labels** beside links equal the linked file's grade today.
9. **Wording.** `python3 tools/wording_check.py --offline --cross --paths <path>`: a real prose run of 7 or more words shared with a source fails. Figure strings, names and titles do not.
10. **Rule 7** in branch 6: no buy or sell instruction.

## Verdict

- **pass** or **minor** (a slip you fix in place with no change of substance; say what): `status: verified`, `reviewer_agent: skeptic`, `last_checked: <today>`, one record `skeptic_carryback_p8: {date: <today>, checked: "<what you compared for this card>", verdict: pass|minor}`. Edit tool, one file at a time, never a duplicate key, earlier records kept.
- **fail**: leave `draft`, give the exact correction and the file or page it rests on. Do not fix substance yourself.

A signature says you did the check. If you run short, leave the rest `draft` and list them. Touch only your cards. Finish with `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`.

## Added 2026-12-27, after the card check: where the misses were

The first half of the card check failed 28 of 67 swept cards. In nearly every one, a held study that answers, contradicts or repeats a study of the card sat outside the list the owner looked at. So owners and skeptics both look in four places for every unit:

1. `python3 tools/carryback.py --unit <slug> --min-score 3`, not 5. Read the first lines of each candidate, open those that touch the unit's own statements.
2. The "Replication and critique" section of **every** note the unit cites, including studies recorded there without a note of their own. Word those "the <slug> note records"; they carry no weight on a grade.
3. The sibling files on the same topic: the card, the ledger claim, the frontier file, the case. A study one of them carries and the other lacks is the commonest miss.
4. Every absence or "only one / the one / first / no independent" line in the whole file, tried by grep over `library/`, not only the lines that changed.

Fail (skeptic) only what would mislead a reader: a false or stale line, or a missing held item that bears on the file's own statement or on a study its grade leans on. A nice-to-have is an advisory.
