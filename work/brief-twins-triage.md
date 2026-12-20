# Phase 8, step 2: triage of the twins report (skeptic, read-only)

Read `CLAUDE.md`, then HANDOFF.md W27, W33, W49, W55. The report is `work/twins-report.md` (tiers, hits grouped by source slug); `work/twins-report.json` holds the same data. `python3 tools/twins.py --slug <slug>` lists every statement in the repo tied to a source; `--figure N` lists every statement carrying a figure.

For every hit in your tiers give one verdict:
- `ok`: two different facts, or the figure is supported at the cited location.
- `drift`: two copies of the same fact disagree. Say which copy is right, by opening the source note and, when the note does not settle it, the source itself (abstract at Crossref, OpenAlex, PubMed or arXiv; an open report PDF at the cited page). Start from the opened page, never from another file's paraphrase (W55). PDF searches: join lines and also search with spaces and hyphens removed (W33).
- `wrong-attachment`: the figure is real but is attached to the wrong thing, group, date or source.
- `untraceable`: the figure is in no note and on no page you could open. Fix: cut it or mark it "not verified".
- `note-gap`: the figure is right and sits on the cited page, but the source note does not record it. No error in the citing file; log it as a librarian request, do not count it as a defect.

Rules:
- Decide a group of pairs with the same two figures once. Then run `python3 tools/twins.py --slug <slug>` for every slug with a verdict other than `ok` or `note-gap` and list every other file that carries the wrong copy.
- Owner rule for phase 8: no new library notes. A fix never adds a source; it corrects, narrows or cuts.
- You edit nothing. Write `work/twins-triage-<your part>.md`: a counts table by verdict and tier, then one block per hit that needs a fix, grouped by owner (librarian for `library/`; theorist for `map/`, `mind/`, `frontier/`, `exams/`; analyst for `cases/`, `applications/`; skeptic for `ledger/`; modeler for `methods/`): file and line, current sentence, verdict, what the opened page says with its locator and URL, the exact replacement sentence, and the twin lines to change with it. End with the `note-gap` list (slug, figure, locator) for the librarian.
- Final message under 200 words: hits read, counts by verdict, the five most serious, anything you could not open.
