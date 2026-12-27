# O3 impact: bubbles

Skeptic, read-only, 2026-12-27. One new note: `library/frontier-2020s/goetzmann-2026-bubbles-booms-crashes.md` (verified, signed `skeptic_o3`, verdict minor).

## Notes

What the note holds, checked again today against the abstract at `https://api.openalex.org/works/doi:10.3386/w34903` (opened by me; the text matches the note sentence by sentence) and the record at `https://api.crossref.org/works/10.3386/w34903` (report, NBER, issued 2026-02, three authors, `relation` empty). `https://www.nber.org/papers/w34903` returned 403 to me as well.

- **Record.** Goetzmann, Manninen and Tyler, NBER Working Paper 34903, February 2026. Not peer reviewed. Abstract only; full text not opened.
- **Design.** A historical count of booms, crashes and bubbles in United States shares, 1792 to 2024, on the whole market and on industry portfolios.
- **Definition.** A bubble is a large boom followed by a crash that takes back what the boom added.
- **Findings, all from the abstract.** (1) Bubbles so defined are "extremely rare". (2) The industry analysis of [[greenwood-2019-bubbles-for-fama]] is carried forward to 2024, and its findings are repeated out of sample on Cowles Commission industry data, 1871 to 1938. The abstract does not say which findings. (3) Booms do not reliably predict crashes. (4) Booms do predict higher later volatility: large rises and large falls both become more likely.
- **Hedges the owners must keep.** No count, threshold, window, probability or effect size was read. The abstract does not say whether findings 3 and 4 come from the market data, the industry data or both. It does not say how finding 2 fits with finding 3. The extension to 2024 adds years to the 2019 paper's own window, so only the 1871 to 1938 part is presented as new data.
- **Independence.** `shares_authors_with: [goetzmann-2015-bubble-investing]`: same first author, same question, so one unit with the 2015 note. No author in common with greenwood-2019 or greenwood-2022.
- **Type.** `primary-study`. It is not a `replication` for grading: the abstract does not name the repeated findings.

Unit counts, run with `independence_units` from `tools/validate.py` (script in the scratchpad, not in the repo):

| file | list | units now | units with the 2026 note |
|---|---|---|---|
| claim bubbles-are-identifiable-in-advance | supporting | 7 | 7 |
| claim bubbles-are-identifiable-in-advance | opposing | 6 | 6 (same unit as goetzmann-2015) |
| card minsky-kindleberger-anatomy | sources | 14 | 14 |
| card collective-euphoria | sources | 16 | 16 |
| card crypto-cycles | sources | 14 | 14 |
| card market-reflexivity | sources | 10 | 11 (this card does not cite goetzmann-2015) |

Rule for every owner: the paper is cited with **both halves** of its abstract, or not at all. A sentence that gives only "booms do not reliably predict crashes", or only "the 2019 findings were repeated", is a half result and fails. The phrase to use for its weight: it is neither a confirmation nor a refutation of the 2019 crash-probability finding, because the abstract does not say which findings were repeated.

The two librarian leads:

1. `collective-euphoria.md:73` gives half the abstract. **Confirmed.** See the card below.
2. Three library notes say the abstract was opened "on the NBER page". **Unconfirmed, not refuted.** The NBER page returned 403 to the librarian today, to the `skeptic_twin_r2` checks in two of the three files, to the `skeptic_o3` check and to me. No content rests on it: the same abstract text is on OpenAlex, on the SSRN Crossref record and on EconPapers. Rule 1 asks for the URL actually opened. The fix is mechanical and comes free with the link: each of the three lines is replaced by a link to the new note, which names the pages that did open, and the words "on the NBER page" go. See the three library notes below.

## Affected files

Line numbers are today's. Owners match by text.

### ledger/claims/bubbles-are-identifiable-in-advance.md  (owner: skeptic; second key: librarian)

- L7 `opposing`: add `goetzmann-2026-bubbles-booms-crashes`. Reason: its two stated conclusions (bubbles extremely rare; booms no dependable sign of a crash) are on the opposing side, and the ledger files a mixed source by its conclusion and states the concession in the body (precedent in this claim: bree-2013 in `opposing` though it grants the 2008 fit; greenwood-2019 in `supporting` though it concedes the return result). Opposing stays 6 units. It does **not** go in `supporting`.
- L33 (goetzmann-2015 bullet): now says the 2015 count only. The note says the same first author repeated the reading on United States data, 1792 to 2024, with a stated definition of a bubble. Must say: a second count by the same first author, one unit with the first, abstract only, [[goetzmann-2026-bubbles-booms-crashes]]; bubbles (a boom plus a crash that takes the gains back) extremely rare; no number read.
- L41: now says "No source note yet ... recorded in the greenwood-2019 and goetzmann-2015 notes ... Opened at https://api.openalex.org/...". False since today. Must become a linked paragraph or bullet on [[goetzmann-2026-bubbles-booms-crashes]] that keeps every fact already there (extension through 2024; re-run on 1871 to 1938 data; booms no reliable predictor of crashes; higher volatility; the same abstract says the 2019 findings were repeated; which findings not stated; full text not read; same first author as the 2015 paper) and adds three things from the note: the definition of a bubble, "both large rises and large falls become more likely", and that it is a working paper, not peer reviewed. Keep the sentence that it is neither a confirmation nor a refutation of the crash-probability result. Drop the bare URL; the note carries it.
- L43 ("Why not solid"): "The one outside test of the crash-probability result" is right and stays. Add the link. The reason stands: no supporting source is a replication, a meta-analysis or a large preregistered study, and this paper cannot be counted as a replication for the supporting side.
- L49 ("Down to dead"): now says "the full text of the 2026 paper, read and noted". The paper is now noted, from the abstract. Must say: the full text of [[goetzmann-2026-bubbles-booms-crashes]] read and the note updated from it, plus a second independent test. The last sentence (the abstract alone cannot count) stays.
- L14, L15 records: leave as history. Add a new record for this change.
- `grade_history`: add `{date: 2026-12-27, grade: contested, reason: "re-checked after the goetzmann-2026 note was added: same unit as goetzmann-2015, abstract only, claims both a repeat of the 2019 findings and no reliable crash prediction"}` (precedent: algorithms-drive-polarization).
- `status`: the body changes, so the librarian signs again.

### map/6-markets/mania-anatomy/minsky-kindleberger-anatomy.md  (owner: theorist)

- L7 `sources`: add `goetzmann-2026-bubbles-booms-crashes`.
- L60: now says "A 2026 working paper recorded in that note (Goetzmann, Manninen and Tyler, no source note yet; abstract opened 2026-12-27) says it repeats those findings on older data, yet it concludes ...". "No source note yet" is false. Must link [[goetzmann-2026-bubbles-booms-crashes]], drop "recorded in that note" and "no source note yet", and say that the abstract does not name which findings were repeated ("those findings" now reads as both the return result and the crash result; the abstract supports neither reading over the other). Keep: older data (1871 to 1938), booms no reliable predictor, higher volatility in both directions, abstract only, the question is open.
- L59 (goetzmann-2015 bullet): thinner than the library. May add: the same first author's United States count, 1792 to 2024, finds bubbles extremely rare, with a bubble defined as a boom followed by a crash that takes the gains back; same unit, abstract only, no number read.
- L46 ("most price booms do not crash"): stays true. It now rests on two counts by one first author (national markets; United States market and industries). A link here is optional; if added, say "one unit".
- L73 and L87 (base rate first): stay. Optional, from the note: after a boom the spread of outcomes widens both ways, and the boom alone does not say which. Probabilities only.
- Grade: stays contested. See rulings.

### map/6-markets/mania-anatomy/market-reflexivity.md  (owner: theorist)

- L7 `sources`: add `goetzmann-2026-bubbles-booms-crashes`.
- L62: now says "A 2026 working paper logged in that note (abstract opened 2026-12-27) says it repeats those findings on older data, yet it concludes that booms do not reliably predict crashes, only higher volatility." Names the paper without a link. Must link the note, drop "logged in that note", and add that the abstract does not say which findings were repeated. "The question is open" stays.
- Grade: stays contested. The new note sits under Best counter-evidence and does not test the loop.

### map/3-emotion-identity/collective-emotion/collective-euphoria.md  (owner: theorist)

- L7 `sources`: add `goetzmann-2026-bubbles-booms-crashes`.
- L51: now says "The source note records a 2026 working paper by another team, read in abstract only and without a note of its own." False since today. Must link [[goetzmann-2026-bubbles-booms-crashes]] and drop "The source note records" and "without a note of its own". Both halves are already there and stay. "It is counted neither way here" must be scoped: neither a confirmation nor a refutation of the 2019 crash-probability finding. "An earlier count by the first author of that paper" stays right.
- L73 (**librarian lead 1, confirmed**): now says "The 2026 working paper in that note says booms point to higher volatility and are no reliable sign of a crash." That is half the abstract; L51 of the same card has both halves. Must give both: the same paper says it repeated the 2019 industry findings on 1871 to 1938 data, without saying which, and that booms are no reliable sign of a crash but of higher volatility. Link the note. Same defect class as the half results fixed in application row t01-r01 on 2026-12-27.
- L53 absence line (no held study measures shared joy and then behaviour): still holds. The new note measures prices, not joy. The dated search needs no new term.
- Grade: stays hypothesis.

### map/6-markets/retail-era/crypto-cycles.md  (owner: theorist)

- L7 `sources`: add `goetzmann-2026-bubbles-booms-crashes`.
- L71: now says "A 2026 working paper logged in that note, read in abstract only, says two things ...". Names the paper without a link. Must link the note and drop "logged in that note". Both halves are there. Scope "It is counted neither way here" as above. "Neither is a crypto study" must cover the 2026 paper too (United States shares): "None of the three is a crypto study".
- Grade: stays contested.

### cases/markets/wall-street-crash-1929.md  (owner: analyst)

- L8 `sources`: add `goetzmann-2026-bubbles-booms-crashes`.
- L106 (rival 4): now says "A 2026 paper by Goetzmann and others, recorded in both notes, says it repeated findings of that paper on 1871 to 1938 data, without saying which, and also that booms do not reliably predict crashes; it was read in abstract only." Names the paper without a link or a located citation. Must cite `([[goetzmann-2026-bubbles-booms-crashes]], abstract)` and drop "recorded in both notes". May add from the note: United States data 1792 to 2024, bubbles (boom plus a crash that takes the gains back) extremely rare, higher volatility after a boom. Must **not** say whether the paper counts 1929 as a bubble: the abstract names no episode.
- L64, L68, L90, L120 (the four wide `searched:` lists): each lists `[[goetzmann-2015-bubble-investing]], abstract`. Once the 2026 note is in `sources` it must join all four as `[[goetzmann-2026-bubbles-booms-crashes]], abstract` (procedure 2, rule 9). I read the abstract today: it gives no trading volume, no session, no brokers' loans, no margin calls, no trigger, no seller, no seller motive and no 1929 forecast. The four absence claims hold with it added. The narrow lists at L73, L79, L81, L83 and L103 are about the essay and the two 1929 papers and need no change.
- L129 (lesson 5) and L140 (`## Sources`): add the note next to goetzmann-2015: a United States count, 1792 to 2024, same first author, abstract only.
- `procedure: 2` case: the change adds one located citation and four list entries. The second key checks those five places.
- Side finding, same lines, not caused by the new note: `greenwood-2019-bubbles-for-fama` is in `sources` and its sample starts in 1926, but it is in none of the four wide lists, while goetzmann-2015 is. The analyst adds `[[greenwood-2019-bubbles-for-fama]], abstract` in the same edit (its abstract, as the held note records it, gives none of the listed facts), or the second key will meet it.

### cases/markets/dot-com-bubble-2000.md  (owner: analyst)

- L8 `sources`: add `goetzmann-2026-bubbles-booms-crashes`.
- L119: now says "Its library note records a 2026 working paper, read in abstract, that says two things: ... How the two fit together is not stated there." Names the paper without a link. Must cite `([[goetzmann-2026-bubbles-booms-crashes]], abstract)` and drop "Its library note records". Both halves are there and stay. "That study was published later" must cover both papers: neither was available in 2000.
- L66 (wide `searched:` list): add `[[goetzmann-2026-bubbles-booms-crashes]], abstract`. The abstract gives no Nasdaq level or day, no size of fall, no offering counts, no first-day returns, no failures, no margin debt and nothing on analyst research. The absence claim holds.
- L124 (trigger) names "the sources searched" with its own short list. No change.
- `## Sources` (L144 region): add a line for the note: booms, crashes and volatility in United States shares, 1792 to 2024; abstract only.

### applications/trading/crowd-patterns-in-markets.md  (owner: analyst)

- L78, row t01-r01: now says "That note also records a 2026 working paper, read by abstract, which says it repeats those findings, yet calls booms no reliable sign of a crash, only of higher volatility." Names the paper without a link. Must link [[goetzmann-2026-bubbles-booms-crashes]] and add that the abstract does not say which findings. May add the note's forecasting point in the "how it fails" column: after a boom a large fall and a further large rise both become more likely, and the boom alone does not say which. Rule 7: a statement about probabilities, no buy or sell wording.
- L149: stays. The claim keeps its grade and its one-line summary.
- Grade labels in the row stay (both contested).

### library/bench/greenwood-2019-bubbles-for-fama.md  (owner: librarian)

- L50 (**librarian lead 2**): now says "abstract opened at https://api.openalex.org/works/doi:10.3386/w34903 and on the NBER page on 2026-12-27" and ends "and it has no note here". The last clause is false since today. Must become a link to [[goetzmann-2026-bubbles-booms-crashes]]; the inline record, the URL and "on the NBER page" go, because the note names the pages that opened and says the NBER page returned 403. Keep the two-part summary and the "neither a confirmation nor a refutation" sentence.
- L49: "One outside team has tested the industry analysis on new data; see the next line." Stays.
- No frontmatter change. The two notes share no author.

### library/bench/goetzmann-2015-bubble-investing.md  (owner: librarian)

- L49 (**librarian lead 2**): now says "abstract opened at https://api.openalex.org/works/doi:10.3386/w34903, and again with the NBER page on 2026-12-27". Must become a link to [[goetzmann-2026-bubbles-booms-crashes]]; inline record and "with the NBER page" go. Keep: bubbles extremely rare on United States data 1792 to 2024, booms no reliable predictor, the repeat of the 2019 industry findings on 1871 to 1938 data, which findings not stated, same first author so not independent. May add the definition and the volatility finding.
- Frontmatter: `shares_authors_with` is set on the 2026 note and is read in both directions; nothing to add here.

### library/frontier-2020s/greenwood-2022-predictable-financial-crises.md  (owner: librarian)

- L52 (**librarian lead 2**): now says "Their abstract (opened at https://api.openalex.org/works/doi:10.3386/w34903 and on the NBER page on 2026-12-27) says two things". Must become a link to [[goetzmann-2026-bubbles-booms-crashes]]; inline record and "on the NBER page" go. "Both bear on equity run-ups, not on the credit result here" and "No independent out-of-sample test of this paper was opened" stay true: the 2026 abstract covers share booms and industry portfolios, not credit.

### library/bench/fama-2014-two-pillars.md  (owner: librarian)

- L47 to L50 (Replication and critique): thinner than the library. It names greenwood-2019 as the test of Fama's claim ("rejects the claim that crashes are unpredictable") and stops there. The new note says it bears on this lecture. Must add one line: [[goetzmann-2026-bubbles-booms-crashes]], a working paper read in abstract, says it repeated the 2019 industry findings on 1871 to 1938 data without saying which, and concludes that booms do not reliably predict crashes, only higher volatility; so the outside test of the rejection is open. Cards that cite this note are read against this section (carry-back rule, DECISIONS 2026-12-27).

### library/frontier-2020s/goetzmann-2026-bubbles-booms-crashes.md  (owner: librarian; last, after the files above are changed)

- L67 ("three notes name it, all as an outside find"), L73 ("without a link of its own (the first and third say outright that it has no note)"), L78 ("None yet") and L80 ("Files that name the study without a link to this note") go stale the moment the owners link it. Must be replaced by the generated list of citing files, dated (DECISIONS 2026-12-27, "Cards that depend on it"). L72 (claim lead: "No regrade follows from this note") agrees with the ruling below and stays.

## Grade rulings

No grade moves. Five grades examined.

| file | grade | ruling | reason |
|---|---|---|---|
| ledger/claims/bubbles-are-identifiable-in-advance | contested | stays | Up: the claim's own trigger asks for a rule fixed in advance, with a false-alarm rate, replicated by a second team; the new paper is a working paper read in abstract, typed `primary-study`, and does not say which 2019 findings it repeated, so the supporting side still has no replication, meta-analysis or large preregistered study. Down: the trigger asks for the full text read plus a second independent test, both finding no rise in crash probability; neither exists, and the paper adds no unit to the opposing side (6 before, 6 after). |
| map/6-markets/mania-anatomy/minsky-kindleberger-anatomy | contested | stays | The grade rests on two credit panels and case histories; the new note adds no unit (14 before, 14 after) and tests no stage. It strengthens the boundary line that most booms do not crash, from the same first author. |
| map/6-markets/mania-anatomy/market-reflexivity | contested | stays | The note enters only under Best counter-evidence, on Fama's question; it does not test the price-to-fundamentals loop. The card's own reason (one laboratory group, models, one field episode) is untouched. |
| map/6-markets/retail-era/crypto-cycles | contested | stays | The paper is on United States shares, not crypto. No unit added (14 before, 14 after). |
| map/3-emotion-identity/collective-emotion/collective-euphoria | hypothesis | stays | The paper measures prices, not shared joy; the card's absence line and proposed test stand. No unit added (16 before, 16 after). |

Card and claim do not contradict each other after the changes, on one condition: the cards' "counted neither way" is scoped to the 2019 crash-probability finding, while the claim files the paper under `opposing` by its stated conclusions. Both say the same thing about weight: no new unit, abstract only, both halves stated.

## New claims (splits)

None.

Two splits were considered and rejected:

- **Raised risk against a callable date.** The claim's body already separates them ("Raised risk can be flagged. No held source shows that the date of the burst can be called"). The new note does not move either half, so the halves do not "now" deserve different grades because of it. No split under this brief.
- **"A stock-market boom predicts higher later volatility."** One working paper, abstract only, no number read, no second team. It would enter as `contested` on a single unread study and add nothing the parent claim does not say. Not opened as a claim. It becomes a candidate if the full text is read and a second team reports the same.

## R6 leads

- `synthesis/unified-model.md:147`: the parenthesis gives the 2019 industry result ("a sharp run-up did go with a substantially higher crash chance") with no word on the outside test. With the note held this is a half result. Add [[goetzmann-2026-bubbles-booms-crashes]]: abstract only, says it repeated the 2019 findings on 1871 to 1938 data without saying which, and that booms do not reliably predict crashes, only higher volatility in both directions.
- `synthesis/unified-model.md:204`: "Most national-market booms do not crash". Now two counts by one first author: national markets (2015) and United States market and industries, 1792 to 2024 (2026, abstract only, bubbles "extremely rare" under a stated definition). One unit; say so if linked.
- `synthesis/unified-model.md:210`: no change; the claim stays contested. Listed so R6 does not re-open it.
- `mind/07-failure-modes.md:44`: "The count behind that line is of national markets" goes stale once the card links the United States count. "a result that is itself disputed" can now cite [[goetzmann-2026-bubbles-booms-crashes]] directly, with both halves (this answers the open lead at `work/r6-leads.md:106`: the dispute no longer rests on an unheld paper, but the paper is still abstract only and claims both results).
- `mind/playbooks/detect-a-late-stage-mania.md:51`: same two points as mode 3. Also from the note for step 1: after a boom the spread of outcomes widens both ways, so the base-rate step states a chance for a large fall and a chance for a further large rise. Probabilities only.
- `mind/playbooks/detect-a-late-stage-mania.md:81`: "the claim file records that the result is disputed" can link the note. "its sample includes the episode" stays true of the 2019 paper; the 1871 to 1938 test excludes 1998 to 2000, but the abstract does not say which findings held there, so the worked example must not treat the objection as answered.
- `mind/playbooks/detect-a-late-stage-mania.md:57`: no change (issuance, volatility and turnover are from the 2019 paper; the claim keeps its grade).
- `exams/exam-predict-and-forecast.md:151` (Q51 model answer): the base-rate sentence gives the 2015 count and the 2019 result. Add that the one outside test of the 2019 result is unresolved ([[goetzmann-2026-bubbles-booms-crashes]], abstract only, both halves). "The classes disagree, so start between them" and the 20% to 45% range stand.
- `mind/05-forecasting-protocol.md:59`: no change; grade labels hold.

## Checked and not affected

Opened and read at the lines that bear on the topic; no statement is false, stale, thinner than the library or names the paper.

- `cases/markets/us-housing-bubble-2008.md` (L116 to L123, L144, L148): house prices and credit; cites greenwood-2022 and fama-2014, never the 2026 paper. The 2026 abstract covers shares only. The timing absence line (L123) holds.
- `cases/markets/bitcoin-bubble-2017.md`, `crypto-cycle-2021.md`, `south-sea-bubble-1720.md`, `tulip-mania-1637.md`: each only links the claim with its grade, which stays. `gamestop-2021.md`, `flash-crash-2010.md`, `silicon-valley-bank-run-2023.md`: no boom base rate stated.
- Cards `narrative-economics`, `meme-stocks`, `reflexivity`, `noise-traders`, `positioning-and-crowding`, `sentiment-measures`, `limits-to-arbitrage`, `forced-selling`, `liquidity-cascades`: link the claim by grade or cite fama-2014 on other points; none states a crash base rate after booms.
- `frontier/` (all theme files, all hypothesis files, `review.md`): no file cites greenwood-2019, greenwood-2022 or goetzmann-2015 or states a boom base rate (grep for the authors, the DOI, booms, run-up, doubling, crash probability). No frontier file is affected.
- `applications/marketing/`, `applications/sales/`: no link to the four cards' boom lines or to the claim.
- `methods/`, `forecasts/`: no mention.
- Library notes `delong-1990-positive-feedback-trading` (L40: restates the 2019 finding to say it does not test who trades; the dispute is not needed there), `minsky-1986-stabilizing-unstable-economy`, `schularick-2012-credit-booms-gone-bust`, `gorton-2020-good-booms-bad-booms` (credit results only), `aliber-2023-manias-panics-crashes`, `mackay-1841-delusions`.
- `mind/07-failure-modes.md` L9 and `mind/playbooks/detect-a-late-stage-mania.md` L9: frontmatter review records that name the paper; history, not changed.
- Generated files (`INDEX.md`, `library/BIBLIOGRAPHY.md`, `ledger/LEDGER.md`, `cases/CASES.md`): the orchestrator rebuilds them.
- `ledger/changelog.md`: no row. No grade changed.

Not verified by me: the full text of the 2026 paper (NBER 403; SSRN not tried again, the note records a 403). Nothing above rests on it.
