---
id: attention-driven-trading
type: model-card
title: Attention-driven trading
branch: 6
grade: contested
sources: [barber-2008-all-that-glitters, da-2011-in-search-of-attention, barber-2022-attention-induced-trading, hsieh-2020-attention-herding, ben-rephael-2017-institutional-attention, gargano-2018-pay-attention, welch-2022-robinhood-crowd, eaton-2022-brokerage-outages, cookson-2024-social-signal, barber-2024-resolving-paradox, hvidkjaer-2008-small-trades, han-2013-speculative-retail-trading, leung-2014-systematic-trading-omxh, kelley-2013-how-wise-are-crowds, boehmer-2021-tracking-retail, ardia-2025-revisiting-retail-order-imbalance]
related: [retail-herding, trading-apps, meme-stocks, finfluencers, attention-economy, noise-traders, limits-to-arbitrage, sentiment-measures, heuristics-and-biases, feedback-loops, narrative-economics]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: cookson-2024 (three platforms, 2012 to 2021, attention goes with lower and tone with higher next-day returns), barber-2024 (-14.8% and 6.6% a year), hvidkjaer-2008, han-2013, leung-2014 (low later returns, no attention measure), kelley-2013 (month), boehmer-2021 (week), ardia-2025. Replication and critique sections of all 16 notes, carryback at score 3, retail-herding and the ledger claim read. Absence line (no replication, meta-analysis or preregistered test of the return half) tried by library grep. Ledger labels match today. wording_check --offline --cross: 0 prose hits. Fixed in place: the 2016 to 2021 re-run was given by half; the note also says that a second signing method backed the original result more strongly.", verdict: minor}
carryback_p8: {date: 2026-12-27, added: [cookson-2024-social-signal, barber-2024-resolving-paradox, hvidkjaer-2008-small-trades, han-2013-speculative-retail-trading, leung-2014-systematic-trading-omxh, kelley-2013-how-wise-are-crowds, boehmer-2021-tracking-retail, ardia-2025-revisiting-retail-order-imbalance], thin_lines_changed: 1}
glossary:
  attention-grabbing stock: A stock in the news, with unusual volume, or with an extreme one-day return.
  search volume index: Google's scaled count of searches for a term, used as a measure of retail attention.
  abnormal return: A stock's return minus the return expected from a benchmark.
  consideration set: The short list of options a person actually weighs before choosing.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands and matches ledger claim retail-attention-herds-predict-poor-returns. The return half rests on the Barber and Odean team plus Da 2011; Barber 2022 and Welch 2022 share one holdings data set."
    - "Abstracts re-fetched: Barber 2022 and Da 2011 (Crossref), Gargano 2018 and Ben-Rephael 2017 (OpenAlex), Hsieh 2020 and Eaton 2022 (EconPapers). -4.7% over 20 days, 2 weeks, 2004 to 2008 and six months all match."
    - "Fix: the Gargano line said the data record time spent on the platform. The abstract does not say how attention is measured. Reworded."
    - "Counter-evidence is fair: Gargano and Welch are given as direct opposites for other kinds of attention, and the card limits the loss claim to extreme episodes in one team's data."
---
## Claim
Individual investors buy the stocks that catch their attention, so an attention spike concentrates retail buying in a few names, lifts their prices briefly, and in the most crowded cases is followed by weak returns.

## Mechanism
1. Buying is a search problem. Thousands of stocks can be bought. A person weighs only the few that come to mind.
2. Selling is not. Most individuals sell only what they own, a short list.
3. So attention shapes buying far more than selling. News, extreme returns, unusual volume, price-limit hits and app "top mover" lists fill the consideration set.
4. A spike in attention to one stock brings net retail buying from many unrelated accounts at once. This is the feeder for [[retail-herding]].
5. Concentrated buying pushes the price up over days. The move is itself attention-grabbing (see [[feedback-loops]]).
6. Attention decays. The buying stops and the price pressure fades. In the most crowded episodes the price gives back the gain.

## Boundary conditions
- Applies to buying. Not to selling by people without short positions.
- Strongest for inexperienced investors on apps that make trading effortless and display what is moving.
- Stronger in small firms and in bull markets, on the buy side.
- The poor-return half applies to extreme, concentrated episodes. It does not apply to attention an investor chooses to spend on research.
- Costly arbitrage is needed for the price effect to last (see [[limits-to-arbitrage]]).

## Evidence
- [[barber-2008-all-that-glitters]]: trading records. Individuals are net buyers of stocks in the news, with high abnormal volume, or with extreme one-day returns. The abstract reports no return result.
- [[da-2011-in-search-of-attention]]: Google searches for Russell 3000 stocks, 2004 to 2008. A rise in searches is followed by higher prices over 2 weeks and a reversal within the year. A different team and measure. It measures attention, not purchases.
- [[barber-2022-attention-induced-trading]]: Robinhood holdings. Users trade on attention more than other retail investors. For each day's most-bought stocks, the abnormal return over the next 20 days averaged -4.7%. When the app failed, trading fell most in high-attention stocks. A 2026 working paper logged in that note, with 57 stocks and the same kind of holdings counts, finds the loss only in the top 5% of daily popularity jumps (about 0.95 percentage points over the next week). It is not peer reviewed.
- [[hsieh-2020-attention-herding]]: higher search volume goes with more herding by individual investors, more in small firms. It supplies the attention-to-herding step and tests no returns.
- [[eaton-2022-brokerage-outages]]: when Robinhood was down, order imbalances shrank and liquidity rose in high-retail-interest stocks. The closest thing to a causal test, on market quality only.
- [[ben-rephael-2017-institutional-attention]]: institutional attention, from Bloomberg terminal use, leads retail attention and goes with lasting price moves. Shares an author with the 2011 search study.
- [[cookson-2024-social-signal]]: message counts on Twitter, StockTwits and Seeking Alpha, 2012 to 2021. More attention to a stock goes with lower returns the next day, while more positive tone goes with higher ones. Another team and another attention measure; one day ahead only.
- [[barber-2024-resolving-paradox]], from the Barber and Odean team: a long-short strategy on retail order imbalance earned -14.8% a year among heavily retail-traded stocks and 6.6% among the others. The authors tie the losses to retail money crowding into attention-grabbing names.

Grade: contested. The buying half has several teams behind it. The return half leans on one research team, the independent search study and the message-count study, which looks one day ahead. No replication, meta-analysis or preregistered test of it is held. Three other teams find the neighbouring pattern, low later returns in stocks that small investors favour, without measuring attention ([[hvidkjaer-2008-small-trades]] and [[han-2013-speculative-retail-trading]] in the United States, [[leung-2014-systematic-trading-omxh]] in Finland). The ledger grades [[retail-attention-herds-predict-poor-returns]] contested. The idea that attention waves are getting shorter is a separate claim, [[shorter-attention-wave-half-life]], graded hypothesis.

## Best counter-evidence
- [[gargano-2018-pay-attention]]: brokerage account data with a direct measure of investor attention. More attentive investors do better, and the edge comes from buying attention-grabbing stocks whose gains last up to six months. This is the direct opposite of the loss story, for a different kind of attention.
- [[welch-2022-robinhood-crowd]]: the pooled Robinhood portfolio from mid-2018 to mid-2020 had good timing and good risk-adjusted returns. Users tilted mostly toward large, high-volume stocks.
- Studies of all retail order flow find positive short-horizon returns after net buying: over a month in [[kelley-2013-how-wise-are-crowds]], over a week in [[boehmer-2021-tracking-retail]]. The weekly result weakened when the original method was rerun on 2016 to 2021; a second way of signing trades backed it more strongly ([[ardia-2025-revisiting-retail-order-imbalance]]). See [[retail-herding]].

The fair reading: the average attention-led purchase is not shown to lose. The extreme crowded ones are, mostly in one team's data.

## Rival explanations
- Independent people responding to the same signal. News moves both attention and fundamentals. Buyers may be reacting to the news itself, each alone. Search volume and buying can both follow the same event.
- Selection, not influence. Apps that display movers attract people who already like to chase movers. The Robinhood contrast may reflect who signed up, not what the interface did. The outage studies narrow this gap but do not close it.
- Return chasing. Extreme returns grab attention and also invite momentum trading. The two are hard to separate.

## Real example
Initial public offerings in [[da-2011-in-search-of-attention]]. Offerings with high Google search volume before listing had larger first-day returns and weaker long-run performance.

## How to use it
- Trading analysis: when a stock moves, ask whether attention or information is driving it. Sudden search or app-rank spikes with no new fundamentals raise the probability that part of the move is temporary pressure. This is a tendency, with real counter-cases.
- Marketing and sales: people choose from what they notice. Getting into the consideration set with true, checkable claims matters more than winning a comparison nobody runs. Manufactured buzz and paid hype passed off as organic are out of scope; see [[finfluencers]] for detection.

## How it fails or backfires
- Treating every attention spike as a fade. Institutional attention and effortful retail research go with lasting moves.
- Ignoring horizon. The documented pattern is up first, down later.
- Using search volume alone. It cannot tell buyers from onlookers.

## Diagnostic questions
1. What made this stock salient today: news, an extreme return, volume, a list, a post?
2. Is there new information about cash flows, or only visibility?
3. Whose attention rose first: terminal users or search and app users?
4. Is the buying concentrated in small accounts and market orders?
5. Is this chosen research attention or a stock that seized attention from many people at once?
