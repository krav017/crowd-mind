---
id: retail-herding
type: model-card
title: Retail herding
branch: 6
grade: contested
sources: [kumar-2006-retail-sentiment-comovement, barber-2009-retail-trades-move-markets, dorn-2008-correlated-trading, eaton-2022-brokerage-outages, kelley-2013-how-wise-are-crowds, boehmer-2021-tracking-retail, barber-2024-resolving-paradox, welch-2022-robinhood-crowd, ardia-2025-revisiting-retail-order-imbalance, leung-2014-systematic-trading-omxh, barber-2022-attention-induced-trading, hvidkjaer-2008-small-trades, han-2013-speculative-retail-trading, jones-2025-retail-trading-china, hsieh-2020-attention-herding]
related: [attention-driven-trading, institutional-herding, noise-traders, limits-to-arbitrage, sentiment-measures, trading-apps, meme-stocks, informational-cascades, social-proof, wisdom-of-crowds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f. Sign-6 fail cured. Abstracts of Hsieh 2020 (Semantic Scholar) and Leung 2014 (OpenAlex) opened today: search volume and herding, small firms, buy herds in bull markets, sell herds in large firms in bear markets, and the sort on the share of signed small trades all match. Team count: Kumar and Barber (United States), Dorn (Germany), Hsieh (market not named). Rule 7: no instruction to buy or sell. Carryback at score 3 read. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["Evidence, Hsieh bullet: 'the study tests no later returns' now reads 'it reports no test of later returns', since only the abstract was read."]}
carryback_p8: {date: 2026-12-27, added: [leung-2014-systematic-trading-omxh, barber-2022-attention-induced-trading, hvidkjaer-2008-small-trades, han-2013-speculative-retail-trading, jones-2025-retail-trading-china], thin_lines_changed: 0, r2_sign6: {date: 2026-12-27, added: [hsieh-2020-attention-herding], thin_lines_changed: 1, changed: "a direct study of herding by individual investors carried in, counted as a fourth team with its market not stated, and used to qualify the small-stock boundary; the Finnish line now says what the note sorts on, the share of signed small trades"}}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: the grade paragraph, the Boehmer bullet and one glossary line changed, one source added. Compared with the Method and Key findings of the ardia-2025-revisiting-retail-order-imbalance note (verified, typed replication, abstracts only): rerun on 2016 to 2021, much weaker prediction under the original method, none for weekly returns of large-cap stocks, the long-short sort no longer profitable, the two flagging methods disagree in the later period with the quote-midpoint method backing the original results more strongly, most of the gap traced to wider bid-ask spreads (published abstract). Direction and attribution match; no size is stated, as none is in the note. Absence line scoped to the clustering and rechecked against the library notes typed replication, meta-analysis or large-preregistered that mention herding: none repeats the clustering. Ledger labels match (both contested). Glossary rewording keeps the meaning. No buy or sell instruction under How to use it. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  order imbalance: Buy volume minus sell volume in a stock, scaled by total volume.
  correlated trading: Many unrelated accounts trading one stock in the same direction in the same period.
  market order: An order to trade at once at the best available price.
  limit order: An order to trade only at a stated price or better.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands and matches ledger claims retail-attention-herds-predict-poor-returns and investor-sentiment-predicts-returns. Clustering has three teams but no replication, meta-analysis or preregistered study; the return sign is disputed."
    - "Abstracts re-fetched: Kumar and Lee 2006, Dorn 2008, Barber 2009, Barber 2024, Kelley 2013, Boehmer 2021 (OpenAlex or Crossref) and Eaton 2022 (EconPapers). 1.85 million trades, 4.4 percentage points, -14.8%, 6.6% and about 10 basis points all match."
    - "Fix: removed 'at one United States discount broker' from the Kumar line. The abstract does not name the data source."
    - "Counter-evidence is fair: Kelley, Boehmer and Welch are stated at full strength, and the Boehmer mis-signing critique is in its note. OpenAlex search found no retraction or failed replication."
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T1: X0230 (downstream)'
  - 'Second pass: absence-triage-T3: T3-4 (A3512)'
  - 'Third pass (2026-12-26): work/fix-skeptic-ledger-handoffs.md and work/fix-librarian-A-handoffs.md, optional Ardia facts; work/wording-cross-report.md, glossary run'
  opened:
  - 'https://export.arxiv.org/api/query?id_list=2403.17095,2409.18393 (200): Ardia and Bagchi abstracts.'
  - Note ardia-2025-revisiting-retail-order-imbalance read.
  - 'Second pass: https://export.arxiv.org/api/query?id_list=2403.17095 (200): Ardia abstract re-opened. Note ardia-2025-revisiting-retail-order-imbalance read (typed replication; abstract only, no effect sizes).'
  - 'Third pass (2026-12-26): note ardia-2025-revisiting-retail-order-imbalance read as it stands after the librarian fix (verified true, status draft, skeptic re-sign under way): Key findings, long-short bullet and the two published-abstract bullets. No page outside the repository opened.'
  changes:
  - 'Best counter-evidence, Boehmer bullet: added the 2016 to 2021 re-run (signal much weaker under the original method, none for large-cap weekly returns, conclusions depend on the flagging method). Description of evidence only.'
  - 'Third pass (2026-12-26): Best counter-evidence, Boehmer bullet: two facts added from the note, with no size: the long-short sort on past imbalance stopped paying in 2016 to 2021, and the quote-midpoint method backed the original results more strongly than the original rule, traced mostly to wider bid-ask spreads. "The conclusions changed with the method" is replaced by the direction. Glossary, correlated trading: reworded (same meaning).'
  - 'Second pass: Grade paragraph: "no replication ... exists in the library" scoped to the clustering; the one replication in the library is named as a rerun of the return-prediction measure that weakened it. Agrees with the Boehmer bullet under Best counter-evidence, added in the first pass. Grade unchanged.'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - ardia-2025-revisiting-retail-order-imbalance
  run_check_second_pass: 'Copied-run check, new sentence, 7 words, against the Ardia abstract: no shared run.'
---
## Claim
Small investors buy and sell the same stocks at the same time more often than chance predicts, and this shared flow moves prices where retail investors dominate and arbitrage is costly.

## Mechanism
1. Small investors face thousands of stocks and little time. They consider only what reaches them: news, price jumps, app lists, friends, forums.
2. The same few stocks reach many people at once. Their orders line up in direction without any plan to coordinate.
3. In stocks with a small float and few institutional holders, the one-sided flow is large next to normal volume. Market makers take the other side and widen prices to carry the inventory.
4. The price moves in the direction of the flow. Arbitrageurs lean against it only where shorting is cheap and safe (see [[limits-to-arbitrage]]).
5. The price move is itself a signal. It pulls in more of the same flow (see [[attention-driven-trading]] and [[feedback-loops]]).
6. When the flow stops, the pressure fades. Whether the price then reverses depends on horizon, order type and how concentrated the buying was.

## Boundary conditions
- Holds best in small, low-priced stocks with little institutional ownership and costly arbitrage. Not only there: one study finds that in falling markets the selling herds appear in large firms whose prices drop most ([[hsieh-2020-attention-herding]]).
- Holds best for inexperienced app users. Clients of traditional brokers show a different pattern.
- The price effect has a horizon. The same data set can show gains over a week and losses over a year. In Finland, where the data name the type of trader, stocks with a high share of signed small trades did well for 1 to 3 months, and small-trade pressure from individuals went with lower returns after that ([[leung-2014-systematic-trading-omxh]]).
- "Herding" here means correlated trading. No study below observes one investor copying another.

## Evidence
- [[kumar-2006-retail-sentiment-comovement]]: more than 1.85 million retail trades, 1991 to 1996. The shared flow explains why retail-heavy stocks move together, after allowing for macroeconomic news and analyst revisions.
- [[barber-2009-retail-trades-move-markets]]: small trades as a retail proxy. Stocks heavily bought by individuals did well the next week. Over the next year they trailed heavily sold stocks by 4.4 percentage points.
- [[dorn-2008-correlated-trading]]: clients of a German broker cluster on one side of a stock at horizons from one day to one quarter. A different team and country, but not designed as a replication.
- [[hsieh-2020-attention-herding]]: the more a company is searched for on Google, the more individual investors herd in its stock, most of all in small firms. Buying herds are stronger in rising markets and sit mostly in small firms. Only the abstract was read. It names no market, years or herding statistic, and it reports no test of later returns.
- [[eaton-2022-brokerage-outages]]: platform outages as natural experiments. When Robinhood was down, high-retail-interest stocks had smaller order imbalances, more liquidity and lower volatility. Outages at traditional brokers gave the opposite signs. This is the nearest thing to causal evidence, and it concerns market quality, not returns.
- [[barber-2024-resolving-paradox]]: a long-short strategy on retail order imbalance earned -14.8% a year among heavily retail-traded stocks and 6.6% among other stocks. Same team as the 2009 paper.
- [[barber-2022-attention-induced-trading]], again the same team: each day's most-bought stocks on Robinhood had an average abnormal return of -4.7% over the next 20 days.
- Two teams outside that group find low later returns in stocks that small investors favour: [[hvidkjaer-2008-small-trades]], where the gap builds for up to two years, and [[han-2013-speculative-retail-trading]], -0.60% a month between the top and bottom fifths by retail share of trading. Neither shows copying.

Grade: contested. The clustering itself has four teams behind it: three in two named countries, and a fourth whose abstract does not name its market. No replication, meta-analysis or preregistered study of the clustering is in the library. The one replication held is of a return-prediction result, not of the clustering, and it weakened that result: rerun on 2016 to 2021, retail order imbalance predicted much less, and nothing for the weekly returns of large-cap stocks ([[ardia-2025-revisiting-retail-order-imbalance]], Key findings; abstract only). The price consequence is disputed. The ledger claim [[retail-attention-herds-predict-poor-returns]] is graded contested; [[investor-sentiment-predicts-returns]], also contested, covers the wider sentiment version.

## Best counter-evidence
- [[kelley-2013-how-wise-are-crowds]]: net retail buying went with higher returns the next month, with no reversal. Aggressive retail orders predicted firm news.
- [[boehmer-2021-tracking-retail]]: stocks with net retail buying beat stocks with net selling by about 10 basis points over the next week. Its method for flagging retail trades was later shown to mis-sign many of them. A re-run on 2016 to 2021 found the signal much weaker under the original method: past retail imbalance no longer predicted weekly returns of large-cap stocks ([[ardia-2025-revisiting-retail-order-imbalance]], Key findings; abstract only). The later period brought two more results. A long-short portfolio built on past imbalance stopped paying. And the two flagging methods disagreed: the quote-midpoint method backed the original results more strongly than the original rule did, a gap the authors trace mostly to wider bid-ask spreads in those years (same note; published abstract).
- [[welch-2022-robinhood-crowd]]: the pooled Robinhood portfolio from mid-2018 to mid-2020 was well timed. Users added to holdings in the March 2020 fall.
- [[jones-2025-retail-trading-china]]: complete account data from China. Small accounts trade in the wrong direction and large retail accounts in the right one. Pooled "retail" hides two groups with opposite signs.

These sources do not deny the clustering. They deny that the cluster is uninformed or self-harming on average.

## Rival explanations
- Independent people responding to the same signal. Shared news, the same earnings release or the same price move produces correlated orders with no social influence. The account-level designs cannot separate this from imitation.
- Selection, not influence. People who open accounts at one discount broker or one app share age, wealth and taste for risk. Similar people make similar trades without affecting each other. The Robinhood outage contrast may partly reflect who the clients are.
- Information. Retail orders may carry real knowledge about firms, as in the Kelley and Tetlock result.
- Liquidity provision. Correlated limit orders get hit by the same price move.

## Real example
Robinhood outages, as studied in [[eaton-2022-brokerage-outages]]. When the app failed, its users could not trade. In the stocks they favoured, one-sided market orders shrank, liquidity improved and volatility fell. When traditional retail brokers failed, the same measures got worse.

## How to use it
- Trading analysis: name the population before using the word "retail". Ask which broker, which order type, which horizon. Treat concentrated retail flow in an illiquid stock as a source of temporary price pressure with an uncertain sign afterwards.
- Marketing and sales: products reach small investors through the same narrow channels. Honest disclosure of how many clients hold a product is real [[social-proof]]. Invented popularity figures are out of scope.

## How it fails or backfires
- Treating all retail flow as "dumb money" fails. The average sign at short horizons is positive in most sources here, though weaker after 2015, and it depends on account size.
- Equal-weighted tests and money-weighted outcomes can disagree. A signal can predict returns while the people behind it lose money.

## Diagnostic questions
1. Which retail population is this: app users, discount-broker clients, or all small trades?
2. Is the flow concentrated in a few stocks, or spread across the market?
3. Is there a shared public signal that would explain the same orders without any imitation?
4. Market orders or limit orders?
5. What horizon is the return claim about: a week, a month, a year?
