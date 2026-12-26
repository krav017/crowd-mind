# Phase 8, step 4b: the final `mind/` pass (theorist)

Read `CLAUDE.md`, HANDOFF.md section 6 item 5, `cases/README.md` (case procedure 2), `frontier/review.md`, `ledger/LEDGER.md`, and `synthesis/unified-model.md` as signed. You do not run git. Use today's date.

`mind/` is how the expert thinks: nine reasoning files (`00-identity` to `08-ethics-line`) and 12 playbooks. All 21 are `verified`. They were written in phases 2 to 3 and patched since. This pass brings them into line with what the repository learned afterwards. It is an alignment pass, not a rewrite: change a line only when it is wrong, stale, or contradicted by a later file. A file you do not change keeps its status.

Check each of the 21 files against these, and fix what fails:

1. **Grades.** Every `[[slug]] (grade)` and every sentence that calls something solid, contested, dead or a hypothesis must equal the card's or claim's grade today. The ledger holds 7 solid claims; `loss-aversion` and `time-ordered-feed-leaves-affective-polarization-unchanged` are contested. `python3 tools/validate.py | grep -i labelled` finds standard-form labels; read for the rest.
2. **The synthesis.** Where a mind file states the model (the chain of links, what is forecastable and what is not, what is dead, the first mover by regime, how interventions fail), it must not contradict `synthesis/unified-model.md`. Where the synthesis is narrower or more careful, the mind file follows. Add one pointer to the synthesis where a reader would want it (`00-identity`, `01-reasoning-protocol`, `03-mechanism-selector`, `05-forecasting-protocol`, `06-intervention-design`), no more than a sentence each.
3. **Case procedure 2.** Playbooks and `01`, `02`, `04` that tell the reader how to autopsy an event must match procedure 2: located citations on timeline and who-moved-first claims, every number attributed to its report, absence claims ending in what was searched, a strongest counter-account.
4. **Frontier.** Statements about what is shown, suspected or unknown must match `frontier/review.md` as it stands; nothing promoted. The library's sources hold two randomized deactivation trials with a turnout outcome (one line of evidence) and one natural experiment.
5. **Absence lines** ("no study", "untested", "nobody has measured"): grep the library and map before keeping one (`python3 tools/absence_check.py` logic). This is the class that failed gate 5.
6. **Forecasting.** `forecasts/log.csv` holds 12 forecasts, none resolved; no file may imply a track record.
7. **Tools.** Where a playbook says how to check a claim or a wording, name the phase 8 tools once where useful: `tools/twins.py`, `tools/absence_check.py`, `tools/wording_check.py` (see `tools/README.md`).
8. **Rules.** Honest persuasion only; no buy or sell instruction; plain writing; no run of 7 or more words from a source (`python3 tools/wording_check.py --offline --cross --paths mind`).
9. Numbers: any number you touch is re-read in its `verified: true` library note.

Each file you change: `status: draft`, `reviewer_agent` cleared, `last_checked: <today>`, one frontmatter record `mind_final_p8` listing the changes in a line each (no old wording). Write `work/mind-final-report.md`: per file, "no change" or the list of changes with the reason and the file that forced it.

Finish with `python3 tools/build_index.py && python3 tools/validate.py` (0 errors, no label warning in `mind/`).

Final message under 200 words: files changed of 21, changes by class (grade, synthesis, procedure, frontier, absence, forecasting, tools, rules), anything you could not settle.
