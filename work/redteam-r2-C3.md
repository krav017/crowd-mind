# Red-team round 2, part C3

Date: 2026-12-28. Auditor: skeptic. Round: 2. Sample: the seven model cards under the heading "C3 (7)" in `work/redteam-r2-parts.md`, audited from scratch. No repo file was edited. Slugs are written as code spans, not as links.

## Counts

- Units: 7
- Pass: 4
- Minor: 1
- Fail: 2 (firm 0, JC 2)
- Fail rate: 2 of 7 (29%)

## Table

| # | unit | verdict | class | one-line finding |
|---|---|---|---|---|
| 1 | `map/5-judgment-uncertainty/forecasting-mimesis/forecasting-and-calibration.md` | pass | | All 14 notes verified; every number re-read on OpenAlex, Europe PMC, the Katsagounos full text, the Himmelstein PDF and two arXiv HTML pages; ledger labels match; no held study omitted. |
| 2 | `map/5-judgment-uncertainty/heuristics-prospect/affect-heuristic.md` | pass | | Six notes verified; abstracts and the Slovic typescript match; both absence lines (no ledger claim, no meta-analysis held) survive a library and ledger grep. |
| 3 | `map/5-judgment-uncertainty/heuristics-prospect/dual-process-thinking.md` | minor | access wording | L63 says the Kahneman book was "not opened in full"; the note says the book itself was not opened. No fact, number or grade is affected. |
| 4 | `map/5-judgment-uncertainty/heuristics-prospect/loss-aversion-model.md` | pass | | Ten notes verified; all figures match the abstracts; ledger grade history and changelog row match L72; the "no note yet" and "no source here tests that" lines hold. |
| 5 | `map/6-markets/mania-anatomy/minsky-kindleberger-anatomy.md` | fail (JC) | W48 / W49 | L47 says "One research group" claims a price signature of bubbles; the library holds a second group's price-based test (`phillips-2011-explosive-behavior`) with its critique, cited by the sibling claim and case, not by the card. |
| 6 | `map/6-markets/mania-anatomy/narrative-economics.md` | fail (JC) | W50 | L77 uses `cookson-2026-social-media-bank-run` as "talk before trading" evidence without the two held items that qualify it (`kelly-2025-rushing-to-judgment`, `cipriani-2024-tracing-bank-runs`), one of which the Cookson note's own critique section names. |
| 7 | `map/6-markets/retail-era/meme-stocks.md` | pass | | Fifteen notes verified; abstracts, the Lucchini full text, the House report and the social-signal working paper match every Evidence and counter-evidence line; no held critique omitted; no buy or sell instruction. |

## Blocks for failed and minor units

### Unit 3, `dual-process-thinking`: minor (access wording)

- Card L63: "the popular statement. A book, not opened in full."
- Note `library/core-50/kahneman-2011-thinking-fast-slow.md` L28: the Open Library record and a Wikipedia summary were used, and "The book itself was not opened."
- "Not opened in full" reads as a partial reading. Nothing else on the line depends on it, so the meaning of the card is unchanged.
- Correction: "A book. The book itself was not opened; the note rests on the catalogue record and a secondary summary."
- Everything else passed: Evans and Stanovich 2013, Carpenter 2014 (k = 134), Rand 2016 (67 studies, N = 17,647, 17.3%), Bouwmeester 2017 and the Melnikoff abstract were re-fetched and match; `two-systems-fast-and-slow` is contested as the card says; a library grep found no held replication or meta-analysis of the theory as a whole.

### Unit 5, `minsky-kindleberger-anatomy`: fail, JC (W48 / W49)

Evidence.

- Card L47 (Boundary conditions): "The model gives no timing rule. One research group, outside this tradition, claims that bubbles leave a price signature before they crash (`sornette-2003-stock-markets-crash`). Two outside tests give it partial support at best."
- The library holds a second, unrelated group making a price-based detection claim: `library/bench/phillips-2011-explosive-behavior.md` (Phillips, Wu and Yu 2011, verified, status verified). Abstract re-opened at `https://api.openalex.org/works/doi:10.1111/j.1468-2354.2010.00625.x`: a recursive right-sided unit-root test that date-stamps the start and collapse of explosive prices, and dates the start of Nasdaq exuberance to mid-1995. The note (L48) calls it an econometric alternative to the log-periodic method of the Sornette note, and logs a held critique (L49): Harvey, Leybourne, Sollis and Taylor 2016, doi 10.1016/j.jempfin.2015.09.002, the test rejects too often when volatility shifts.
- Siblings already carry it: `ledger/claims/bubbles-are-identifiable-in-advance.md` lists it under `supporting` (L6, L27), and `cases/markets/dot-com-bubble-2000.md` cites it (L54, L125). The card links that claim and is behind both.
- Why JC and not firm: "One research group" is an introduction, not an explicit "only one", and the Phillips dating was done after the event, so the card's conclusion (no timing rule) stands. On a strict reading the count is wrong and a held method and its held critique are missing from the one paragraph on dating.

Two smaller points in the same card, same class, reported with it:

- L47 "Two outside tests": the Sornette note (L46) logs a third critical item, Laloux and colleagues 1999 (doi 10.1209/epl/i1999-00122-9, not read by the librarian, no note). An outside find, not a fail.
- L72 (Real example): "Prices did rise and crash", with Goldgar and Garber only. The library holds `thompson-2007-tulipmania-artifact` (verified; thesis: the quoted peak prices were option exercise prices, so no bubble), cited by `tulip-mania-as-economic-catastrophe` and `cases/markets/tulip-mania-1637.md`, not by the card.

Exact correction.

- L47: replace "One research group, outside this tradition, claims that bubbles leave a price signature before they crash (Sornette)." with: "Two research groups, outside this tradition, claim that bubbles leave a signature in prices. One fits a log-periodic pattern before crashes (`sornette-2003-stock-markets-crash`). The other runs a recursive test for explosive prices; it dated the start of explosive Nasdaq prices to mid-1995, after the event, and its abstract gives no false-alarm rate (`phillips-2011-explosive-behavior`). A later paper shows that this test can signal a bubble that is not there when volatility shifts (same note, Replication and critique)." Keep the two Sornette tests as they are. Add `phillips-2011-explosive-behavior` to `sources`.
- L72: after "Prices did rise and crash." add: "One economist disputes even that: on his reading the peak prices were option exercise prices that nobody had to pay (`thompson-2007-tulipmania-artifact`)." Add the slug to `sources`.

Everything else in the card passed: Schularick and Taylor 2012, Greenwood and colleagues 2022 (40% against about 7%), Goetzmann 2015 and Goetzmann, Manninen and Tyler 2026, Greenwood, Shleifer and You, Bree and Joseph (7 of 11), Chang and Feigenbaum, French 2006 and Goldgar were re-fetched and match; the two ledger labels (contested, dead) are right; wording check 0 hits.

### Unit 6, `narrative-economics`: fail, JC (W50)

Evidence.

- Card L77 (Evidence): "Talk before trading: ... heavy Twitter attention to a bank preceded losses in its share price in the March 2023 runs (`cookson-2026-social-media-bank-run`). Both are correlational." The card names neither `kelly-2025-rushing-to-judgment` nor `cipriani-2024-tracing-bank-runs` (grep count 0).
- The Cookson line itself is right. Abstract re-opened at `https://ideas.repec.org/a/eee/jfinec/v176y2026ics0304405x25002260.html`: high Twitter attention over the past four hours predicts stock losses; banks with high prior exposure lost 4.3 percentage points more.
- Held item 1: `library/frontier-2020s/cookson-2026-social-media-bank-run.md`, Replication and critique: `cipriani-2024-tracing-bank-runs` finds that large institutional depositors drove the runs, "which limits a story of a retail crowd stampeding online". The Cipriani note adds that the paper has no social-media data and that lagged stock returns predict outflows, not the reverse.
- Held item 2: `library/frontier-2020s/kelly-2025-rushing-to-judgment.md` (critique, verified). PDF re-opened at `https://www.chicagofed.org/-/media/publications/working-papers/2025/wp2025-04.pdf` (linked from the working-paper page): printed p. 28 says corporate treasurers do not depend on Twitter for financial news; printed p. 29 restates the Cookson results (4.3% more stock loss; an extra 2.1% outflow of uninsured deposits per standard deviation of the combined measure) and calls the outflow relatively minor against the crisis; printed p. 30 quotes press reports that warnings ran on private channels well before they reached Twitter. The note says the authors read Twitter as trailing the run, and that this rests on press reports, not a lead-lag test.
- Siblings carry both items: `frontier/hypothesis-run-chatter-follows-large-exits.md` and `cases/markets/silicon-valley-bank-run-2023.md`. `tools/carryback.py --unit narrative-economics --min-score 3` lists `kelly-2025-rushing-to-judgment` as answering the Cookson note (score 4).
- Why JC and not firm: the two items concern deposit flows and the order of warnings, the Cookson result concerns hourly share prices, so nothing held contradicts the card's sentence. The card also says "correlational" and does not count the line toward the grade. On a strict reading an Evidence bullet headed "Talk before trading" leaves out the library's two held qualifications of its only bank-run item.

Exact correction.

- L77, after "Both are correlational." add: "For the bank runs the library holds two qualifications. Payments data show that large institutional depositors drove the March 2023 runs, and that study has no social-media data (`cipriani-2024-tracing-bank-runs`). A later critique calls the Twitter effects real but small against the crisis and, from press reports and no lead-lag test, reads Twitter as trailing the run (`kelly-2025-rushing-to-judgment`, pp. 28-30)." Add both slugs to `sources`.

Other observations on the same card, not counted separately:

- L85 cites the epidemic fit of `cinelli-2020-covid-infodemic`. The held conceptual critique of that picture, `simon-2021-autopsy-of-a-metaphor` (people select what they share, unlike hosts of a pathogen), is not cited. It supports the card's own counter-evidence, so its absence does not mislead.
- L76: the Tetlock note logs an independent extension, Garcia 2013 (doi 10.1111/jofi.12027, no note). The card makes no replication statement about Tetlock, so this is an outside find only.

Everything else passed: Andre 2026 (Crossref abstract; the working-paper line on news media confirmed in the SSRN record 10.2139/ssrn.4506321 on Crossref), Bybee 2023, Roos and Reccius, Tetlock 2007, Goel 2016, Cinelli 2020, Drolsbach 2023 (36.62%), Juul 2021, Desiderio 2025 and the 2017 address were re-fetched and match. The three ledger labels are contested, as the card says. The absence lines at L63 and L79 held against a library grep (inflation expectations, epidemic model, peer effect, word of mouth, social transmission, narrative): no held note tests contagion of an economic story or its effect on prices. Wording check 0 hits.

## Not re-opened

- Brier 1950 (unit 1): the publisher page at journals.ametsoc.org returned 403. The card itself says the 1950 text was not opened.
- SEC staff report 2021 (unit 7): the PDF at sec.gov returned 403. The figures "under 10,000" and "nearly 900,000" accounts and "small share" of buying were checked against the note only.
- Melnikoff and Bargh 2018 full text (unit 3): paywalled. "Unintentional yet controllable" and "separate dimensions" are in the note but not in the PubMed abstract. The four published comments were not opened either; the card says so.
- Barber and colleagues 2022 full text, Cookson and colleagues 2026 full text, Jin and colleagues 2026 full text: abstracts only (Crossref, IDEAS).
- Books: Kahneman 2011, Shiller 2015, Shiller 2019, Aliber and Kindleberger 2023, Minsky 1986, Garber 2000, Sornette 2003. Records only; the cards say where the book text was not opened.
- Harvey and colleagues 2016: no abstract on OpenAlex; read only through the Phillips note.

## Outside finds (no note; never a fail)

- Garcia 2013, Journal of Finance, doi 10.1111/jofi.12027: news tone predicts returns mainly in recessions; independent extension of Tetlock 2007 (unit 6).
- Hasso, Mueller, Pelster and Warkulat, "Who participated in the GameStop frenzy? Evidence from brokerage accounts", Finance Research Letters, doi 10.1016/j.frl.2021.102140: record confirmed on OpenAlex, no abstract there. It would answer the card's "posts are not trades" limit (unit 7).
- Venkatesan 2026, SSRN doi 10.2139/ssrn.6921699 (logged in the Barber 2022 note) (unit 7).
- Kvarven, Stromland and Wollbrant 2020, doi 10.1007/s40881-020-00084-3: meta-analysis of intuition and cooperation (unit 3).
- Sultan and colleagues 2022, doi 10.1038/s41598-022-26209-8: time pressure and discernment of misinformation; bears on the card's line about slowing people down (unit 3).
- De Neys 2023, doi 10.1017/S0140525X2200142X (the card already says it has no note) (unit 3).
- Yechiam and Zeif 2025 and Bleichrodt and L'Haridon 2023 (the card already says "no note yet"; both abstracts re-opened and match the card) (unit 4).
- Kirby, Francis and O'Flaherty 2013, doi 10.1177/0022427813494843 (logged in the football notes) (unit 4).
- Laloux, Potters, Cont, Aguilar and Bouchaud 1999, doi 10.1209/epl/i1999-00122-9 (logged in the Sornette note, unread) (unit 5).
- Harvey, Leybourne, Sollis and Taylor 2016, doi 10.1016/j.jempfin.2015.09.002 (logged in the Phillips note) (unit 5).

## Note for the orchestrator (outside this part)

- `python3 tools/validate.py` reports one error today that is not in my units: a broken link in `work/redteam-r2-L3.md`. I did not touch it.
- `library/core-50/aliber-2023-manias-panics-crashes.md` L37 says Garber's text and abstract were not opened, "so its argument is not summarised here", while the note `garber-2000-famous-first-bubbles` is held and summarises it. The Aliber note is in another part of the sample, not in C3.
