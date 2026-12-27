# O3 impact: preference-falsification

Skeptic, read-only, 2026-12-27. One new note: `library/frontier-2020s/tannenberg-2021-autocratic-bias.md` (verified, signed `skeptic_o3`, verdict minor).

## Notes

What I opened today, apart from the repo files:

- OpenAlex record and abstract, `https://api.openalex.org/works/doi:10.1080/13510347.2021.1981867`: one author, 2021, not retracted. The abstract names three answer families: trust, approval and corruption perceptions. It says "more than 228,000 respondents in 37 African countries". It calls the bias substantial and significant and gives no size.
- The supplement PDF from Figshare (`https://api.figshare.com/v2/articles/19852632`, file `fdem_a_1981867_sm5292.pdf`, 28 pages, CC BY 4.0). Table 2, column 1 (trust in the president): sponsor 0.26 (0.04), sponsor x democracy -0.27 (0.07), both three stars (p < 0.01), 156 country-years, 183,900 observations. Appendix E and Appendix G read; they say what the note says. Tables 21 to 23 hold 13 + 12 + 9 = 34 nonresponse models. Figure 6 rendered and read by eye.
- Every librarian lead checked against these pages. All five hold.

Two things the note does not carry. Neither changes a grade.

1. **The contrary study can be read.** The note (L72) says what Calvo, Razafindrakoto and Roubaud 2019 found "is not verified here", because Crossref and OpenAlex carry no abstract. The abstract is open at HAL (`https://api.archives-ouvertes.fr/search/?q=title_t:%22Fear%20of%20the%20state%20in%20governance%20surveys%22`, record hal-03355118) and at Semantic Scholar (`https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.worlddev.2019.104609?fields=title,abstract`). Both opened today. It says: Afrobarometer data from eight African countries; more than 20 questions on democracy, trust in institutions and perceived corruption; no systematic response bias between respondents who think the government is behind the survey and those who think an independent body is; a second comparison, surveys run by national statistics offices against Afrobarometer, also shows no systematic self-censorship. The HAL abstract adds that leftover differences come from selection on observed traits and shrink under propensity score matching. The abstract does not say the test was split by regime type. This is the strongest counter-evidence to the new note: same survey programme, same exposure, a null. It has no note and the owner's rule allows none, so it is an outside find without weight. It must be named wherever the new study is cited as support.
2. **Figure 6 shows 36 country panels**, not 37 (counted by eye on the rendered page 25 of the PDF). The abstract says 37. The opened pages do not explain the gap. Keep "37" and attribute it to the abstract. Figure 6 shows Egypt in Afrobarometer rounds 5 and 6 only; the supplement gives no calendar dates for rounds.

Independence. The note is its own unit: one author, shared with no held note, and no held note uses Afrobarometer (grep of `library/`, repeated today). It is `evidence_type: primary-study`. It is observational and no preregistration was read. It is not a replication of [[jiang-2016-lying-or-believing]]: different country, design and measure.

## Affected files

Priority A = a line is false, stale or names the study without a link. Priority B = the line is true but thinner than the library.

### map/2-social-influence/norms/preference-falsification.md  (owner: theorist)  [A]

- L7 `sources`: add `tannenberg-2021-autocratic-bias`.
- L58 (Boundary conditions) [B]: now gives the Shen boundary only (more concealment where the executive faces no electoral competition). The note says the shading by sponsor belief grows as the country's electoral democracy score falls, and is absent in more democratic countries. Must add that as a second boundary line with `[[tannenberg-2021-autocratic-bias]]`. Both point the same way.
- L59: "In the one natural experiment held" stays true. The new study is observational, not a natural experiment. No change.
- L63 to L65 (Evidence) [A]: no bullet for the study. Must add one, from the note: observational multilevel analysis of existing surveys (Afrobarometer rounds 2 to 7); over 228,000 people in 37 African countries (abstract); the exposure is the respondent's own belief that the government, not an independent body, ordered the survey, and it was not assigned; in more autocratic countries that belief goes with more favourable answers on trust, approval and corruption perceptions, and not in more democratic ones; harmless apolitical questions show no systematic link to regime type. Size: the abstract says substantial and gives none; the supplement prints, for trust in the president, 0.26 (SE 0.04) for the belief and -0.27 (SE 0.07) for its interaction with democracy, both p < 0.01, 183,900 respondents in 156 country-years (Table 2); the scale is defined in the unopened article, so no figure in percentage points. Hedges that must travel with it: believers differ from non-believers (more rural, less schooled, poorer, Table 18); matching on five observed traits does not remove unobserved ones; a regime supporter may both see the state behind the survey and trust the state (the librarian's caution, not the source's); it compares people, it never sees one person's private and public view; it says nothing about cascades; the full text was not opened. Counter-evidence to name without weight: the eight-country study in Notes 1.
- L67 (grade paragraph) [A]: "Three supporting measurements are recorded inside those notes without notes of their own, two in China and one across 37 African countries, and they carry no weight here" is stale. The African study is now held and counts as one supporting unit for the falsification half. The two Chinese list studies remain without notes. If the owner keeps a count of unheld studies, recount from the notes: the new note also records, without notes, Isani and Schlipphak 2022 (same Afrobarometer data, same direction, not independent), Guan 2026 (list experiments in 13 nondemocratic regimes, list estimates lower), Kobayashi and Chan 2022 (Hong Kong panel) and the contrary Calvo 2019. "The supporting side has no replication or meta-analysis in the library" stays true; its `(searched: ...)` list must now include the new note. "No field source measured hidden preferences first and then watched a cascade arrive" stays true.
- L72 (Best counter-evidence, Shen bullet) [A]: "The same note records a 2021 study, with no note of its own, that points the other way ... biased answers on trust and approval". Two errors now. (a) "with no note of its own" is stale: link `[[tannenberg-2021-autocratic-bias]]`. (b) "trust and approval" omits corruption perceptions. Also (c) "points the other way" is too wide. The supplement (Appendix E) also reports no systematic extra refusals or don't-know answers among people who name the government in autocracies (6 of 34 interactions significant at p < 0.05, 5 of them negative). It agrees with Shen and Truex on silence. It differs on what silence shows: its argument is that a frightened respondent gives the safe answer instead of none. Must say that.
- L75 (Limits of this side) [B]: "a nonresponse index cannot see a false 'yes'" was an argument. A held note now gives evidence for it. Add the link.
- L88 (How to use it, forecasting) [B]: the list of evidence that justifies raising the base rate has two items (a recent visible sanction; a list gap measured in that country). Add a third from the note: how autocratic the country is, and who respondents think ordered the survey. State it as a check, with no size.
- L89 (marketing and research) [B]: may add the note's practical point, ask who the respondent thinks is asking, marked as carried over from a state setting. The transfer to customers and staff is the librarian's, not the source's.
- L94 [B]: "Most measured gaps are small." True of pooled list experiments across survey topics ([[blair-2020-sensitivity-bias]]). It now sits beside a held study that calls the shading substantial in more autocratic countries. Must carry its scope: pooled list experiments; no size in points is held for the autocratic case.
- After the edit: `status: draft`, skeptic recheck. Grade stays `contested` (ruling below).

### ledger/claims/preference-falsification-and-sudden-cascades.md  (owner: skeptic; librarian countersigns)  [A]

- L6 `supporting`: add `tannenberg-2021-autocratic-bias`. It supports the first half only, as jiang-2016 does. Units become 6 for, 4 against. LEDGER.md row goes from 6 | 4 to 7 | 4 slugs on the next build.
- L13 `grade_history`: add `{date: 2026-12-27, grade: contested, reason: "re-judged after the tannenberg-2021 note: one observational study, first half only, no size in points; no replication, meta-analysis or large preregistered study on the supporting side"}`. No changelog row: the grade does not move.
- L41 [B]: "[[jiang-2016-lying-or-believing]] is the best measured case among the notes." Now two held measurements: one natural experiment in one city, one cross-national observational study. Say so; add the new study here with its link, design, sample and hedges (same facts as the card, Evidence).
- L43 [B]: "A nonresponse index cannot see a false 'yes'." Add the held evidence and the narrower relation to Shen and Truex (agree on silence, differ on what silence shows; Appendix E).
- L45 [A]: the study sits under "Evidence without notes of its own". Stale: move it out and link it. "The [[shen-2021-self-censorship]] note records a study that answers it" is stale and too wide (see card L72 c). "trust and approval" omits corruption perceptions. "the abstract calls the bias substantial and gives no size" is true of the abstract only: the supplement gives the Table 2 coefficients above, which cannot be turned into points. "by a co-author of the first Chinese study" stays true and stays in. The paragraph keeps Robinson and Tannenberg 2019, Carter 2024, Chapkovski and Schaub 2022, the 2023 repeat and the 2026 paper as unheld. Add the contrary eight-country study (Notes 1) as unheld, with the URL opened.
- L52 (What would change the grade) [A]: "The African study is a third if its full text gives a size. None has a note." Stale. The African study has a note. It does not meet the trigger: no size in percentage points on an opened page, and it is not a meta-analysis or a large preregistered study. The two Chinese studies still have no note. Add one line on independence: if Robinson and Tannenberg 2019 gets a note, it shares an author with the held study on the same question, so the two count as one unit toward "two or more independent measurements" until the librarian shows otherwise (lower count stands).
- L35 and L47 stay true.
- After the edit: `status: draft`, librarian countersign. Grade stays `contested`.

### library/frontier-2020s/shen-2021-self-censorship.md  (owner: librarian)  [A]

- L45: "Tannenberg (2021 ... abstract read on OpenAlex, no note yet)". Stale: link `[[tannenberg-2021-autocratic-bias]]`. "trust and approval" must read trust, approval and corruption perceptions. "Two studies cut against the reassuring reading" is too wide for this one: Appendix E of its supplement also finds no systematic extra refusals or don't-know answers, names this paper, and offers its answer-based measure as a complement and contrast. It cuts against reading low nonresponse as sincere support. It does not cut against the nonresponse finding.
- L43 [B]: "So the paper bounds evasive silence, not lying" can now point to the held note as evidence.
- L48 [B]: "leading opposing evidence" should carry the limit: it speaks to silence, and a held study finds shaded answers without extra silence.
- After the edit: skeptic re-sign.

### library/frontier-2020s/tannenberg-2021-autocratic-bias.md  (owner: librarian)  [A after N3]

- L72: "what that paper found is not verified here". The abstract is open at HAL and Semantic Scholar (Notes 1). Replace with what it says, the two URLs, and "no note held". Keep the fact that Crossref and OpenAlex carry no abstract.
- L88 to L90: "None yet" and "Files that name the study without a link" go stale once the card, claim and shen-2021 are edited. Rewrite as the "As of <date> these files cite the note" line.
- Optional: one line that Figure 6 shows 36 country panels against the abstract's 37.

### library/bench/jiang-2016-lying-or-believing.md  (owner: librarian)  [B]

- L44: "Broader evidence points the other way on prevalence", followed by Shen, Blair and Frye. One-sided now: a held cross-national study points the same way as this paper for more autocratic countries. Add one sentence and the link, with "observational, no size in points".

### library/bench/kuran-1991-now-out-of-never.md  (owner: librarian)  [B]

- L44: "Direct measurement gives mixed results", then jiang-2016 for and shen-2021, frye-2017 against. The list of held direct measurements is short by one. Add the new note on the "for" side with its limits.

### library/core-50/kuran-1995-private-truths.md  (owner: librarian)  [B]

- L47: "Against the strong version, [[shen-2021-self-censorship]] ... That casts doubt on the idea that people under autocracy are widely faking support." A held note now qualifies that inference and cites this book's theory (Appendix E; the Crossref reference list gives the 1997 Harvard edition). Add one sentence and the link.

### applications/marketing/crowd-patterns-in-marketing.md  (owner: analyst)  [B]

- L121, row "A few loud fans or critics set the tone": the backfire cell says "Most measured gaps are small". Carried from card L94. Must follow the card's new scope (pooled list experiments). The move cell may add "ask who the respondent thinks is asking", marked as carried over from a state survey setting. No grade label changes.

### applications/sales/crowd-patterns-in-sales.md  (owner: analyst)  [B]

- L108, row "The room says yes to a senior sponsor": "most measured gaps between public and private views are small". Same carried line, same scope fix. The row's trigger is an asker with power over the answerer, which is the condition under which the held study finds the larger shading; the cell should not read as a general reassurance. Optional move as above, same label. L180 stays.

## Grade rulings

- **Card `preference-falsification`: stays `contested`.** The supporting side gains one independent unit, an observational primary study, and still has no replication, meta-analysis or large preregistered study; the solid rule is not met. Real evidence stands on both sides: the pooled list-experiment base rate, the Russian lists and the nonresponse index against, and an unheld eight-country study on the same survey programme reports a null.
- **Claim `preference-falsification-and-sudden-cascades`: stays `contested`.** Units 6 for, 4 against. The claim's own trigger for `solid` asks for two independent measurements above 10 points, one of them a meta-analysis or large preregistered study, and one prospective case; the new note gives no size in points, is neither type, and says nothing about cascades. Neither trigger for `dead` is met.
- Card and claim agree: both `contested`, both say falsification is measured and its usual size disputed.
- No grade of any other card or claim was put in question. Looked at and left: `spiral-of-silence-model` and claim `spiral-of-silence` (peer opinion climate, not fear of the state), `pluralistic-ignorance`, `threshold-models`, `political-opportunity`.

## New claims (splits)

None. I tested a split. The narrow first half, "stated support for a regime is inflated by fear, more so where rule is more autocratic", would rest on two independent primary studies (jiang-2016, tannenberg-2021) with no replication, meta-analysis or large preregistered study, against a meta-analysis and two other studies on size. It would be `contested`. The second half (hidden preferences end in a sudden cascade) is `contested` on theory, one documented cascade with rival mechanisms and one laboratory test of thresholds. The halves do not differ in grade, so a split adds nothing.

## R6 leads

- synthesis/unified-model.md:62: the card gloss gives only the pooled list-experiment figure and "how many came from repressive states is not verified". Add the held study: in 37 African countries, answers on trust, approval and corruption perceptions were more favourable among people who thought the government ordered the survey, in more autocratic countries only; observational; no size in points. Link `[[tannenberg-2021-autocratic-bias]]`.
- exams/exam-predict-and-forecast.md:142: "The card limits itself: a meta-analysis finds the hidden gap is typically under 10 percentage points." The question is about a regime. Add the card's caveat (the pooled figure is not specific to autocracies) and the held study pointing the other way for more autocratic countries, without a size.
- exams/exam-intervene-ethically.md:88: "most measured gaps are small" follows card L94; add the scope (pooled list experiments).
- mind/playbooks/break-pluralistic-ignorance.md:60: "Per [[preference-falsification]], most measured gaps are small." Same carried line, same scope.
- methods/fieldwork.md:103: bias 3, "The setting shapes the account", has one example (statements to police). The held study is a large-sample example for surveys: who the respondent thinks is asking moved answers on political items where rule is more autocratic. Add it there; the count of four biases stays. L171 (table, "recall, survivors only") may add the perceived asker.
- mind/02-diagnostic-questions.md:51: question 16 may add "who do respondents think is asking?" Low priority.
- mind/03-mechanism-selector.md:124: the trace "Anonymous answers differ from public behaviour" may add "answers differ by who the respondent thinks ordered the survey". Low priority.
- Read and left: synthesis/unified-model.md:26 and :211, mind/04-rival-explanations.md:77, mind/05-forecasting-protocol.md:57, mind/playbooks/break-pluralistic-ignorance.md:42 and :61, exams/exam-explain-physical-and-movements.md:208.

## Checked and not affected

- cases/movements/leipzig-monday-demonstrations-1989.md (L71, L124, L126): the absence line is about private views before the 1989 marches and is bounded by its own search list. The new study covers African surveys and no cascade. "The usual size of the hidden gap is disputed" still matches the card.
- cases/movements/tahrir-square-2011.md (L72, L117): the absence line is bounded by the case's own sources. The new study includes Egypt in Afrobarometer rounds 5 and 6 only (Figure 6), gives no dates for them, and compares answers by sponsor belief; it is not an anonymous against public measure taken before January 2011. Not a source of the case.
- frontier/: no theme file, hypothesis file or `frontier/review.md` line treats survey self-censorship or preference falsification (grep for falsif, kuran, self-cens, shen-2021, blair-2020, frye-2017, jiang-2016: no body hit). frontier/hypothesis-science-trust-fall-is-partisan.md uses cross-country trust items; the study found no interaction on non-political trust items and the hypothesis is about science, so no line changes.
- library/frontier-2020s/blair-2020-sensitivity-bias.md (L42, L44): "One exception to the base rate" names the 2019 Chinese list study. The 2021 study gives no percentage-point gap, so it is not a second counted exception. Optional cross-link only.
- library/bench/frye-2017-putin-popularity.md (L43, L45): about Russian list experiments; no line is false or stale. Optional cross-link only.
- library/frontier-2020s/shen-2025-forced-selective-propaganda.md (L104, L110): the honest-answers limit is the author's own; another country and design.
- library/bench/opp-1993-dissident-groups-networks.md, lohmann-1994-informational-cascades.md, pfaff-2003-exit-voice-dynamics.md, andreoni-2021-social-tipping.md, matthes-2018-spiral-silence-meta.md, granovetter-1978-threshold.md: no line on survey measurement of regime support.
- Cards that link the card without carrying its evidence: political-opportunity (L74, "Direct measures of such hiding are mixed": still true), ellul-total-propaganda (L75), propaganda (L48), normative-conformity (L80), minority-influence-and-conversion (L104), committed-minorities (L127), critical-mass (L93), spiral-of-silence-model, pluralistic-ignorance, threshold-models, informational-cascades, reputational-herding, groupthink, synthetic-consensus, arendt-mass-atomization.
- applications/trading/crowd-patterns-in-markets.md: no row links the card. forecasts/log.csv: no hit.
- ledger/claims/social-media-lowers-protest-coordination-costs.md:70: a DOI with the same journal prefix (another paper). ledger/claims/spiral-of-silence.md: not affected.
- Tools run: `twins.py --slug` for shen-2021, blair-2020, jiang-2016 and the new note; `carryback.py --unit` for the card and the claim at score 3. No candidate beyond the files above.
