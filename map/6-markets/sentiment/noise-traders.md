---
id: noise-traders
type: model-card
title: Noise traders
branch: 6
grade: contested
sources: [black-1986-noise, delong-1990-noise-trader-risk, lee-1991-closed-end-fund-puzzle, tetlock-2007-media-sentiment, barber-2009-retail-trades-move-markets, kelley-2013-how-wise-are-crowds, boehmer-2021-tracking-retail, barber-2024-resolving-paradox, ardia-2025-revisiting-retail-order-imbalance, baker-2006-investor-sentiment, leong-2025-sentiment-replication, gric-2023-sentiment-meta-analysis, barber-2022-attention-induced-trading, sibley-2016-information-content-sentiment, jones-2025-retail-trading-china, kumar-2006-retail-sentiment-comovement, dorn-2008-correlated-trading, eaton-2022-brokerage-outages, pontiff-1996-costly-arbitrage, huang-2015-sentiment-aligned, welch-2022-robinhood-crowd, fama-2014-two-pillars]
related: [limits-to-arbitrage, sentiment-measures, retail-herding, attention-driven-trading, institutional-herding, market-reflexivity, feedback-loops, wisdom-of-crowds, meme-stocks, heuristics-and-biases]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f read in full. Both failed points cured: welch-2022 stands beside jones-2025 and Barber in step 7, and kumar-2006 and dorn-2008 now carry step 2. Compared with the notes: kumar-2006, dorn-2008, eaton-2022, pontiff-1996, huang-2015, welch-2022, fama-2014, black-1986, lee-1991, barber-2022; design, sample, numbers and direction match. No buy or sell instruction. Grade contested kept. wording_check --offline --cross: 0 prose hits. Advisory: the huang-2015 note records a 2024 re-test of 29 predictors by other authors, which is on sentiment-measures and not here.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: two Evidence and counter-evidence bullets changed, one source added. Barber 2009 bullet compared with the Key findings of the barber-2009-retail-trades-move-markets note (verified): stocks heavily bought in small trades did 4.4 percentage points worse over the following year than stocks heavily sold; figure, horizon and direction unchanged. Boehmer bullet compared with the Key findings of the ardia-2025-revisiting-retail-order-imbalance note (verified, typed replication, abstracts only): 2016 to 2021 rerun, much weaker signal under the original method, none for weekly large-cap returns, long-short sort no longer profitable, quote-midpoint method backing the original results more strongly, gap traced mostly to wider bid-ask spreads. Same sentences as the twin in retail-herding; no size stated. Grade labels beside links equal the linked grades (validate.py: no label warning). No buy or sell instruction under How to use it. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  noise: Small events and beliefs that people trade on as if they were information about value.
  noise trader: A trader whose demand comes from noise, not from information about value.
  noise-trader risk: The risk that mistaken traders become more mistaken before prices return to value.
  fundamental value: The worth of an asset given its expected future cash flows and risk.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "abstracts re-fetched at OpenAlex for lee-1991, barber-2009, barber-2024, kelley-2013, boehmer-2021, tetlock-2007 and black-1986; 4.4 points, -14.8%, 6.6% and 10 basis points are in the abstracts"
    - "grade contested stands: founding sources are an essay and a model; no replication or meta-analysis; ledger claims are contested"
    - "fix: added the weekly opposite-sign result of barber-2009, which the card had left out"
    - "fix: added the Elton, Gruber and Busse 1998 critique of the closed-end fund proxy, via the lee-1991 note"
    - "red-team 2026-12-13: all eight notes opened; all eight abstracts re-fetched at OpenAlex; 4.4 points, -14.8%, 6.6%, 10 basis points and the Black quote match. Minor fix: the card gave no counter to mechanism step 7; added the survival objection recorded in the delong-1990 note (Kogan and colleagues 2006 abstract re-opened at OpenAlex)"
    - "red-team re-audit 2026-12-13, verdict minor: all eight notes opened; abstracts of all eight sources and of Elton 1998 re-fetched at OpenAlex; every number traces. Fixed the Tetlock line (the abstract ties heavy volume to unusually high or low pessimism, not to pessimism alone) and changed unrelated funds to different funds (the abstract says various funds)"
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T1: X0230 (downstream)'
  - 'Third pass (2026-12-26): work/fix-skeptic-ledger-handoffs.md and work/fix-librarian-A-handoffs.md, optional Ardia facts; work/wording-cross-report.md, line 66, 8-token run shared with the Barber 2009 abstract'
  opened:
  - 'https://export.arxiv.org/api/query?id_list=2403.17095,2409.18393 (200): Ardia and Bagchi abstracts.'
  - Note ardia-2025-revisiting-retail-order-imbalance read.
  - 'Third pass (2026-12-26): note ardia-2025-revisiting-retail-order-imbalance read as it stands after the librarian fix (verified true, status draft, skeptic re-sign under way): Key findings, long-short bullet and the two published-abstract bullets. Note barber-2009-retail-trades-move-markets read (4.4 percentage points, annual horizon). No page outside the repository opened.'
  changes:
  - 'Best counter-evidence, Boehmer bullet: added the 2016 to 2021 re-run (signal much weaker under the original method, none for large-cap weekly returns, conclusions depend on the flagging method). Description of evidence only.'
  - 'Third pass (2026-12-26): Best counter-evidence, Boehmer bullet: two facts added from the note, with no size: the long-short sort on past imbalance stopped paying in 2016 to 2021, and the quote-midpoint method backed the original results more strongly than the original rule, traced mostly to wider bid-ask spreads. "The conclusions changed with the method" is replaced by the direction. Evidence, Barber 2009 bullet: reworded (same finding, same 4.4 points).'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - ardia-2025-revisiting-retail-order-imbalance
carryback_p8: {date: 2026-12-27, added: [baker-2006-investor-sentiment, leong-2025-sentiment-replication, gric-2023-sentiment-meta-analysis, barber-2022-attention-induced-trading, sibley-2016-information-content-sentiment, jones-2025-retail-trading-china], thin_lines_changed: 2, note: "Red-team round 1 (C2 item 3) applied from the source notes: the absence of pooled or repeated evidence is corrected, and step 7 is softened.", r2_sign58: {date: 2026-12-27, added: [kumar-2006-retail-sentiment-comovement, dorn-2008-correlated-trading, eaton-2022-brokerage-outages, pontiff-1996-costly-arbitrage, huang-2015-sentiment-aligned, welch-2022-robinhood-crowd, fama-2014-two-pillars], thin_lines_changed: 1, changed: "step 2 now rests on two teams of trade records; the outage test and the arbitrage-cost test added; step 7 shown with the held result on its side; the rebuilt index set beside the business-cycle critique; grade untouched"}}
---
## Claim
Traders who act on beliefs that are not information move prices, and because nobody can predict how their beliefs will shift, they create a risk that keeps informed traders from fully correcting the error.

## Mechanism
1. Some traders buy and sell on noise: tips, mood, stories, recent price moves. They believe it is information.
2. Their errors are correlated. If errors were independent they would cancel (see [[wisdom-of-crowds]]). Shared mood makes them add up.
3. The combined demand pushes the price away from fundamental value.
4. An informed trader sees the gap and bets against it.
5. The bet is risky. The noise traders may become more wrong next month. The informed trader has a short horizon and limited appetite for risk.
6. So the informed trader bets small. The gap stays open (see [[limits-to-arbitrage]]).
7. In the model, noise traders can even earn more than informed traders. They are paid for bearing the risk they create themselves.

## Boundary conditions
- Needs correlated errors. Uncorrelated noise supplies liquidity and little else.
- Needs short horizons or limited capital on the informed side.
- Holds best in assets held mostly by individuals: small stocks, closed-end funds, attention-grabbing names.
- Fails as a label for a class of people. Pooled retail order flow predicts returns in the right direction at short horizons.

## Evidence
- [[black-1986-noise]]: an essay with no data and no formal model. It argues that noise makes trading possible and makes prices somewhat wrong. Black's summary of the testing problem: "We are forced to act largely in the dark."
- [[delong-1990-noise-trader-risk]]: the formal model. One risky asset, noise traders with random wrong beliefs, informed traders with short horizons. Prices can sit far from value even when fundamentals are certain. Model outcomes, not measurements.
- [[lee-1991-closed-end-fund-puzzle]]: the first data test. Three predictions hold: fund discounts move together, new funds start when discounts are small, and discounts narrow when small stocks do well. The paper shares an author with the model, so it is not an independent test.
- [[tetlock-2007-media-sentiment]]: high pessimism in one newspaper column predicts a market price drop that then reverses. Unusually high or unusually low pessimism predicts heavy trading. One column, the whole market, effects over days. The note records an independent extension without a source note (Garcia, Journal of Finance, 2013): two New York Times columns, 1905 to 2005, where the tone predicts returns mainly in recessions.
- [[baker-2006-investor-sentiment]]: after high market-wide sentiment, stocks that are hard to value and hard to arbitrage go on to lag; after low sentiment they lead. An outside team repeated the result in the original years and in 2002 to 2023, with signs that drift over time ([[leong-2025-sentiment-replication]]).
- [[gric-2023-sentiment-meta-analysis]]: 30 studies of survey sentiment, 1,311 estimates. After correction for publication bias, higher sentiment is still followed by lower returns, but by less than the typical paper reports. The effect is stronger for individual investors than for large institutions.
- [[kumar-2006-retail-sentiment-comovement]]: the test of step 2. More than 1.85 million retail trades, 1991 to 1996. Investors with no tie to each other tended to buy and sell on the same side. That shared flow explains part of why stocks with a high retail share move together, more so where arbitrage is costly, and macroeconomic news and analyst revisions do not account for it. The design shows that trades line up. It does not show that the shared part is error, and not a shared habit. One author also wrote the closed-end fund paper. [[dorn-2008-correlated-trading]], a separate team, finds the same clustering among clients of a German broker.
- [[eaton-2022-brokerage-outages]]: the nearest causal evidence. When Robinhood was down, stocks with high retail interest had smaller order imbalances, more liquidity and lower volatility. Outages at traditional brokers gave the opposite signs. The outcome is market quality, not distance from value.
- Steps 5 and 6: [[pontiff-1996-costly-arbitrage]] finds that closed-end funds trade further from the value of their holdings where arbitrage costs more. The author reads this as fitting noise-trader models. More data on why informed traders hold back is on the card [[limits-to-arbitrage]].
- [[barber-2009-retail-trades-move-markets]]: over the next year, the stocks individuals bought heavily earned 4.4 percentage points less than the stocks they sold heavily.
- [[barber-2024-resolving-paradox]]: among stocks with heavy retail trading, a long-short strategy on retail order imbalance earned -14.8% a year. Same lab as the 2009 paper. In another study by that lab, each day's most-bought Robinhood stocks had an average abnormal return of -4.7% over 20 days ([[barber-2022-attention-induced-trading]]).

Grade: contested. The founding sources are an essay and a model. Many of the data tests come from connected teams. That retail trades line up rests on more than one team. The library holds one meta-analysis and one replication of the return pattern the model leads one to expect, and one replication of a retail-flow result, which weakened it ([[ardia-2025-revisiting-retail-order-imbalance]]). None of these three tests the model's own mechanism, the risk that keeps informed traders out. The ledger claims [[limits-to-arbitrage-let-mispricing-persist]] and [[investor-sentiment-predicts-returns]] are both graded contested.

## Best counter-evidence
- [[sibley-2016-information-content-sentiment]]: about 63% of the variation in the best-known sentiment index follows business-cycle and risk variables, and that part does the predicting. On this reading the pattern shows economic conditions, not mistaken beliefs. [[huang-2015-sentiment-aligned]] points the other way: an index rebuilt from the same proxies forecasts the whole market better, and its authors trace the power to biased beliefs about future cash flows. It uses the proxies the critique is aimed at. No held study settles it.
- [[kelley-2013-how-wise-are-crowds]]: net retail buying went with higher returns the next month, with no reversal. Aggressive retail orders predicted firm news. That is information, not noise.
- [[boehmer-2021-tracking-retail]]: stocks with net retail buying beat stocks with net selling by about 10 basis points over the next week. The method was later shown to mis-sign many trades. A re-run on 2016 to 2021 found the signal much weaker under the original method: past retail imbalance no longer predicted weekly returns of large-cap stocks ([[ardia-2025-revisiting-retail-order-imbalance]], Key findings; abstract only). The later period brought two more results. A long-short portfolio built on past imbalance stopped paying. And the two flagging methods disagreed: the quote-midpoint method backed the original results more strongly than the original rule did, a gap the authors trace mostly to wider bid-ask spreads in those years (same note; published abstract).
- [[barber-2024-resolving-paradox]] cuts both ways. In stocks without heavy retail trading the same strategy earned 6.6% a year. Retail flow is noise in some stocks and signal in others.
- [[barber-2009-retail-trades-move-markets]] cuts both ways too. Over one week the sign flips: stocks heavily bought earn strong returns the next week.
- Mechanism step 7 is a model result with no direct data test in the library, and the nearest data are mixed. Against it: in complete Chinese account records, small retail accounts lose through poor stock picks and costs ([[jones-2025-retail-trading-china]]), and the Barber studies above find low returns on the stocks individuals crowd into. On the other side: taken as one portfolio, Robinhood users from mid-2018 to mid-2020 timed the market well and earned a good risk-adjusted return ([[welch-2022-robinhood-crowd]]). That study and the -4.7% result use overlapping holdings data. One looks at the whole crowd, the other at each day's most-bought stocks, so both can hold. The window is short and ends in a strong bull market. [[delong-1990-noise-trader-risk]] records the older objection that mistaken traders lose money and drop out. A later model, described in that note, separates the two questions: such traders can still move prices after losing almost all their wealth.
- A direct challenge to the closed-end fund test exists (Chen, Kan and Miller 1993). Its argument could not be read, so it is not summarised. A second critique, recorded in [[lee-1991-closed-end-fund-puzzle]], found no evidence that changes in the discount are an important factor in stock returns.

## Rival explanations
- Independent people responding to the same signal. Shared news or a shared price move lines up orders with no common mood and no imitation.
- Selection, not influence. Individuals choose to hold small stocks and closed-end funds. The two then move together because of who owns them and what those owners face, such as taxes or cash needs. No error is needed.
- Unmeasured risk. Tests of mispricing assume a model of fair value. If the model omits a risk, a fair price looks like noise. The [[black-1986-noise]] note gives this as the standing objection, from the efficient-markets view in [[fama-2014-two-pillars]].

## Real example
Closed-end funds in the United States, as studied in [[lee-1991-closed-end-fund-puzzle]]. A fund's holdings are public, so its asset value is known. The shares still trade at a discount that rises and falls. Discounts on different funds moved together. They narrowed when small stocks did well. Individuals tend to hold both. The authors read the discount as the mood of those holders.

## How to use it
- Trading analysis: ask who holds the asset and whether their errors are likely to be correlated. Expect larger and longer gaps where individuals dominate and attention is high.
- Marketing and sales: demand that rests on mood can reverse without any change in the product. Build on real proof, which survives a mood shift.

## How it fails or backfires
- Calling every trader you disagree with a noise trader. The label explains any price after the fact.
- Assuming retail equals noise. Studies of pooled retail order flow say otherwise, and in China large retail accounts trade in the right direction while small ones do not ([[jones-2025-retail-trading-china]]).
- Betting against noise with a short horizon. The model's own result is that noise can deepen first.

## Diagnostic questions
- Who holds this asset, and do they share one source of mood or attention?
- Did the price move reverse, or was it followed by confirming news?
- Is the order flow aggressive market orders or passive limit orders?
- Is retail trading concentrated in this name or spread thinly?
- What model of value makes this price "wrong", and what risk might it omit?
