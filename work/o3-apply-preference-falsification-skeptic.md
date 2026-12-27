# O3 apply: preference-falsification, owner part (skeptic)

Date: 2026-12-27. Worklist: `work/o3-impact-preference-falsification.md`, section `### ledger/claims/preference-falsification-and-sudden-cascades.md`. One file in my task; one file changed.

## Opened today

- `library/frontier-2020s/tannenberg-2021-autocratic-bias.md`, read whole, twice (the librarian changed its critique section while I worked; the second read is the one I wrote from).
- https://api.openalex.org/works/doi:10.1080/13510347.2021.1981867 (200): abstract, one author, not retracted.
- https://api.openalex.org/works/doi:10.1177/2053168019856449 (200): Robinson and Tannenberg 2019, two authors, 24.5 to 26.5 points.
- https://api.archives-ouvertes.fr/search/?q=title_t:%22Fear%20of%20the%20state%20in%20governance%20surveys%22 (200, records hal-03355118 and hal-02458876) and https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.worlddev.2019.104609?fields=title,abstract (200): Calvo, Razafindrakoto and Roubaud 2019 abstract. https://api.crossref.org/works/10.1016/j.worlddev.2019.104609 (200): record confirmed, World Development 123, no abstract, no update.
- OpenAlex abstracts (200 each) for Isani and Schlipphak 2022 (10.1007/s11135-022-01517-3), Guan 2026 (10.1177/01925121261498101), Kobayashi and Chan 2022 (10.1093/ijpor/edac028).
- Sibling files as they stood: the card `map/2-social-influence/norms/preference-falsification.md` (not yet edited when read), and the notes shen-2021, jiang-2016, kuran-1991, kuran-1995 (already edited by the librarian).
- Tools: `twins.py --slug tannenberg-2021-autocratic-bias`; `carryback.py --unit preference-falsification-and-sudden-cascades --min-score 3` (no new candidate that touches the claim's own statements).

The supplement PDF was not re-opened in this step. The Table 2, Table 18, Appendix E and Appendix G facts come from the note, which is `verified: true` and was compared with the supplement in the `skeptic_o3` pass today.

## ledger/claims/preference-falsification-and-sudden-cascades.md: changed

Frontmatter
- `supporting` gains `tannenberg-2021-autocratic-bias` (ruling: first half only). Units by author: 6 for (Kuran article and book count once), 4 against.
- `grade_history` gains a 2026-12-27 row, grade `contested`, same grade as before.
- `status: draft`, `reviewer_agent` cleared, `last_checked: 2026-12-27`, record `o3_p8` added. Earlier records kept.

Body, by impact bullet
- L41 bullet (two held measurements): the paragraph now says two held notes on the supporting side measure falsification of regime support and neither gives a size in points, with its search list. The Shanghai paragraph is unchanged in substance and is now called a natural experiment. A new block on the African study follows. Written from the note's Method (design, Afrobarometer rounds 2 to 7, sample, unassigned exposure, "written from the abstract and the online supplement"), Key findings (abstract lines; Table 2 columns 1 and 5) and Replication and critique (both limits, the librarian's caution marked as such, not a replication, no preregistration read).
- L43 bullet (false "yes"): a new paragraph from the note's Key findings, Silence line, and its Held notes line. It keeps the scattered pattern (6 of 34, 5 with the sign that means more skipping where democracy is lower), says the study does not contradict the nonresponse finding, and says the two agree on silence and differ on what silence shows.
- L45 bullet (stale "without notes"): the African study is out of the unheld paragraph. "A study that answers it" is gone. Robinson and Tannenberg 2019 and Carter, Carter and Schick 2024 stay as unheld; the shared author is still stated. Four studies recorded in the new note are added as unheld, without weight: Isani and Schlipphak 2022 (same programme, not independent), Guan 2026, Kobayashi and Chan 2022, and the contrary Calvo 2019 with both URLs opened today, what its abstract says and what it leaves unsaid (no split by regime type, eight countries not named). The Russian sentences are unchanged.
- L52 bullet (solid trigger): the stale lines are replaced. The two Chinese studies have no note (search list given). The African study has a note and does not meet the trigger. The independence line on Robinson and Tannenberg 2019 is added, lower count stands.
- L35 and L47: unchanged, as ruled.

Grade: `contested`, unchanged. No split.

## Declined or narrowed against the note

- Impact bullet for L41 (by reference to the card bullet) says the belief "goes with more favourable answers on trust, approval and corruption perceptions". Not applied in that form. The abstract says only that the bias exists on those three families. The note (Key findings, Corruption line; Method, last paragraph) says the coding direction of the corruption items and the scales are in the unopened article. The claim says: a bias on the three families; the author reads it as self-censorship in the regime's favour; the Table 2 signs fit that for trust if a higher score means more trust.
- Impact bullet for L45 says "the supplement gives the Table 2 coefficients above". Applied, but placed in the held-study block, not in the unheld paragraph, since the study is no longer unheld.
- Nothing else declined.

## Wording

- `python3 tools/wording_check.py --offline --cross --paths ledger/claims/preference-falsification-and-sudden-cascades.md`: 0 prose hits, 0 long quotes.
- Own check of 5-, 6- and 7-word runs against the six abstracts opened today. Three runs of 7 or more were found in my first draft (Tannenberg sample phrase, Calvo topic list, Guan gap phrase) and rewritten. Left: the number range "24.5 to 26.5 percentage points" and the term "trust in the head of state" (6 words).

## Changelog rows owed

None. The grade did not move.

## For the orchestrator

- `ledger/LEDGER.md` row for this claim goes from 6 | 4 to 7 | 4 slugs on the next build.
- Librarian countersign needed for this claim.
- Validator at my last run: 6 errors, none in my file. Three in `work/r6-o3-leads.md` and three in `ledger/claims/ego-depletion.md`, all the broken link `[[mental-effort-lowers-later-self-control]]` (another agent's task in progress: the new claim file is not written yet). My file: no error. The warnings that verified files link a draft claim clear at the countersign.

## Twins in other owners' files

- map/2-social-influence/norms/preference-falsification.md:67: "Three supporting measurements ... one across 37 African countries ... carry no weight" is stale; the African study is held as [[tannenberg-2021-autocratic-bias]] and counts as one supporting unit for the first half. Not yet edited when read. (theorist; already in the impact file)
- map/2-social-influence/norms/preference-falsification.md:72: "a 2021 study, with no note of its own, that points the other way ... trust and approval" is stale and too wide; three answer families; it agrees with Shen and Truex on silence. Not yet edited when read. (theorist; already in the impact file)
- library/frontier-2020s/tannenberg-2021-autocratic-bias.md:76: "moderate in most cases and large in" is a 7-word run shared with the Guan 2026 abstract (OpenAlex, opened today). Needs a reword. New find. (librarian)
- library/frontier-2020s/tannenberg-2021-autocratic-bias.md:90 and :92: "None yet" and "Files that name the study without a link" are stale for the claim, which now links the note and lists it under `supporting`. (librarian; already in the impact file)
- library/frontier-2020s/shen-2021-self-censorship.md:48 and :51, library/bench/jiang-2016-lying-or-believing.md:45, library/bench/kuran-1991-now-out-of-never.md:45, library/core-50/kuran-1995-private-truths.md:48: "more favourable answers on trust, approval and corruption perceptions". For corruption the direction is not on an opened page (note L58: coding direction in the unopened text). Advisory: say "a bias" for corruption, or attribute the favourable reading to the author. The wording came from my own impact file, which was one step past the note. (librarian)

## Could not verify

- The article text of Tannenberg 2021 (scales, coding direction): not opened by anyone; the claim says so.
- Calvo 2019 full text: not opened; abstract only, stated in the claim.
- The correction to Isani and Schlipphak 2022: not opened; stated in the claim.
