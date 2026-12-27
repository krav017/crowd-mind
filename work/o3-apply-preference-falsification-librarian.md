# O3 apply: preference-falsification, librarian (owner part)

Date: 2026-12-27. Worklist: `work/o3-impact-preference-falsification.md`. Five library notes, all changed. No grade is mine to move; none moved. No new note written.

## Pages opened today

- `https://api.crossref.org/works/10.1080/13510347.2021.1981867`: one author, Democratization 29(4), 591-610, online 2021-11-15, print 2022-05-19, no `update-to`, `relation` empty. The reference list holds Calvo 2019 and Kuran, "Private Truths, Public Lies", Harvard University Press, 1997.
- `https://api.openalex.org/works/doi:10.1080/13510347.2021.1981867`: abstract; not retracted. Three answer families (trust, approval, corruption perceptions); "more than 228,000 respondents in 37 African countries"; bias called substantial and significant, no size.
- `https://api.figshare.com/v2/articles/19852632` and its file `fdem_a_1981867_sm5292.pdf` (CC BY 4.0, 28 pages), text layer read. Appendix E: no systematic sign of more refusals or don't-know answers among people who name the government in autocracies; cites Kuran 1997 for the safe-answer reading; names Shen and Truex and offers the answer-based measure as a complement and contrast. Appendix G: selection into treatment does not seem to explain the effect, "in contrast to Calvo et al. (2019)". Figure 6, page 25: 36 country panels, six rows of six, counted by name.
- `https://api.archives-ouvertes.fr/search/?q=title_t:%22Fear%20of%20the%20state%20in%20governance%20surveys%22` (with a field list): two HAL records. hal-03355118 (World Development, 2019) carries the sentence on selection on observables and propensity score matching; hal-02458876 does not.
- `https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.worlddev.2019.104609?fields=title,abstract,...`: same abstract without the matching sentence.
- `https://api.crossref.org/works/10.1016/j.worlddev.2019.104609` and the OpenAlex record for the same DOI: record confirmed (World Development 123, 104609, November 2019); neither carries an abstract; OpenAlex marks it not retracted.
- `https://api.openalex.org/works/doi:10.1017/s0007123419000735`: Shen and Truex abstract, re-read; the note's findings hold.

## Per file

### library/frontier-2020s/tannenberg-2021-autocratic-bias.md (changed)

- Replication and critique, the Calvo bullet (impact L72). Written from the HAL and Semantic Scholar abstracts opened today, not from the impact file. Now says: eight African countries, Afrobarometer set beside statistics-office governance surveys, more than 20 similarly worded questions; no systematic difference in answers by sponsor belief; leftover differences put down to selection on observed traits and reduced by propensity score matching (HAL record hal-03355118 only); the second comparison, which the abstract calls an experimental design, also shows no systematic self-censorship. Kept: Crossref and OpenAlex carry no abstract. Added: the abstract does not say the test was split by regime type and does not name the eight countries; full text not opened; no note held, no weight on a grade.
- Method, one new line (impact, optional): Figure 6 shows 36 country panels against the abstract's 37; the opened pages do not explain the gap; 37 is the abstract's.
- Frontmatter: `status: draft`, `reviewer_agent` cleared, `o3_p8` record added, `skeptic_o3` kept.

### library/frontier-2020s/shen-2021-self-censorship.md (changed)

- Replication and critique, first paragraph (impact L43): the silence-not-lying limit now points to the held note as observational evidence.
- Replication and critique, second paragraph (impact L45), split in two. Robinson and Tannenberg 2019 stays as the one study that cuts against the reassuring reading on size (still no note: `ls library/*/ | grep -i robinson` is empty). The African study is linked and restated from the note's Method, Key findings and Replication sections: observational multilevel analysis, Afrobarometer rounds 2 to 7, more than 228,000 people in 37 countries by its abstract, belief not assigned, trust, approval and corruption perceptions, more autocratic and not more democratic, no size in percentage points, note written from abstract and supplement. Its relation to this paper is narrowed: Appendix E also reports no systematic extra silence (6 of 34 interactions at p < 0.05, 5 negative), names this paper, and argues a frightened respondent gives the safe answer. It cuts against reading low nonresponse as sincere support, not against the nonresponse finding. Hedges carried: believers are more rural, less schooled and poorer; the supporter-confound caution is the librarian's. The contrary eight-country study is named as recorded in that note, without weight.
- What it changes in the map (impact L48): the opposing-evidence line now carries the limit (speaks to silence only; low nonresponse and shaded answers can both be true).
- Frontmatter: `status: draft`, `reviewer_agent` cleared, `last_checked: 2026-12-27`, `o3_p8`.

### library/bench/jiang-2016-lying-or-believing.md (changed)

- Replication and critique (impact L44): the prevalence sentence now says the evidence is split and most held notes point the other way. One sentence block added after the Frye sentence, from the note's Method and Key findings: 37 African countries (abstract's count), more favourable answers on the three families where rule is more autocratic, observational, no size in percentage points, not a replication of this paper. Contrary study named without weight.
- Frontmatter as above.

### library/bench/kuran-1991-now-out-of-never.md (changed)

- Replication and critique (impact L44): the held note joins the "for" side of the direct measurements, with limits from the note's Replication section: observational, compares different people, no size in percentage points, silent on cascades and surprise. Contrary study named without weight.
- Frontmatter as above.

### library/core-50/kuran-1995-private-truths.md (changed)

- Replication and critique (impact L47): after the Shen inference, the held note qualifies it. Appendix E: more favourable answers yet no systematic sign of more skipped questions; the author cites this book (1997 Harvard edition by the Crossref reference list, both opened today) for the safe-answer reading. Observational, belief not assigned, no size in percentage points. Contrary study named without weight.
- Frontmatter as above.

## Declined or held back

- Impact, tannenberg L88 to L90 ("Cards that depend on it" rewrite): not applied. The task message says the orchestrator regenerates these lists at the end. The section still reads "None yet" and still lists three files as naming the study without a link; after today's edits that line is stale for shen-2021 and for the claim. Owed by the orchestrator.
- shen-2021 "Cards that depend on it" still names topics, not files. Left for the same reason.
- No bullet of the impact file was wrong against the note or the opened pages.

## Absence and thinness lines tried

- "no note yet" for Robinson and Tannenberg 2019 and Carter, Carter and Schick 2024 (shen-2021, jiang-2016): no file for either in `library/` (the only `carter-` file is carter-2015, another topic).
- No note held for Calvo 2019, Isani 2022, Guan 2026, Kobayashi 2022: `ls library/*/ | grep -i` for each first author, empty.
- kuran-1991 "Direct measurement gives mixed results": grep of `library/` for preference falsification, self-censorship, list experiment, hidden opposition and regime support. Held direct measurements on regime support are jiang-2016, tannenberg-2021, shen-2021, frye-2017, blair-2020 and opp-1993; all six are now in the paragraph. shen-2025 is another design (propaganda exposure) and stays out, as the impact file rules.
- jiang-2016 "It is the best direct evidence for the first half" (What it changes in the map) was not on the worklist and was left. It is still a fair reading: it is the only held study that sets a measure of actual support beside expressed support. Advisory for the second key.

## Checks

- `python3 tools/wording_check.py --offline --cross --paths <file>`: 0 prose hits, 0 long quotes on all five (two 7-token runs against the Tannenberg abstract in shen-2021 were reworded first).
- Own 6-token check of every added line against the Tannenberg abstract, the Shen abstract, both HAL abstracts and the appendix text: 0 runs after one reorder in the Calvo bullet.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: 0 errors on the last run. Two earlier runs showed 3 errors, all in `work/r6-o3-leads.md` (broken link `[[mental-effort-lowers-later-self-control]]`), another agent's file, gone by the last run. None in my five files at any point.

## Twins for other owners

- map/2-social-influence/norms/preference-falsification.md:67: still says three supporting measurements sit inside notes without notes of their own, "one across 37 African countries". The African study is held as [[tannenberg-2021-autocratic-bias]] (in the impact file; not yet applied when I looked).
- map/2-social-influence/norms/preference-falsification.md:72: still says "a 2021 study, with no note of its own, that points the other way". It is held; it covers trust, approval and corruption perceptions; and it agrees with Shen and Truex on silence (Appendix E), differing only on what silence shows.
- ledger/claims/preference-falsification-and-sudden-cascades.md:70: already carries the Calvo abstract from HAL. It agrees with the note as rewritten. No twin left there.
- library/frontier-2020s/tannenberg-2021-autocratic-bias.md:90 and :92 (orchestrator): "None yet" and "Files that name the study without a link" are stale.

## Changelog rows owed

None. No claim file is mine in this step and no grade moved.

## Outside finds (no note, no weight)

- Calvo, Razafindrakoto and Roubaud 2019, World Development 123, 104609, DOI 10.1016/j.worlddev.2019.104609. Abstract open at HAL (hal-03355118) and Semantic Scholar. A null on sponsor belief in eight African countries, same survey programme. Strongest counter-evidence to the Tannenberg note. A note for it would let the card and claim count it as opposing.
