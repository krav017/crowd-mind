---
id: flash-crash-2010
type: case
title: "Flash Crash, 6 May 2010"
domain: markets
event_date: 2010-05-06
mechanisms: [liquidity-cascades, feedback-loops, limits-to-arbitrage]
sources: [cftc-sec-2010-flash-crash-findings, menkveld-2019-flash-crash-fragmented, andersen-2014-vpin-dispute, cftc-2015-sarao-spoofing-complaint, kirilenko-2017-flash-crash, brogaard-2018-hft-extreme-price-movements, brunnermeier-2009-market-funding-liquidity]
status: verified
author_agent: analyst
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Every time, percentage and count traced to a verified note. Two most load-bearing sources re-opened by the skeptic: the CFTC and SEC joint report PDF (2.5%, 55%, 2:32 p.m., 75,000 contracts, 4.1 billion dollars, 9%, more than 5% and over 6%, 27,000 and about 200 contracts, 2:45:28 pause of five seconds, over 20,000 trades in more than 300 securities at 60% or more, about 3%) and CFTC release 7156-15 (over two hours, close to 200 million dollars, contributed to conditions). The Menkveld and Andersen abstracts were re-read at OpenAlex."
    - "All three mechanisms are existing verified cards, linked in the body, graded contested on the card and labelled contested here. The feedback-loop link between churn and the volume-sized sell rule is marked as the analyst's inference. The funding form of the liquidity card is stated as not shown."
    - "Five rivals. The panic and fast-trader accounts are tested against the audit-trail study. The spoofing account is kept as an allegation from 2015 and is listed under what was not knowable in 2010."
  fixes:
    - "Replaced 'in 14 seconds' with the clock times 2:45:13 to 2:45:27 p.m. as printed in the report, which elsewhere calls the span 15 seconds."
    - "Replaced 'The seller knew its own rule ignored price' with a statement about the rule's design. No note records what the seller knew."
  open:
    - "The outcome of the Sarao case and the Aldrich, Grundfest and Laughlin paper are not in the library. The case says so. Request to librarian: add both."
---
## Timeline

Thing to explain: on one afternoon, United States stock index futures fell more than 5% in about four and a half minutes, the fall stopped, and hundreds of securities traded at prices far from their level twenty minutes earlier. Times are US Eastern. Figures are from [[cftc-sec-2010-flash-crash-findings]] unless another source is named.

- For over two hours before the drop: a layering program allegedly placed large sell orders in E-mini S&P 500 futures and cancelled most of them, adding close to $200 million of downward pressure ([[cftc-2015-sarao-spoofing-complaint]]; an allegation made in 2015).
- By 2:30 p.m.: the Dow was down about 2.5%. Buy-side depth in the E-mini had fallen 55% since morning.
- 2:32 p.m.: a mutual fund complex began selling 75,000 E-mini contracts, about $4.1 billion. Its algorithm targeted 9% of the prior minute's volume and ignored price and time.
- 2:41 to 2:45:27 p.m.: the E-mini fell more than 5%. The exchange-traded fund SPY fell more than 6%. High-frequency traders passed over 27,000 contracts among themselves between 2:45:13 and 2:45:27 p.m. and bought about 200 net.
- 2:45:28 p.m.: a five-second exchange pause stopped the fall.
- 2:40 to 3:00 p.m.: over 20,000 trades in more than 300 securities printed 60% or more away from their 2:40 prices. They were later cancelled.
- Close: indices ended about 3% down.

## Who moved first

It is contested. The 2010 report names one seller: a mutual fund complex using an automated program. Its order was large and its rule had no price limit. The 2015 complaint alleges that fake orders had already tilted the order book. The regulator says the conduct contributed to market conditions, not that it caused the crash. The case outcome is not in the library. A third reading asks why buyers elsewhere did not arrive ([[menkveld-2019-flash-crash-fragmented]]). In every account the first movers were programs following rules.

## Mechanisms that fired

**[[liquidity-cascades]]** (`contested`). The card says a fall feeds on itself when the traders who absorb selling lose the capital or the will to do so. Evidence here: depth was already down 55% before the large order began, and fast traders passed contracts to each other while absorbing almost none. If the card operated, stress should be broad, and the fall should end when trading stops. Both were seen: more than 300 securities were hit, and a five-second pause ended the futures fall. [[brogaard-2018-hft-extreme-price-movements]] fits: fast traders supply liquidity in single-stock moves and take it when many stocks move together. The margin loop of [[brunnermeier-2009-market-funding-liquidity]] was not shown. [[kirilenko-2017-flash-crash]] finds the most active intermediaries traded during the fall as they had before it. The capacity form of the card has a trace. The funding form has none.

**[[feedback-loops]]** (`contested`). The card says a positive loop enlarges a small push until a brake engages. Evidence here: the sell program sized itself on recent volume, not on price. Fast traders' churn raised volume without adding net buying. Higher volume would then call for more selling. This link is the analyst's inference from two facts in the summary; the library note does not state it. If a positive loop ran, the fall should accelerate and then stop at a brake, not at a price level. The market took the day until 2:30 p.m. to lose about 2.5%, then more than 5% in under five minutes. The pause was the brake. The card's market evidence is one laboratory experiment.

**[[limits-to-arbitrage]]** (`contested`). The card says traders who see a mispricing often cannot trade enough to remove it. Evidence here: a break in arbitrage between venues left the large seller dependent on one venue's buyers. The authors call their evidence suggestive. If the card operated, prices should drift far from value and snap back once capital returns. Trades 60% away from recent prices, later cancelled, match that. The official report instead treats cross-market arbitrageurs as buyers who carried selling pressure into stocks. The library does not reconcile the two.

## Rival explanations

- **Independent people responding to the same signal.** The market was already down about 2.5% before the sell program began. Holders may each have sold and quoted wider on the same news. The library does not record what that news was. Test: a fall on news does not revert. The close, about 3% down, was above the low implied by the spike, so part of the fall reverted. Common information can account for the day's loss, not for the spike.
- **Selection, not influence.** This day is studied because it was extreme. Absorbed shocks are not written up, and absorption is the usual result for isolated moves. One day gives no base rate.
- **One large order.** The official account. A big order in a thin market needs no cascade. Alive. It does not by itself explain broken trades in 300 securities.
- **Manipulation.** The spoofing allegation. Alive, untested: the one paper that assesses it could not be read.
- **The popular accounts: panic, or fast traders caused it.** No cited source measures fear; the programs followed fixed rules ([[panic-myth]] warns against the label). The audit-trail study finds fast traders did not change behaviour. Both weakened.

## What was foreseeable

- By 2:30 p.m. the fall in depth and the weak market were visible to participants.
- That liquidity can vanish suddenly was in the published theory by 2009.
- The sell program's rule ignored price by design. Its operator could have known that.

## What stayed unpredictable

- The minute, the depth of the fall and its spread to single stocks.
- The claim that an order-flow toxicity gauge warned in advance. [[andersen-2014-vpin-dispute]] finds the gauge reached no unusual extreme before the crash. The dispute is unresolved.
- That a five-second pause would be enough to stop it.
- The alleged spoofing, which became public five years later.

## Lessons

1. High volume is not liquidity. Watch depth and breadth, not speed ([[liquidity-cascades]]).
2. A rule that reacts to an outcome others also produce can form a positive loop; look for the brake before the event ([[feedback-loops]]).
3. Extreme prices can persist for minutes when the links between pools of buyers fail ([[limits-to-arbitrage-let-mispricing-persist]], `contested`).
4. Do not name a culprit from simultaneity. Sort common information from interaction first ([[tell-herding-from-common-information]]).
5. A market crash does not need fear. Constraints and rules can produce the same picture ([[panic-myth]], `contested`).

No instruction to buy or sell follows from this case.

## Sources

- [[cftc-sec-2010-flash-crash-findings]]: timeline and figures. Executive summary only.
- [[kirilenko-2017-flash-crash]]: audit-trail data; fast traders did not change pattern.
- [[menkveld-2019-flash-crash-fragmented]]: arbitrage breakdown. Abstract only.
- [[cftc-2015-sarao-spoofing-complaint]]: the spoofing allegation. Allegations only.
- [[andersen-2014-vpin-dispute]]: contests the early-warning claim.
- [[brogaard-2018-hft-extreme-price-movements]]: fast traders absorb isolated moves, not broad ones.
- [[brunnermeier-2009-market-funding-liquidity]]: theory.
