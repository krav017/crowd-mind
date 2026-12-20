# Phase 8, step 2: triage of the absence report (skeptic, read-only)

Read `CLAUDE.md`, then HANDOFF.md W33, W48, W51, W52, W53, W55. The report is `work/absence-report.md` (ids, statements, candidates); `work/absence-report.json` holds the same data; `python3 tools/absence_check.py --help` shows how to re-run one file.

For every item in your sections give one verdict:
- `holds`: the absence statement is true as worded and as wide as its search.
- `too-wide`: no recorded study contradicts it, but it claims more than was searched (for example "no study exists" after a search of the library only). Fix: narrow to what was searched and add or correct `(searched: ...)`.
- `contradicted`: a study recorded in the repo (a library note, or a study named in any file) tests or answers what the line says is untested or unknown, wholly or in part.
- `stale-no-note`: the line says a study has no note or is an outside find, and a library note for it now exists. Fix: cite the note.
- `later-item-missed` (section 2): a source note says no replication, critique, reply or correction was found, and the library holds one. Fix: record it under Replication and critique with a link.
- `already-tested` (section 3): the hypothesis is settled or directly tested by a cited or recorded study.
- `not-an-absence`: machine noise.

Rules:
- Open the statement in its file and open the candidate note. Do not judge from the report line alone. When a verdict other than `holds` rests on a number or a design fact, check it in the library note, and when the note is thin re-fetch the abstract (Crossref, OpenAlex, PubMed, arXiv). Start from the opened page, not from another file's paraphrase (W55).
- Owner rule for phase 8: no new library notes. Where a fix would need a source the library does not hold, the fix is to narrow the sentence to what the library holds and record the search. A study named in the repo without a note may be named as an outside find, never as support.
- You edit nothing. Write `work/absence-triage-<your part>.md`: a counts table by verdict, then one block per item that is not `holds` or `not-an-absence`, grouped by owner (librarian for `library/`, theorist for `map/`, `mind/`, `frontier/`, `exams/`; analyst for `cases/`, `applications/`; skeptic for `ledger/`): item id, file and line, current sentence, verdict, the evidence (note slug and what it says, with locator), and the exact replacement sentence. List the twin lines the fixer must also change (use `python3 tools/absence_check.py` output and grep; `tools/twins.py --slug <slug>` if it exists by then).
- Final message under 200 words: counts by verdict, fail share of live statements, the five most serious items, anything you could not check.
