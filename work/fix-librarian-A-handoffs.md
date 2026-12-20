# Librarian part A (slugs a to k): handoffs, phase 8 step 2

Date: 2026-12-20. Author: librarian (part A). 69 library notes changed. Each carries one `librarian_fix_p8` record with the pages opened. All 69 are now `status: draft` with `reviewer_agent` cleared.

Only lines that are still wrong, or now stale, are listed. "Optional" marks a line that is true but thinner than the note.

## For the skeptic (ledger)

Countersign: the 69 notes below (two-key rule).

### 1. `ledger/claims/institutional-herding-is-modest.md`: the grade test is now partly met (material)

`frey-2014-measuring-fund-herding` now records the direction of the bias. Source: the authors' working-paper version dated 27 June 2012 (University of Stirling repository, http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf, section 2.2.1, pp. 6-8). The published article was read in abstract only.

- Line 60, last sentence, now stale: "The direction and size of the bias were not read on an opened page, and the correction holds only if the trading model is right."
  Corrected: "Under the authors' model the same-quarter measure reads below the true herding level unless a stock has a very large number of trades in the quarter; the shortfall shrinks as trades rise and grows with true herding (note, Key findings; working-paper version, section 2.2.1, p. 7). The size of the bias in real samples was not read, and the correction holds only if the trading model is right."
- Line 70, now stale: "It does not show, on any page opened, that the bias runs toward zero in the samples behind this claim. So the test is not met on 2026-12-20."
  Corrected: "The working-paper version shows that, under the authors' model, the bias runs toward zero whenever herding is present and trades per stock are not very many. That is a model result. The paper does not re-run the United States samples behind this claim, and the size of the shortfall there is not on any page opened. So the direction is settled under the model and the size is not."
- The grade (contested or dead) is the skeptic's call. The librarian's reading: the note supports "the measure understates herding under one model", not "true herding is large".

### 2. `ledger/claims/retail-attention-herds-predict-poor-returns.md`, line 41

`ardia-2025-revisiting-retail-order-imbalance` now holds the direction of the method gap, from the published abstract (opened through the Semantic Scholar API; Springer blocked the script).

- Now thin: "...the two ways of flagging retail trades disagree..." (the sentence stops at disagreement).
  Add: "In 2016 to 2021 the quote-midpoint method backs the original results more strongly than the original algorithm does, and the authors trace most of the gap to bid-ask spreads, which were wider in that period (note, Key findings; published abstract)."
- The "Not applied" line in `work/fix-skeptic-ledger-handoffs.md` ("No sentence states the direction of the method gap") can now be closed.

### 3. `ledger/claims/anonymity-makes-crowds-antisocial.md`, line 38 (optional)

`huang-2016-anonymity-conformity-meta` was extended from the open full text (https://ijoc.org/index.php/ijoc/article/download/4037/1544). The line is true. It can add: the metric is Pearson r; 23 effects, 2,042 people; 95% interval 0.08 to 0.24 (p. 407).

### 4. Abrams 1990: two notes, one paper

`abrams-1990-knowing-what-to-think` (draft) and `abrams-1990-self-categorization-influence` (verified) describe the same article. Crossref, doi 10.1111/j.2044-8309.1990.tb00892.x: Abrams, Wetherell, Cochrane, Hogg and Turner, British Journal of Social Psychology 29(2), 97-119, June 1990. Both notes describe it correctly. Neither was edited, deleted or renamed.

- `abrams-1990-knowing-what-to-think` is linked from the `turner-1987` note and the cards `uncertainty-identity` and `self-categorization-theory`.
- `abrams-1990-self-categorization-influence` is linked from the `deutsch-1955` note, the claim `conformity-under-ambiguity-and-unanimity` and the cards `normative-conformity` and `informational-conformity`.
- No file cites both today. They must still count as one source. Only the first carries `independence_group: social-identity-crowd-network`. See the orchestrator section.

### 5. `ledger/claims/emotional-contagion-through-feeds.md`, line 38: disagrees with a case (not caused by this pass)

- The claim says: "No effect size for the Kramer experiment was read on an opened page".
- `cases/digital/facebook-emotional-contagion-2014.md` lines 62 and 81 give d = 0.001 with paragraph locators, from the Kramer full text the analyst opened at PubMed Central on 2026-12-13.
- The `kramer-2014` note still says the effect size is not verified. On 2026-12-20 the PubMed Central XML service refused the full text of PMC4066473 to this script, so the note was not extended.
- One of the three files has to move. If the analyst's reading stands, the claim line is stale; the note then needs the figure from whoever can open the page.

## For the theorist (map, frontier, methods)

### 1. `map/6-markets/herding/institutional-herding.md`, line 72

- Now stale: "The direction of the bias was not read."
  Corrected: "Under the authors' model the bias runs downward: the measure understates herding unless trades per stock-quarter are very many ([[frey-2014-measuring-fund-herding]], working-paper version, section 2.2.1). Its size in real samples was not read."
- The sentence before it ("This cuts both ways") then needs trimming: under the model a low reading is a lower bound. The point about comparing asset classes stands.
- The card's `review` block (line 25) says the critique is stated "without claiming a bias direction". That record describes the old text.

### 2. `map/1-foundations-history/modern-turn/deindividuation-and-side.md`

- Line 62, now stale: "The metric is not shown in the abstract."
  Corrected: "The metric is Pearson r (full text, p. 405); the pooled set is 23 effects from 2,042 people, 95% interval 0.08 to 0.24 (p. 407)."
- Line 73, now imprecise: "its abstract reports no test for publication bias".
  Corrected: "its full text runs no test for publication bias and names that as a limit (p. 412)".
- `self-categorization-theory.md` lines 49 and 56 agree with the note. No change needed.

### 3. `map/6-markets/herding/retail-herding.md` lines 69 and 73, `map/6-markets/sentiment/noise-traders.md` line 73 (optional)

True as written. Each can add the direction now in the Ardia note: in 2016 to 2021 the quote-midpoint method supports the original results more strongly, and the gap is traced largely to bid-ask spreads.

### 4. `map/7-media-digital-crowds/polarization/affective-polarization.md`, line 101 (precision)

- "an average drop of 5.4 points on a 101-point scale" leaves the measure unnamed.
  Corrected: "out-party warmth rose by an average of 5.4 points on a 101-point scale (SE 0.4)". Read in the open full text at PubMed Central, PMC12501179, Figure 1. The same wording applies to `frontier/frontier-feeds-and-polarization.md` line 207.

### 5. Thinner than the note, not wrong (optional)

- `map/7-media-digital-crowds/propaganda-agenda-framing/agenda-setting.md` line 50, `methods/computational-social-science.md` lines 43 and 55, `map/4-collective-dynamics/networks/homophily.md` line 47: the Meta 2020 notes now link the published critique and reply ([[bagchi-2024-algorithms-curb-misinformation]], [[freiling-2025-industry-control-reply]], [[thorp-2024-context-matters]]). None of these files names them.
- `methods/networks.md` line 73: [[wan-2025-reach-reinforcement]] is now in the `centola-2010` note as a second model that reproduces the clustered-network result.
- `frontier/review.md` line 750: the line already links [[ballot-2026-chatbots-conspiracy-ai-label]]; `costello-2024` now also links [[meyer-2024-street-epistemologist-chatbot]], which the review does not name.

Every slug in this subsection was checked against its file name.

## For the modeler

Nothing owed. `methods/networks.md` line 73 is listed above as optional.

## For the analyst

Nothing owed. The `dutta-2021` Cards line now names the card, the claim and the case `ira-troll-farm-2016`.

## For the part B librarian (l to z)

1. `lakonishok-1992-institutional-trading` line 56 and `wermers-1999-mutual-fund-herding` line 55 both say "That note does not hold the direction of the bias." Now stale. Corrected: "Under Frey and colleagues' model the measure understates herding unless trades per stock-quarter are very many ([[frey-2014-measuring-fund-herding]]); size not verified."
2. `walasek-2024-loss-aversion-meta` (skeptic item 2): the words "1.07 and not significantly above 1" share a 7-token run with the RePEc abstract of Yechiam and Zeif 2025. The same run was in `kahneman-1979-prospect-theory` and is removed there.
3. `salvi-2025` and `liu-2025` (skeptic item 1): the `shares_authors_with` link is yours.
4. "Cards that depend on it" lines in l to z named by the skeptic (item 6) and analyst: see the class note below before editing verified notes.

## For the orchestrator

1. **Abrams duplicate.** One paper, two notes, both accurate. Options: give both the same `independence_group`, add `shares_authors_with`, or merge by owner decision. Not done here: the brief forbids deleting or renaming, and one of the two is verified.
2. **Demotions.** The 69 edited notes are now draft. Verified cards, claims and cases that cite them will draw W41 warnings until the skeptic re-signs.
3. **"None yet" class.** About 45 notes in a to k end with a Cards line that says no file cites them, while a case, frontier file or claim now does (examples: adelino-2016, cheng-2014, fcic-2011, gregory-2012, hale-2018, cookson-2024, cookson-2026, kirk-2025, koont-2024). Fixed only where a triage list or handoff named the note: dutta-2021, gauthier-2026, ardia-2025, jiang-2024, frey-2014. The rest sit outside the triage lists.
4. **Outside finds held without notes** (owner rule): Yechiam and Zeif 2025 (doi 10.1016/j.joep.2025.102801; facts from the RePEc abstract sit in `kahneman-1979`); the 2012 working-paper version of Frey, Herbst and Walter (inside `frey-2014`).

## Declined, and why

- Cards lines that are topic lists (skeptic item 6: hou-2020, chu-2026, haslam-2014-meta-milgram, hollander-2017, atwood-2022, hobolt-2023, drehmann-2005, hartung-2025, becker-2021, kross-2019, freiling-2025, bagchi-2024, froot-1999, both abrams-1990; analyst: asimovic-2021, asimovic-2023). They name topics or carry a dated citer list. None states something false, and an edit would demote verified notes for a cosmetic gain.
- `kramer-2014` note gap from the twins triage (10% to 90% omission chance; d = 0.02; d = 0.001): the brief puts the twins note-gap lists out of scope. One attempt was made anyway: PubMed Central does not serve PMC4066473 as XML (opened 2026-12-20, front matter only). See skeptic item 5.
- `becker-2019` (theorist-2 item): PubMed Central does not serve the full text of PMC6561169 as XML, so the passage could not be re-opened by script. Not changed.
- `henein-2008`: the thesis PDF returned an HTML page. The unverified year was cut from the note; nothing was added.
- `burger-2009` and `perry-2019` optional items: the proposed sentence is an inference that neither source states.
- `enikolopov-2020` corrigendum figures (optional): not attempted.

## Checks

- Twin finder: `python3 tools/twins.py --slug <slug>` run for 42 notes that gained a later item or new figures (all of L-A, L-B, L-C and the five handoff notes, plus holliday-2025). Every outside line that is still wrong is listed above. Absence lines elsewhere that the scan returned (the unopened Science errata, the unopened X supplementary table, "no note of its own" for Yechiam and Zeif) still match the notes.
- Run check, 7 tokens: each edited body and record compared with every abstract and full text opened in this pass. Only title runs remain.
- `python3 tools/wording_check.py --offline --notes <edited slugs>`: 0 prose hits.
- `python3 tools/build_index.py && python3 tools/validate.py`: 0 errors.

## Notes changed (69)

L-A: anderson-1997, banerjee-1992, kirilenko-2017, kramer-2014, brown-2024, hackenburg-2026, gronlund-2015.

L-B: costello-2024, brand-2020, becker-2017, centola-2007, centola-2010, centola-2018-tipping-points, cohen-cole-2008, fowler-2008, godinho-de-matos-2016, hatfield-1994, henrich-2001, drury-2018, gonzalez-bailon-2023, guess-2023-feed-algorithms, guess-2023-reshares, boehmer-2021, galton-1907, helbing-2007, helbing-2012, baker-2006, bernays-1928, chenoweth-2011, coviello-2014, ferrara-2015, jiang-2024.

L-C: dejong-2009, haidt-2024, baker-2007, kahneman-1979 (same class), plus the three Meta notes above.

Appendix A (link only): goldenberg-2020, goldgar-2007, janis-1982, asch-1956, bail-2021, barber-2022, bikhchandani-1992, bond-1996, brady-2017, centola-2018-how-behavior-spreads, cialdini-2021, freud-1921, granovetter-1978, haslam-2012, haslam-2020, hoffer-1951, kuran-1995, ferguson-2025, hackenburg-2024.

Wording flags: antonakis-2021, barber-2009, henein-2008, helbing-2005, gonzalez-bailon-2021, du-2018, holliday-2025, drumbl-2012, jahani-2023.

Handoff items: ardia-2025, dutta-2021, gauthier-2026, huang-2016, frey-2014.
