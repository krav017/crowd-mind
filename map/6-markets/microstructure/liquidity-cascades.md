---
id: liquidity-cascades
type: model-card
title: Liquidity cascades
branch: 6
grade: contested
sources: [brunnermeier-2009-market-funding-liquidity, kirilenko-2017-flash-crash, brogaard-2018-hft-extreme-price-movements, brunnermeier-2005-predatory-trading, shleifer-1992-liquidation-values, stein-2009-sophisticated-investors, cftc-sec-2010-flash-crash-findings, menkveld-2019-flash-crash-fragmented, cftc-2015-sarao-spoofing-complaint, house-financial-services-2022-game-stopped, coval-2007-asset-fire-sales, wardlaw-2020-flow-pressure, andersen-2014-vpin-dispute]
related: [forced-selling, short-squeezes, positioning-and-crowding, limits-to-arbitrage, feedback-loops, threshold-models, informational-cascades, market-reflexivity, collective-fear, panic-myth]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes. The red-team C2 round 1 fail is cured: the single-seller account of the 2010 flash crash is now disputed in Evidence, Rival explanations and Real example with cftc-sec-2010, menkveld-2019 and cftc-2015, each matching its note; coval-2007 with wardlaw-2020, andersen-2014 and house-financial-services-2022 match too. Replication and critique sections of all 13 notes, carryback at score 3, the sibling microstructure cards and the linked ledger claim (contested today) read. Absence lines tried by library grep for flash crash, margin and liquidity spiral. No buy or sell instruction. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  market liquidity: How easily an asset can be traded without moving its price.
  funding liquidity: How easily a trader can finance its positions.
  margin: The cash or collateral a lender requires against a financed position.
  liquidity spiral: A loop in which losses raise margins, margins force sales, and sales cause more losses.
  high-frequency trader: A firm that trades by computer at very short horizons and holds little inventory.
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "all cited source notes opened; abstracts of the load-bearing sources re-fetched; grade contested confirmed (no replication or meta-analysis, theory plus single studies)"
    - "removed three statements about intermediaries' inventories that the opened Kirilenko abstract does not support"
carryback_p8: {date: 2026-12-27, added: [cftc-sec-2010-flash-crash-findings, menkveld-2019-flash-crash-fragmented, cftc-2015-sarao-spoofing-complaint, house-financial-services-2022-game-stopped, coval-2007-asset-fire-sales, wardlaw-2020-flow-pressure, andersen-2014-vpin-dispute], thin_lines_changed: 1, note: "Red-team round 1 (C2 item 2) applied from the source notes: the single-seller account is now given as contested in Evidence, Rival explanations and Real example, and the margin absence line is narrowed."}
---
## Claim
A price fall can feed on itself when the traders who normally absorb selling lose the capital or the will to do so, because each sale then causes the next.

## Mechanism
1. Traders who supply liquidity finance their positions. They can absorb selling only while funding lasts.
2. A shock lowers prices. Their positions lose value.
3. Lenders raise margins because the asset now looks riskier and harder to sell.
4. Higher margins and smaller capital force position cuts (see [[forced-selling]]).
5. The cuts lower prices again. Steps 2 to 4 repeat. The founding paper names this loop "liquidity spirals".
6. Other traders may sell ahead of the constrained ones, which speeds the fall ([[brunnermeier-2005-predatory-trading]]).
7. The same lenders and the same traders stand behind many assets. Liquidity therefore drops in many assets at once.
8. The loop ends when capital from outside the stressed group arrives, or when trading stops.

The loop needs no shared mood. Each actor follows its own constraint.

## Boundary conditions
- Needs leverage or thin inventory capacity among the liquidity suppliers.
- Needs margins that rise when prices fall. If margins fall with prices, the model says they stabilise.
- Strongest when stress is broad. Shocks to one stock are usually absorbed.
- Weak when well-funded outside buyers can act fast.
- A fast crash is not proof of a funding loop.

## Evidence
- [[brunnermeier-2009-market-funding-liquidity]]: the founding model. It reproduces five known patterns: liquidity can vanish suddenly, moves together across securities, tracks volatility, shows flight to quality and moves with the market. It predicts that speculators' capital drives market liquidity. Theory, no new data.
- [[kirilenko-2017-flash-crash]]: account-level audit data for one futures contract on 6 May 2010 and the three days before. The crash followed the rapid execution of one large automated selling program. The most active intermediaries traded during the fall as they had before it. One event.
- That one-seller account is contested. [[cftc-sec-2010-flash-crash-findings]], the official report, also names one large sell program, but the book was already thin: buy-side depth in the futures had fallen 55% by 2:30 p.m., before the program began at 2:32. High-frequency traders sold too, to cut their own positions (report p. 3, as located in the case [[flash-crash-2010]]). A five-second pause ended the futures fall. [[menkveld-2019-flash-crash-fragmented]] offers what its authors call suggestive evidence that arbitrage between venues broke down, which left the large seller with one venue's buyers. [[cftc-2015-sarao-spoofing-complaint]] alleges that fake sell orders pressed on the price for over two hours beforehand; it is an allegation.
- [[brogaard-2018-hft-extreme-price-movements]]: fast traders around many extreme stock moves. They supply liquidity on net in single-stock moves. When several stocks move at once they take more than they supply. This matches the commonality the model predicts.
- [[shleifer-1992-liquidation-values]] and [[stein-2009-sophisticated-investors]]: theory on why buyers are missing and why private leverage choices harm other holders.

Independence note: the 2005 and 2009 Brunnermeier and Pedersen papers share both authors and count as one voice. The data are two academic studies and two official documents on one day in 2010, and one study of many extreme moves. None is a replication, and the academic abstracts give no effect sizes. The grade is contested. No ledger claim covers liquidity spirals. The nearest, [[limits-to-arbitrage-let-mispricing-persist]], is graded contested.

## Best counter-evidence
- [[brogaard-2018-hft-extreme-price-movements]] cuts against the popular claim that voluntary liquidity always flees in stress. On average the fast traders absorbed the imbalance, and the study found little sign that they caused the moves.
- [[kirilenko-2017-flash-crash]] does not test the margin loop. The intermediaries it tracks are intraday traders, not the leveraged position holders of the model. The best-documented crash therefore supports "the fastest intermediaries did not change course" and not "margin calls forced sales".
- Direct evidence that margin increases force leveraged holders to sell in a crisis is not in this library (searched: library notes for margin, collateral, leverage and liquidation, 2026-12-27). The nearest held case is a collateral demand that stopped buying. On 28 January 2021 a clearing deposit requirement of about $3.7 billion led a broker to restrict purchases of heavily bought stocks ([[house-financial-services-2022-game-stopped]]).
- The step from forced cuts to lower prices is disputed even for funds without leverage. [[coval-2007-asset-fire-sales]] found price pressure in stocks shared by funds with large outflows. [[wardlaw-2020-flow-pressure]] shows that the usual measure contains the stock's own return, and that a cleaned measure leaves only a very small fall.
- An order-flow gauge said to have warned of the 2010 crash is disputed. [[andersen-2014-vpin-dispute]] finds that it reached no unusual extreme beforehand.

## Rival explanations
- Independent people responding to the same signal. Bad news reaches all holders at once. They all sell and all quote wider. Prices and liquidity fall together with no loop between them.
- Selection, not influence. Crashes are picked for study after the fact. Shocks that were absorbed are not written up, so the loop looks more common than it is.
- One large order. On the official account the 2010 event began with a single selling program. A big order in a thin market needs no cascade. Who moved first that day is contested (see Evidence).
- Crowd fear. The lay story is panic (see [[panic-myth]]). The mechanism here runs on constraints.

## Real example
The Flash Crash of 6 May 2010 in E-mini S&P 500 futures. Audit-trail data show a large automated sell program executed quickly, in a market whose depth had already shrunk. The most active intraday intermediaries kept to their usual pattern. The selling pressure was large and temporary. A failure of arbitrage between venues and alleged fake orders are the two held rival accounts of the cause. One day cannot show how often such days occur.

## How to use it
- Trading analysis: watch breadth, not speed. Simultaneous extreme moves in many assets are the condition under which liquidity supply failed in the data.
- Map who supplies liquidity and how they are funded. A shared lender is a shared exit.
- Forecasting: state probabilities conditional on breadth and leverage. The model does not give timing.
- This card describes mechanisms. It gives no instruction to buy or sell.
- Marketing and sales: one narrow parallel. Capacity that is ample for one customer at a time can fail when all arrive together.

## How it fails or backfires
- Reading every sharp fall as a spiral. Most isolated shocks are absorbed.
- Blaming fast traders by default. The multi-event evidence mostly points the other way.
- Assuming a rebound. A fall driven by news does not revert.

## Diagnostic questions
1. Is the stress in one asset or in many at once?
2. Who normally absorbs selling here, and how are they funded?
3. Did margins or collateral terms tighten as prices fell?
4. Is there one large order that explains the move without any loop?
5. Did news arrive that would make every holder sell independently?
6. Did prices recover once the selling ended?
