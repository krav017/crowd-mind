---
id: institutional-herding
type: model-card
title: Institutional herding
branch: 6
grade: contested
sources: [lakonishok-1992-institutional-trading, wermers-1999-mutual-fund-herding, sias-2004-institutional-herding, choi-2009-industry-herding, dasgupta-2011-trade-persistence, cai-2019-bond-herding, frey-2014-measuring-fund-herding, scharfstein-1990-herd-behavior-investment, cipriani-2009-herding-professionals, griffin-2011-tech-bubble, drehmann-2005-herding-contrarian-internet, bikhchandani-2000-herd-behavior-financial-markets, coval-2007-asset-fire-sales, wardlaw-2020-flow-pressure]
related: [reputational-herding, informational-cascades, retail-herding, analyst-herding, positioning-and-crowding, forced-selling, liquidity-cascades, limits-to-arbitrage, payoff-biased-learning]
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-27
carryback_p8: {date: 2026-12-27, added: [griffin-2011-tech-bubble, drehmann-2005-herding-contrarian-internet, bikhchandani-2000-herd-behavior-financial-markets, coval-2007-asset-fire-sales, wardlaw-2020-flow-pressure], thin_lines_changed: 2}
skeptic_recheck_4_p8: {date: 2026-12-26, checked: "git diff 944ad4b: one bullet changed, Best counter-evidence, the Frey bullet, limits. The working paper was fetched today from the URL in the frey-2014-measuring-fund-herding note (http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf, 200, 431,306 bytes, 36 pages) and the three footnotes were read. Footnote 5, p. 4: Bellando (2010) is called a complementary analysis that compares the old and the new measure in a slightly different theoretical model. Footnote 8, p. 7, on the appendix A analysis of the bias: she is said to confirm the authors' results with a slightly different approach. Footnote 25, which starts on p. 16 and ends at the foot of p. 17: she is said to argue that the new measure is biased in her more general model; the authors answer that the difference comes from another definition of herding and that her numerical results confirm their measure captures the variance of buy probabilities her model implies. Each card sentence matches its footnote and page. Reference list: Bellando, R. (2010), a working paper. DOI 10.2139/ssrn.1622700 opened at OpenAlex and Crossref (200): same title, one author, 2010. Library grep for Bellando: no note; the name sits only in this card and in the ledger claim institutional-herding-is-modest. The note does not hold the three footnotes yet (librarian request open); the card states them from the pages, with locators. Grade contested, unchanged. validate.py: no grade-label warning. wording_check --offline --cross: 0 prose hits. Own 7-word run check of the new sentences against the working paper text: no shared run.", verdict: minor, fixes: ["Wording only, a narrowing, no substance added: 'is unread and has no note here' now reads 'has no note here and its full text is unread'. The ledger claim institutional-herding-is-modest (verified) records that her abstract was read at Crossref and HAL on 2026-12-26; the Crossref record, re-opened today, carries that abstract. So 'unread' was wider than the repository's record. The card still takes nothing from her abstract. If a second key is wanted under W34, this is the one clause."]}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: the grade paragraph and the Frey bullet changed, one source added. Frey bullet compared with the frey-2014-measuring-fund-herding note as verified today (Method, Key findings, Replication and critique) and with the working paper itself, fetched again today (http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf, 200, 37 PDF pages, converted to text): bias downward unless trades per stock-quarter are extremely many (p. 7); 0.0874 expected at 1,000 trades (footnote 9, p. 7); figure 1 set at true herding 0.1 (appendix A, p. 21; figure notes, p. 34); new measure 2.8 times the traditional on average (section 3.2.1, p. 13); means 0.0545 and 0.1526 (table 5, p. 31; ratio 2.80 by my arithmetic); data 1998 to 2004 (p. 12). All match, and the card marks them as working-paper figures under the authors' model, with the United States shortfall unread. The handoff departure (the two means and the figure 1 setting added) is in the note with these locators. Grade paragraph compared with the cipriani-2009-herding-professionals note (verified, typed replication, abstract only, same lab as the student experiment); absence line scoped and rechecked: library notes typed replication, meta-analysis or large-preregistered that mention herding are ardia-2025, cipriani-2009, weizsacker-2010, hung-2001 and one off-topic note, none on fund holdings or trading data. Ledger labels match (institutional-herding-is-modest and rational-herding-and-fragile-cascades, contested). No buy or sell instruction under How to use it. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  same-quarter herding measure: The share of funds on the buy side of a stock in a quarter, compared with the share chance would give.
  cross-quarter herding: Institutional demand for a stock this quarter following institutional demand last quarter.
  spurious herding: Funds trading alike because they received the same information, not because they watched each other.
  sell herd: Many institutions selling the same security in the same period.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands and matches ledger claims institutional-herding-is-modest and rational-herding-and-fragile-cascades. No replication or meta-analysis; Choi 2009 and Sias 2004 share an author and the card says so."
    - "Abstracts re-fetched: Cai 2019 and Choi 2009 (EconPapers), Cai working paper and Wermers 1999 (Crossref). 40%, 4 percent over six months, 1975 to 1994 match; 769 funds and 1985 to 1989 are in the verified Lakonishok note."
    - "Fix: the claim and one boundary line said herding is stronger across quarters than within one. The two measures are on different scales and no source compares sizes. Reworded to 'shows more clearly in cross-quarter tests'."
    - "Scharfstein and Stein 1990 is framed as a model that shows possibility, not size. Frey 2014 critique is stated without claiming a bias direction."
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T3: twin of T3-17 (the ledger line A1105 in institutional-herding-is-modest carries the same sentence; this card line was not listed)'
  - 'Third pass (2026-12-26): work/fix-librarian-A-handoffs.md, theorist item 1 (the Frey note now records the direction of the bias)'
  - 'Pass of 2026-12-26 (librarian-C handoff): work/fix-librarian-C-handoffs.md, For the theorist, item 1; twin of work/fix-skeptic-ledger-3-handoffs.md, For the theorist, item 6'
  - 'Pass of 2026-12-26 (ledger-4 handoff): work/fix-skeptic-ledger-4-handoffs.md, For the theorist'
  opened:
  - 'https://api.openalex.org/works/doi:10.1162/jeea.2009.7.1.206 (200): Cipriani and Guarino abstract. Note cipriani-2009-herding-professionals read (typed replication; verified true, note status draft; no sample size in the abstract).'
  - 'Third pass (2026-12-26): note frey-2014-measuring-fund-herding read as it stands after the librarian fix (verified true, status draft, skeptic re-sign under way): Method, Key findings, Replication and critique, What it changes in the map. No page outside the repository opened. python3 tools/twins.py --slug frey-2014-measuring-fund-herding: this card is the only copy in map, mind, exams and frontier.'
  - 'Pass of 2026-12-26 (librarian-C handoff): note frey-2014-measuring-fund-herding read as it stands (verified true, status verified on this date after the skeptic re-sign): Method and Key findings. It holds 0.0874 at 1,000 trades with true herding 0.1 (footnote 9, p. 7; figure notes, p. 34), the ratio 2.8 with means 0.1526 and 0.0545 (section 3.2.1, p. 13; table 5, p. 31), the data period 1998 to 2004 (p. 12), and the direction at section 2.2.1, pp. 6-7. Ledger claim institutional-herding-is-modest read (contested). No page outside the repository opened. python3 tools/twins.py --slug frey-2014-measuring-fund-herding: this card is the only copy in map, mind, exams and frontier.'
  - 'Pass of 2026-12-26 (ledger-4 handoff): http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf (200, 431,306 bytes, 36 pages), fetched by the theorist; pp. 4, 7, 16 and 17 read: footnote 5 (p. 4), footnote 8 (p. 7) and footnote 25 (starts on p. 16, ends at the foot of p. 17). Note frey-2014-measuring-fund-herding read: it does not hold the Bellando footnotes (librarian request open). Bellando 2010 not opened; library grep for Bellando finds no note. python3 tools/twins.py --slug frey-2014-measuring-fund-herding: this card is the only copy in the theorist folders.'
  changes:
  - 'Third pass (2026-12-26): Best counter-evidence, Frey bullet: "The direction of the bias was not read" and "this cuts both ways" removed. The bullet now gives the direction as the note records it (under the authors'' model the measure reads below true herding unless trades per stock-quarter are very many), its source (working-paper version, section 2.2.1), and its limits (model result, US samples not re-run, size not read). No size is stated. The review note of 2026-12-13 that says the critique is stated without a bias direction describes the earlier text. Grade unchanged.'
  - 'Grade paragraph: the absence scoped to herding in fund holdings or trading data; the one replication in the library, a laboratory market with professionals, is named with its limits. Grade unchanged.'
  - 'Pass of 2026-12-26 (librarian-C handoff): Best counter-evidence, Frey bullet: two sizes added as the note holds them, marked as working-paper figures under the authors'' model; the unread size is now scoped to the United States samples; the locator is pp. 6-7. Grade unchanged (contested). Not applied: the optional 0.027 figure for the Lakonishok bullet, a secondary report outside this brief.'
  - 'Pass of 2026-12-26 (ledger-4 handoff): Best counter-evidence, Frey bullet, limits: the working paper is now said to report a second study, Bellando 2010, both as confirming the bias in the standard measure and, in a later footnote, as disputing the corrected measure, with the authors answer; each point carries its footnote and page. Bellando is marked unread, with no note, and as supporting nothing. The German ratio is said to come from a disputed corrected measure. Grade unchanged (contested).'
  - 'Pass of 2026-12-26 (ledger-4 handoff): status verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
  sources_added:
  - 'cipriani-2009-herding-professionals'
  run_check: 'Copied-run check, new sentence, 7 words, against the Cipriani abstract: no shared run.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
  run_check_2026_12_26: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  run_check_ledger4: 'python3 tools/wording_check.py --offline --cross --paths frontier map after the edit: no prose hit in this file. Own check, new sentences against the full text of the Frey working paper, 7 words: no shared run.'
---
## Claim
Professional investors trade the same securities in the same direction, weakly within a quarter in large stocks and more visibly in cross-quarter tests, in small stocks and in corporate bonds; how much of this is imitation is unsettled.

## Mechanism
1. Fund managers hold similar mandates, benchmarks and data. They are also judged against each other.
2. Reputation. A manager who fails alone looks weak; one who fails with the group shares the blame. Copying earlier movers can be rational for the manager even when it wastes private information (see [[reputational-herding]]).
3. Inference. A manager sees that others bought and reads it as information (see [[informational-cascades]]).
4. Common signals. Rating changes, earnings news, index changes and client flows hit many funds at once.
5. Demand that persists across quarters pushes prices. In liquid stocks the push may speed price discovery. In small stocks and illiquid bonds it can overshoot.
6. Persistent one-sided trading leaves crowded positions. Selling under outflows can force more selling (see [[forced-selling]] and [[positioning-and-crowding]]).

## Boundary conditions
- Weak in the average large stock within one quarter. Stronger in small stocks and among growth funds.
- Shows more clearly in cross-quarter tests than in the same-quarter measure. The two statistics are not on one scale, so this is not a size comparison.
- Much stronger in corporate bonds than in equities, above all on the sell side and in speculative-grade, small, illiquid issues.
- The measured level depends on the yardstick. Results from different samples are not directly comparable.

## Evidence
- [[lakonishok-1992-institutional-trading]]: 769 equity pension funds, 1985 to 1989. No substantial same-quarter herding in single stocks, except small ones.
- [[wermers-1999-mutual-fund-herding]]: mutual funds, 1975 to 1994. Little herding in the average stock, more in small stocks and growth funds. Stocks bought by herds beat stocks sold by herds by 4 percent over six months, read as faster price adjustment.
- [[sias-2004-institutional-herding]]: institutional demand follows last quarter's institutional demand. Part is funds following other funds. Momentum trading explains little of it.
- [[choi-2009-industry-herding]]: the same test at industry level. The cross-quarter correlation in the share of institutions buying averages 40%. The authors attribute it mainly to correlated signals. Shares an author with the Sias paper.
- [[dasgupta-2011-trade-persistence]]: stocks bought by institutions several quarters in a row later underperform. The effect sits in smaller stocks.
- [[griffin-2011-tech-bubble]]: technology stocks, 1997 to March 2000. Institutions were the main net buyers on the way up, and the turn came with broad institutional selling. One episode; abstract only.
- [[cai-2019-bond-herding]]: herding in United States corporate bonds is well above equity levels. Buy herds are followed by lasting price changes. Sell herds are followed by large drops that reverse. The working paper adds that persistence across quarters comes mostly from funds following other funds.
- [[scharfstein-1990-herd-behavior-investment]]: the reputation model. It shows the mechanism is possible and gives no size.

Grade: contested. No replication, meta-analysis or preregistered study of herding in fund holdings or trading data is in the library. The one replication held is a laboratory market: financial professionals seldom herded when the price adjusted to orders, and herded more, though less than theory predicts, when they could not tell whether anyone held news ([[cipriani-2009-herding-professionals]], Method and Key findings; abstract only, and the same lab as the student experiment it repeats). An unrelated lab with more than 6,400 online participants also found that a moving price stops herding ([[drehmann-2005-herding-contrarian-internet]]). The ledger claim [[institutional-herding-is-modest]] is contested for the same reason: "modest" describes one measure. [[rational-herding-and-fragile-cascades]], also contested, covers the theory.

## Best counter-evidence
- The two founding studies find little herding in the average stock. Taken at face value, the popular picture of fund managers stampeding is wrong for large equities.
- Where herds form, short-run returns continue instead of reversing in the Wermers data. That fits informed trading, not a bubble.
- [[choi-2009-industry-herding]] itself points to shared signals, which is not social influence.
- [[frey-2014-measuring-fund-herding]] shows the standard same-quarter measure is biased under a simple trading model, with a bias that varies by data set. Under the authors' model the bias runs downward: when herding is present, the measure reads below the true level unless a stock has a very large number of trades in the quarter (note, Key findings; read in the working-paper version, section 2.2.1, pp. 6-7; the published article was read in abstract only). So under that model a low reading is a lower bound and does not prove low herding. The note holds two sizes, both working-paper figures under the authors' model and not checked against the published article. With true herding set at 0.1, the traditional measure is still expected to read only 0.0874 at 1,000 trades in a stock-quarter (footnote 9, p. 7; the 0.1 is the setting of the paper's figure 1, p. 34). In German fund data for 1998 to 2004, the authors' new measure averages 2.8 times the traditional one, 0.1526 against 0.0545 (section 3.2.1, p. 13; table 5, p. 31). Readings from different samples or asset classes can also differ through trading activity alone, so they may not compare cleanly. The limits: this is a model result. The working paper itself reports a second study, Bellando (2010), in two ways. First, it says her analysis confirms the bias in the standard measure by a slightly different method (footnote 8, p. 7), and calls her work a complementary analysis, set in a slightly different model (footnote 5, p. 4). Second, a later footnote says she finds the authors' corrected measure biased in her more general model; the authors answer that she defines herding differently, and that her numbers show their measure capturing the variance in buy probabilities that her model implies (footnote 25, pp. 16-17). Bellando (2010, doi 10.2139/ssrn.1622700) has no note here and its full text is unread (searched: library grep for Bellando, 2026-12-26, no note), so both points are what the Frey working paper reports about her, not her own text, and neither counts as support. Her abstract (Crossref record, opened 2026-12-27) says the true level lies between the old measure and the new one. So the German ratio of 2.8 comes from a corrected measure that a second author disputes. The paper does not re-run the United States samples, the size of the shortfall in the United States samples was not read, and a different model of herding could give a different correction. It does not show that true herding is large.

## Rival explanations
- Independent people responding to the same signal. Funds receive the same news, ratings and analyst reports. The name for this is spurious herding. [[bikhchandani-2000-herd-behavior-financial-markets]] treats telling the two apart as the known weak point.
- Selection, not influence. Funds with the same style, benchmark or regulatory constraint hold and trade the same names. Growth funds cluster because they are growth funds.
- Flow-driven trading. Client inflows and outflows force funds to buy and sell what they already own. The clients herd, not the managers. Funds under heavy flows do trade this way ([[coval-2007-asset-fire-sales]]); how far such trades move prices is disputed ([[wardlaw-2020-flow-pressure]]).

## Real example
Corporate bonds in the financial crisis, as documented in [[cai-2019-bond-herding]]. Institutional sell herds in speculative-grade and illiquid bonds were followed by large price drops that later reversed. Price distortion from sell herding was worst in that period. Buy herds in the same market did not reverse.

## How to use it
- Trading analysis: treat persistent institutional buying over several quarters as a marker of crowding, with long-horizon reversal as a tendency in smaller stocks, not a rule. Treat sell herds in illiquid credit as a source of temporary dislocation.
- Risk: ask who else holds the position and what would force them out together.
- Sales to institutions: professional buyers weigh peer adoption heavily because being wrong alone is costly. Real client lists and verifiable references address that concern. Invented ones are fraud and out of scope.

## How it fails or backfires
- Reading every cluster as a herd. Most same-quarter clustering in large stocks is small.
- Fading institutional demand early. Short-run continuation is the documented pattern.
- Trusting a single herding statistic. The measure is contested.

## Diagnostic questions
1. Same-quarter clustering or cross-quarter following? Which measure is being quoted?
2. Is there a public event, rating change or flow shock that explains the common trade?
3. How liquid is the security, and which side is the herd on?
4. For how many quarters has the one-sided demand persisted?
5. Do the funds share a style or benchmark that would make them trade alike without watching each other?
