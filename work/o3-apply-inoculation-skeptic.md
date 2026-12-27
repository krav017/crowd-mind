# O3 apply: inoculation, skeptic (owner pass)

Date: 2026-12-27. Worklist: `work/o3-impact-inoculation.md`, section `### ledger/claims/prebunking-durability.md`. One file in scope.

## Result

- Changed: `ledger/claims/prebunking-durability.md`. Now `status: draft`, `reviewer_agent:` empty, `last_checked: 2026-12-27`, record `o3_p8` added. The librarian countersigns.
- Grade: `contested`, unchanged. No changelog row owed.
- `python3 tools/validate.py`: 0 errors, 272 warnings. `wording_check.py --offline --cross --paths`: 0 prose hits. My own 7-word scan of the added lines against both full texts, the supplement and both abstracts: 0 hits.

## What I opened today, myself

- Sun 2025: Crossref record (posted-content, preprint, 26 May 2025, five authors, relation empty) with the abstract; the Research Square page; the PDF (sample paragraph, Extended outcomes, Discussion passage on the 3 to 4 week reading); the supplement docx, Tables S3, S6, S7 and S9, read row by row.
- den Elzen 2026: Crossref record (journal article, volume 24, December 2026, four authors, no relation); OpenAlex record and abstract (online 18 November 2026, not retracted, 0 citing works); the publisher PDF from the Utrecht repository copy, sections 2.2, 3.3 to 3.5, Tables 1 and 2, the complete-case passage, the acknowledgements and the competing-interest statement.
- Not opened: both OSF registrations (403 on record in the notes; not retried around), the den Elzen supplement.

Every number now in the claim matches the note and the page I opened.

## Changes, by impact bullet

| impact bullet | done | written from |
|---|---|---|
| L7 `opposing` | Both slugs added. `supporting` untouched. | Ruling in the impact file; both notes `verified: true`. |
| L12 `grade_history` | Row added, 2026-12-27, contested, with the reason and the unit count (3 for, 5 against). | Notes, Replication and critique; frontmatter groups of all 11 sources checked by script. |
| L60 opening | Narrowed to technique recognition and lower ratings of false or manipulative items; discernment marked disputed. | See "Declined or narrowed" 1. |
| L64 last sentence | Replaced. The abstract's reading is given as the authors'. The phase rows (0.154 and 0.181), the treatment-by-phase model and the inoculation row at 4 weeks (-0.221, -0.329 to -0.112) follow. Subset-of-studies caution kept. Conclusion: no support for durability, no clean decay estimate. One sentence added that the registered trial measured nothing after the day of play. | Sun note, Key findings (last two bullets) and Limits; Tables S6 and S9 and the PDF's Extended outcomes passage, re-read. |
| L68 Sun | Rewritten with link. Base 14 papers, 25 experiments, 19,260 people; 729 inoculated, 9,228 control; the 30,530 figure assigned to the second analysis; all six figures for inoculation, media literacy and incentives; weight line (preprint, other teams' data, 15 of 44 papers, 27.68% loss, papers not named, overlap likely and not confirmed); "no journal version" kept with its check date. | Sun note, Method and Key findings; Table S3, Table S7, PDF sample paragraph. |
| L68 den Elzen | Rewritten with link. Randomised, reported as registered, 996 against 1,014; d = 0.18 (0.09 to 0.27); AUC 0.75 against 0.76, p = .071; true posts d = 0.22 and bias d = -0.12, both marked exploratory; 149 of 213 dropouts (70.0%) in the Bad News arm; complete cases p = .018, d = 0.11; limits; the swapped discernment measure; both ties to the developers. | den Elzen note, Method, Key findings, Replication and critique; full text re-read. |
| L70 count | Five of the eleven. | Group fields: roozenbeek-2022, simchon-2026, maertens-2025, maertens-2021, capewell-2024 are `cambridge-inoculation`. |
| L77 remark | Added, reworded. | See "Declined or narrowed" 2. |
| L81 to L82 | No change. | Ruling. |
| L55, L56 | Left as history. | Brief. |

Two additions beyond the bullets, both inside paragraphs I touched or needed for sibling agreement:

- Immediate-effect paragraph: one sentence that the outside trial finds the same direction as Lu at a much smaller size (d = 0.18, called very small by its authors). The impact file's card ruling gives the card this same point; without it the claim and the card would disagree about outside support for the immediate drop.
- Same paragraph, the absence line "No one has re-scored Lu's 42 studies that way": kept, with a clause that the preprint does not name its papers and so cannot be counted as such a re-score.

The old closing "so the dispute stays open" became its own short paragraph: the 33-experiment analysis stands against both new results, no adversarial collaboration is held, the trial tests one game and not the videos.

## Declined or narrowed

1. **L60, "the two outside tests now held found no gain."** Applied in a narrower form. `lu-2023-inoculation-meta` is also an outside team and reports a discernment gain (d = 0.20) on a difference score. The sentence now says the two outside results found no gain "on measures that separate skill from a readiness to answer false". Also "tests" became "results": the preprint is an analysis of other teams' data, not a test with a fresh sample (Sun note, Independence).
2. **L77 remark, "the first registered test by a team with no author tie to the developers."** Not applied as worded. The roozenbeek-2022 note (line 49) records an earlier preregistered retest of Bad News by the critic team, 150 Indian participants, 2025. That team has no author tie to the developers either. The remark now reads "the one registered trial held here by a team outside both camps".
3. **Closing line, "no outside team has tested the videos."** Narrowed. For the trial it is exact (one game). For the preprint it cannot be shown: the supplement does not name the pooled papers, so which interventions sit in its inoculation arms is only partly known. The claim says that.

## Absence and thinness lines tried (grep over `library/`)

- "No one has re-scored Lu's 42 studies": holds; Sun's papers are not named.
- "no author reply was found" (Lu letter): lu-2023 note unchanged on this.
- van der Linden 2026 "has no note": `grep mr-2020-193 library/` gives no note. Holds.
- Bad News retest with 150 participants "no note of its own": only named inside the roozenbeek-2022 and higham-2024 notes. Holds.
- Pennycook 2024 "without a source note": DOI appears only inside the roozenbeek-2022 note. Holds.
- "no journal version was found" (Sun): Crossref relation empty today; note checked the same day.
- "no adversarial collaboration ... held in the library": `grep -i "adversarial collaborat" library/` gives one hit, coles-2022-many-smiles, another topic. Search string recorded in the claim.
- No outside repeat of the 48-hour null: capewell-2024 note line 41 still says not independently replicated; neither new note tests it.
- `tools/carryback.py --unit prebunking-durability --min-score 3`: five candidates. The two new notes are now linked. mcguire-1961 (origin only), stray-2026 (shared author mention) and pfander-2025 (coding of ratings) do not bear on the claim's statements.

## Sibling check

Read as they stand now: `map/7-media-digital-crowds/misinformation/prebunking.md` and `map/2-social-influence/persuasion/inoculation-theory.md`. Neither had been edited when I read them. Both still carry the 30,530 base, the three-to-four-week exception and the no-note wording, so claim and cards disagree until the theorist's batch lands. After the impact file's card bullets are applied they agree: ratings of false items fall at once, discernment is disputed, the effect fades.

## Twins in other owners' files (current line numbers)

Theorist:

- `map/7-media-digital-crowds/misinformation/prebunking.md:62`: outside support is three items, not one meta-analysis.
- `map/7-media-digital-crowds/misinformation/prebunking.md:66`: den Elzen has a note; drop "abstract only; no source note and no weight".
- `map/7-media-digital-crowds/misinformation/prebunking.md:67`: base is 19,260 people with 729 inoculated; the three-to-four-week gain is a phase row shared with control.
- `map/2-social-influence/persuasion/inoculation-theory.md:68`: "one outside meta-analysis" and "five of the eleven" are stale; five of thirteen once both slugs are in `sources`.
- `map/2-social-influence/persuasion/inoculation-theory.md:76`: same base and reading faults; both papers have notes.
- `map/2-social-influence/persuasion/inoculation-theory.md:87`: search list should name both new notes.
- `frontier/frontier-misinformation-and-correction.md:251`, `:262`, `:270`: as in the impact file.
- `frontier/review.md:897`: as in the impact file.
- `exams/exam-intervene-ethically.md:205`: "days to weeks" against the cards' "days to months" (side find from the impact file, not caused by the notes).

Librarian (higham-2024, simchon-2026 and modirrousta-galian-2023 already carry the links when I looked):

- `library/frontier-2020s/lu-2023-inoculation-meta.md:128`: "unresolved by a neutral team" is thinner than the library.
- `library/frontier-2020s/maertens-2021-long-term-inoculation.md:40`: add the outside trial of the same game.
- `library/frontier-2020s/sun-2025-prebunking-ipd-network-meta.md:72` and `library/frontier-2020s/den-elzen-2026-bad-news-youth.md:69`: "Cards that depend on it" now includes `ledger/claims/prebunking-durability.md`.

Caution for every owner applying this impact file: do not write "first registered test by a team with no author tie to the developers". The 2025 critic-team retest recorded at `library/frontier-2020s/roozenbeek-2022-inoculation-videos.md:49` is earlier, preregistered and has no developer author.

## For the orchestrator

- No changelog row: no grade moved.
- A rebuild changes the claim's counts in `ledger/LEDGER.md` to 5 supporting and 6 opposing.
- Librarian countersign owed on `ledger/claims/prebunking-durability.md`.
- Nothing came from memory; the memory store for this repository is empty.
