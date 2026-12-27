# O3 apply: preference-falsification, theorist (owner)

Date: 2026-12-27. Impact file: `work/o3-impact-preference-falsification.md`. One file in the task.

## Pages opened today

- Note `library/frontier-2020s/tannenberg-2021-autocratic-bias.md`, read whole (`verified: true`).
- Abstract: `https://api.openalex.org/works/doi:10.1080/13510347.2021.1981867` (200; one author, 2021, not retracted). Three answer families, "more than 228,000 respondents in 37 African countries", bias called substantial and significant, no size.
- Supplement: `https://api.figshare.com/v2/articles/19852632`, file `fdem_a_1981867_sm5292.pdf` (200, 28 pages, CC BY 4.0). Read as text: Table 2 (0.26 (0.04); -0.27 (0.07); three stars = p < 0.01; 156 country-years; 183,900 observations; opposition parties -0.13 and 0.17), Table 18, Appendix E, Tables 21 to 23 (6 of 34 interactions at p < 0.05, 5 negative), Appendix G, Tables 25 and 26 (10 of the 11 trust items at p < 0.05; government news media at p < 0.1).
- Contrary study, abstract: HAL search API, record hal-03355118 (200). Eight countries, over 20 questions, no systematic bias by sponsor belief, leftover differences shrink under propensity score matching, second comparison with statistics-office surveys. No split by regime type stated. No note held.
- Sibling claim `ledger/claims/preference-falsification-and-sudden-cascades.md` as it stands now (draft, o3_p8 record present). Sibling notes shen-2021, jiang-2016 as they stand now.

## Changed: map/2-social-influence/norms/preference-falsification.md

Frontmatter: `sources` gains `tannenberg-2021-autocratic-bias`; `status: draft`; `reviewer_agent` cleared; `last_checked: 2026-12-27`; record `o3_p8` added; earlier records kept. Grade `contested` untouched.

| Impact bullet | What the card says now | Written from |
|---|---|---|
| L7 sources | slug added | note frontmatter (`verified: true`) |
| L58 boundary | second boundary line: the bias tied to sponsor belief grows as the electoral democracy score falls and is absent in more democratic countries; observational; the eight-country null named | note, Method (interaction with `v2x_polyarchy`) and Key findings; abstract |
| L59 | no change ("the one natural experiment held" tried by grep: jiang-2016 only) | grep of `library/` for natural experiment with falsif, self-censor, regime support |
| L63 to L65 Evidence | new bullet with three sub-bullets: design, sample (abstract's figures), exposure not assigned, direction, apolitical items; size (abstract gives none; Table 2 coefficients, standard errors, p level, 183,900 respondents, 156 country-years; no percentage points because the scale is in the unopened article); limits (Table 18; matched rerun; the librarian's supporter caution; between-person comparison; nothing on cascades; not a replication of the Shanghai result; abstract and supplement only); pointer to the null | note, Method, Key findings, Replication and critique; supplement Table 2, Table 18, Appendix G opened |
| L67 grade paragraph | two held measurements, independent, neither with a size in points; no replication, meta-analysis or large preregistered study on the supporting side, with a wider `(searched: ...)` list that includes the new note; unheld studies relisted (two Chinese list studies; Isani and Schlipphak, Guan, Kobayashi and Chan from the new note; the contrary eight-country study); the cascade absence line kept | note, Replication and critique; grep below |
| L72 Shen bullet | "no note of its own" removed and linked; corruption perceptions added; "points the other way" replaced: the two studies agree on silence (Appendix E, 6 of 34, 5 negative) and differ on what silence shows | note, Key findings (Silence) and Replication and critique (Held notes); Appendix E and Tables 21 to 23 opened |
| Notes 1 (counter) | new counter-evidence bullet for the eight-country null, worded as recorded in the note, no weight, abstract only, with what the abstract leaves unsaid | note, Replication and critique; HAL abstract opened |
| L75 limits | link added: the false-"yes" limit now has observational evidence | note, What it changes in the map |
| L88 forecasting | third item: a more autocratic regime together with respondents who think the government ordered the survey; stated as a check with no size; the null named | note, Key findings |
| L89 marketing | "ask who the respondent thinks is asking", marked as carried over from a state setting and as the librarian's untested transfer | note, What it changes in the map (last bullet) |
| L94 | scope added: pooled list experiments across survey topics, link to blair-2020; the pooled figure is not specific to autocracies; one held study calls the bias substantial in more autocratic countries, no size in points held | blair-2020 note (Thesis, Key findings, Replication and critique); abstract |

One addition beyond the bullets: diagnostic question 6 ("Who do respondents think ordered the survey, and does that asker have power over them?"). It follows the new How-to-use checks. No fact rests on it.

Wording choice that differs from the impact file, on purpose: the impact file says believers gave "more favourable answers". The card says the belief "goes with a bias" on trust, approval and perceived corruption, and that the author reads it as self-censorship in the regime's favour. The abstract says "bias" and does not print a direction per item; the supplement's signs fit the favourable reading for trust only if a higher score means more trust, and the coding of the corruption items is in the unopened article. The sibling claim words it the same way.

## Absence and thinness lines tried

- "No replication, meta-analysis or large preregistered study on the supporting side": grep of `library/` for list experiment, falsif, self-censor, sensitivity bias, Afrobarometer: 32 files. Held measurements of falsified regime support: jiang-2016 (primary-study) and tannenberg-2021 (primary-study) for; shen-2021, frye-2017 and blair-2020 (meta-analysis) against. `evidence_type` of all 13 sources read: no replication or large-preregistered among them; the two meta-analyses (blair-2020, matthes-2018) sit on the counter side.
- "The one natural experiment held": jiang-2016 only.
- "No field source measured hidden preferences first and then watched a cascade arrive": unchanged; the new note says nothing on cascades; the Hong Kong panel recorded in it is before and after a law, not a cascade.
- `carryback.py --unit preference-falsification --min-score 3`: top candidate is the new note (score 5). The six others (bundestag-1994, efferson-2019, ehret-2022, glynn-1997, macy-2020, oliver-1985) touch the threshold or Leipzig halves, were screened in the earlier pass and are not changed by this note.

## Sibling check

Card and claim agree: both `contested`; both hold two measurements of falsified regime support with no size in points; both say the new study supports the first half only; both say it agrees with shen-2021 on silence and differs on what silence shows; both carry the eight-country null as unheld, no weight. The claim's unit count (6 for, 4 against) is not repeated in the card.

## Declined

- None of the impact bullets was wrong against the note.
- Not applied as written: "more favourable answers" (see the wording choice above). Direction kept as the author's reading.

## Changelog rows owed

None. The file is a card and its grade did not move.

## Twins seen in other files (not edited; outside the task message)

- `library/frontier-2020s/tannenberg-2021-autocratic-bias.md:90`: "None yet (note written 2026-12-27)" and line 92 "Files that name the study without a link" are stale. The card, the claim, shen-2021, jiang-2016, kuran-1991, kuran-1995 and both application manuals now link the note.
- `synthesis/unified-model.md:62`: card gloss gives only the pooled list figure; add the held African study (observational, no size in points) with the link.
- `exams/exam-predict-and-forecast.md:142`: "a meta-analysis finds the hidden gap is typically under 10 percentage points" for a regime question; add that the pooled figure is not specific to autocracies and that one held study finds a bias in more autocratic countries, without a size.
- `exams/exam-intervene-ethically.md:88`: "most measured gaps are small" needs the card's scope (pooled list experiments across survey topics).
- `mind/playbooks/break-pluralistic-ignorance.md:60`: "Per [[preference-falsification]], most measured gaps are small" needs the same scope.
- `methods/fieldwork.md:103`: bias 3 has one example; the held study is a survey example (who the respondent thinks is asking).
- `mind/02-diagnostic-questions.md:51` and `mind/03-mechanism-selector.md:124`: may add the perceived-asker check. Low priority.
- Read and in step with the card today: `applications/marketing/crowd-patterns-in-marketing.md:122` and `applications/sales/crowd-patterns-in-sales.md:109` (both already carry the scope and the check).

## Requests

- Librarian: a note for Calvo, Razafindrakoto and Roubaud 2019 (DOI 10.1016/j.worlddev.2019.104609; abstract open at HAL) would let the null carry weight; a note for Robinson and Tannenberg 2019 would add a sized measurement (it shares an author with the held study). Both are blocked by the owner's no-new-notes rule today.
- Skeptic: recheck of the card.

## Checks run

- `python3 tools/wording_check.py --offline --cross --paths map/2-social-influence/norms/preference-falsification.md`: 0 prose hits (two runs shared with the abstract were found and reworded first). Own 5-, 6- and 7-word check against the OpenAlex abstract, the supplement text and the HAL abstract: no run of 6 or more; one 5-word run, the list of the three answer families.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: `validate: 0 error(s)`. No other agent's file was failing at that moment.
