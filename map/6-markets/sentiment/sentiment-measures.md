---
id: sentiment-measures
type: model-card
title: Sentiment measures
branch: 6
grade: contested
sources: [baker-2006-investor-sentiment, baker-2007-investor-sentiment-stock-market, leong-2025-sentiment-replication, gric-2023-sentiment-meta-analysis, sibley-2016-information-content-sentiment, huang-2015-sentiment-aligned, tetlock-2007-media-sentiment, lee-1991-closed-end-fund-puzzle, baker-2012-global-local-sentiment, stambaugh-2012-short-of-it, edmans-2007-sports-sentiment, cookson-2024-social-signal, chen-2014-stock-opinions-social-media, bollen-2011-twitter-mood]
related: [noise-traders, limits-to-arbitrage, retail-herding, attention-driven-trading, narrative-economics, collective-euphoria, collective-fear, positioning-and-crowding, forecasting-and-calibration, affect-heuristic]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f read in full. Failed point cured: the text and event measures are on the card. Compared with the notes: cookson-2024, chen-2014, bollen-2011, edmans-2007, huang-2015, lee-1991; design, sample, numbers and direction match. The part the owner declined (a next-day rise may be the first half of step 6) is fair. Fixed in place, lee-1991 bullet: the ownership line said mostly individuals; the note supports a tendency only, and the card now says so. No buy or sell instruction. Grade contested kept. wording_check --offline --cross: 0 prose hits.", verdict: minor}
glossary:
  investor sentiment: Beliefs about future cash flows and risk that the available facts do not justify.
  sentiment index: One number built from several market proxies that are assumed to share a mood component.
  closed-end fund discount: The gap between a closed-end fund's share price and the value of the assets it holds.
  hard-to-value stock: A stock with little earnings history or wide disagreement about its worth, such as a young, small or loss-making firm.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "abstracts re-fetched at OpenAlex for baker-2006, leong-2025, tetlock-2007, huang-2015 and lee-1991; gric-2023 and sibley-2016 have no OpenAlex abstract, so 1311, 30 and 63% were traced to their verified notes (RePEc pages)"
    - "grade contested stands: a replication and a meta-analysis exist, but the meta-analysis covers surveys only, the construct is disputed, and the ledger claim is contested"
    - "fix: added the Elton, Gruber and Busse 1998 critique of the discount proxy, via the lee-1991 note"
carryback_p8: {date: 2026-12-27, added: [baker-2012-global-local-sentiment, stambaugh-2012-short-of-it], thin_lines_changed: 0, r2_sign58: {date: 2026-12-27, added: [edmans-2007-sports-sentiment, cookson-2024-social-signal, chen-2014-stock-opinions-social-media, bollen-2011-twitter-mood], thin_lines_changed: 0, changed: "text family: platform tone goes with higher next-day returns, article tone with earnings surprises, and the Twitter mood claim was not reproduced; sports-loss event test added; the line on effect sizes limited to the measures it covers; grade untouched"}}
---
## Claim
The mood of investors can be measured with market proxies, surveys or news text, and high readings tend to be followed by low returns, most of all in stocks that are hard to value and hard to arbitrage.

## Mechanism
1. Some investors hold views that the facts do not support. The views shift together in waves (see [[noise-traders]]).
2. The mood leaves traces. Market traces: closed-end fund discounts and similar proxies. Survey traces: what investors say they expect. Text traces: the tone of financial news.
3. Each trace mixes mood with other things. An index combines several proxies to keep the shared part.
4. Mood-driven demand pushes prices away from value. The push is largest where value is unclear and correction is costly (see [[limits-to-arbitrage]]).
5. Prices drift back later. So a high reading today goes with low returns afterwards, and a low reading with high returns.
6. The test of a measure is that pattern: a move in the direction of the mood, then a reversal.

## Boundary conditions
- Holds best for small, young, volatile, loss-making, non-dividend, extreme-growth and distressed stocks.
- Holds better for individual investors' sentiment than for large institutions', and better in the United States than in Europe, per the survey meta-analysis.
- A measure is not a fixed instrument. Its strength can drift or flip sign between periods.
- Fails when the preconditions are absent. In China the cross-sectional effect disappears under such conditions.

## Evidence
- [[lee-1991-closed-end-fund-puzzle]]: the origin of the discount proxy. Discounts on different funds move together and narrow when small stocks do well. Both assets tend to be held by individuals.
- [[baker-2006-investor-sentiment]]: a market-based index and sorted stock portfolios. After low sentiment, speculative stocks beat others. After high sentiment they lag. [[baker-2007-investor-sentiment-stock-market]] is the same authors' summary. [[baker-2012-global-local-sentiment]], two of the same authors with a third, extends the pattern to six major stock markets. As a check on the measure, twin shares of one company tend to be priced higher where local sentiment is higher. Count the three as one source.
- [[stambaugh-2012-short-of-it]]: uses the same index. A broad set of return anomalies is stronger after high sentiment, and the gain sits in the stocks being shorted. That fits a mood that shorting cannot easily correct. One author is shared with the six-market study.
- [[leong-2025-sentiment-replication]]: an independent team reruns the 2006 tests. The effect is significant in the original sample, 1963 to 2002, and in new data, 2002 to 2023.
- [[huang-2015-sentiment-aligned]]: a rebuilt index from the same proxy family. It forecasts the whole market in and out of sample. No independent re-test is held. The note records a 2024 re-test of 29 later predictors of the equity premium, in which more than a third lost significance even in sample; whether this index was among them was not read.
- [[gric-2023-sentiment-meta-analysis]]: 1311 estimates from 30 studies of survey measures. The link between sentiment and later returns stays negative after correction for publication bias. It is smaller than the typical paper reports.
- [[tetlock-2007-media-sentiment]]: daily pessimism in one newspaper column. High pessimism goes with a short price drop that then reverses. An independent extension, recorded in the note without one of its own, scores two New York Times columns over 1905 to 2005 and finds the predictive power concentrated in recessions.
- [[edmans-2007-sports-sentiment]]: an event test that needs no index. National stock markets fell on the day after lost international football matches, by 49 basis points after a World Cup elimination, and more for small stocks. The abstract reports no matching rise after wins. No direct peer-reviewed replication was confirmed for the note.

No effect size was verified for the indices, surveys and news columns above. For them only directions are reported.

Grade: contested. The return pattern has an independent replication and a meta-analysis. What the measures measure is disputed. The ledger claim [[investor-sentiment-predicts-returns]] is graded contested, and a card may not out-grade it.

## Best counter-evidence
- [[sibley-2016-information-content-sentiment]]: about 63% of the variation in the Baker-Wurgler index is explained by business-cycle and risk variables. That explained part carries the forecasting power. The leftover part forecasts little. On this reading the index tracks economic conditions, not mood.
- The replication confirms the pattern and does not answer this critique.
- The meta-analysis finds published effects inflated. It covers surveys only and says nothing about hard-to-value stocks.
- Tone on investor platforms gives a different picture. On Twitter, StockTwits and Seeking Alpha, 2012 to 2021, a more positive tone went with higher returns the next day, not lower. After the GameStop episode of January 2021 that link vanished ([[cookson-2024-social-signal]]). A next-day rise can be the first half of step 6; the note records no test of a later reversal. The three platforms also disagreed with each other on tone, so one platform is not "the mood". On one investor site, the tone of articles and reader comments forecast later returns and also earnings surprises ([[chen-2014-stock-opinions-social-media]]). Forecasting earnings points to information, not mood.
- The best-known claim for online mood did not hold up. A 2011 paper reported that mood in Twitter posts forecast the daily moves of the Dow Jones index. A 2017 attempt by others, recorded in the note, could not reproduce it, found no value out of sample and called the result consistent with data snooping ([[bollen-2011-twitter-mood]]).
- Most market-based tests share one proxy family, so they are not independent samples.
- A slow-moving series can look predictive by chance. A critique recorded in [[stambaugh-2012-short-of-it]] shows that sunspots, Manhattan weather and the president's party also predict anomaly returns in such tests. The authors' reply, a simulation of 200 million artificial series, found none that supported the conclusions as strongly as sentiment. That is a self-check.
- The closed-end fund discount is itself disputed as a mood proxy. A critique recorded in [[lee-1991-closed-end-fund-puzzle]] found no evidence that changes in the discount are an important factor in stock returns.

## Rival explanations
- Independent people responding to the same signal. Interest rates, liquidity and the business cycle move both the proxies and expected returns. No shared mood is needed. This is the Sibley reading.
- Selection, not influence. Researchers kept the proxies and index weights that forecast returns in past data. Journals published the significant estimates. Both filters produce a pattern without a causal mood.
- Rational risk. Speculative stocks may carry risk that varies over time. Low returns after high readings would then be low required returns.

## Real example
The Wall Street Journal column study in [[tetlock-2007-media-sentiment]]. The author scored each day's column for pessimism. Pessimistic days were followed by falling market prices. The fall then reversed. Very high or very low pessimism was followed by heavy trading. News about value should not reverse.

## How to use it
- Trading analysis: treat a reading as a shift in probabilities for groups of hard-to-value stocks, not as a signal for one stock or one date. Shrink any published effect size. Check a measure against business-cycle variables before calling it mood.
- Use at least two families: market-based, survey and text. Agreement across families is stronger than one high reading.
- Marketing and sales: a mood survey of your own customers is a sentiment measure too. Validate it against later behavior before acting on it.

## How it fails or backfires
- The measure changes sign or fades, and the user keeps trusting it.
- The user reads a business-cycle signal as crowd mood and expects a reversal that never comes.
- High sentiment stays high. Betting on a quick reversal meets [[limits-to-arbitrage]].

## Diagnostic questions
- Which family is this measure from: market, survey or text?
- Does it still forecast after business-cycle and risk variables are removed?
- Did the price move reverse, or did it stay?
- Is the effect concentrated in hard-to-value, hard-to-arbitrage stocks?
- Has the measure been tested outside the sample and the country it was built on?
