# Phase 8, step 2, item R3: open ledger lines (skeptic)

Read `CLAUDE.md` and `work/brief-fix-common.md` (same rules; record key `skeptic_fix_p8`, append to an existing key, never a duplicate key). You own `ledger/claims/`. You do not run git. Use today's date. Handoff file: `work/fix-skeptic-ledger-3-handoffs.md`.

Decide and write each of these from the library note as it stands today (all library notes are re-signed; open the note, and the abstract or page when a number or design fact is at stake):

a. `institutional-herding-is-modest`. The `frey-2014` note now records the direction of the bias in the same-quarter herding measure (see the note and its `skeptic_resign_p8` record for exactly what the working paper states). The claim's own "what would change the grade" test names that direction. Re-decide the grade and rewrite the lines that state the test (about lines 60 and 70). If the grade changes, add a `grade_history` row and say so first in your final message. Check `lakonishok-1992-institutional-trading`, `wermers-1999` and `sias-2004` as they now stand.
b. `retail-attention-herds-predict-poor-returns` about line 41: the correction in `work/fix-librarian-A-handoffs.md`.
c. `emotional-contagion-through-feeds`: the claim says the Kramer paper's effect size is unread while a case cites d = 0.001. Read what the `kramer-2014` note holds today; state only what the note holds; if the note has no opened effect size, the claim says so and you list the case line as a handoff for the analyst.
d. `llms-persuade-as-well-as-humans`: cut the "6 against 5" sentence (`work/fix-librarian-B-handoffs.md`); count the supporting and opposing sides in independent units (`shares_authors_with` and `independence_group` now merge several notes) and state the count as it now stands.
e. The two solid-rule questions in `work/fix-theorist-2-handoffs.md`: the engagement-ranking card on the affective-polarization null, and the group-polarization card for free discussion. Decide each from the library; write the decision into the matching claim (or say no claim line changes) and give the theorist the exact sentence for the card in your handoff file.
f. `time-ordered-feed-leaves-affective-polarization-unchanged` (solid, new): two errata to guess-2023 returned 403 earlier. Try the errata once more by DOI at Crossref and OpenAlex only (never work around a 403 or a bot check). If they stay unread, the claim must say so in "What would change the grade", and you decide whether solid can stand with an unread erratum; give your reason.
g. Run `python3 tools/validate.py | grep -i "labelled\|solid"` and fix any ledger-side grade-label or solid-rule warning.

Every claim you change goes to `status: draft`, `reviewer_agent` cleared; a librarian countersigns after you. Do not edit `library/`, `map/` or `cases/`; list those as handoffs with the exact sentence.

Finish with `python3 tools/build_index.py && python3 tools/validate.py` (0 errors).

Final message under 200 words: grade decisions first (old, new, reason in one line each), claims changed, handoffs, anything unread.
