---
id: forced-selling
type: model-card
title: Forced selling
branch: 6
grade: contested
sources: [shleifer-1992-liquidation-values, coval-2007-asset-fire-sales, wardlaw-2020-flow-pressure, brunnermeier-2005-predatory-trading, brunnermeier-2009-market-funding-liquidity, stein-2009-sophisticated-investors, shleifer-1997-limits-of-arbitrage, welch-2022-robinhood-crowd, cai-2019-bond-herding, brown-2022-crowded-trades, house-financial-services-2022-game-stopped]
related: [liquidity-cascades, short-squeezes, positioning-and-crowding, limits-to-arbitrage, institutional-herding, retail-herding, noise-traders, feedback-loops, minsky-kindleberger-anatomy]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: cai-2019 (bond herding), brown-2022 (crowded exposure and losses under stress, sales not observed), house-financial-services-2022 (deposit demand and restrictions), beside the older coval-2007 and wardlaw-2020 pair. Replication and critique sections of all 11 notes, carryback at score 3, the three sibling microstructure cards and the ledger claim limits-to-arbitrage-let-mispricing-persist (contested today) read. Absence line on leveraged holders re-run by library grep for margin, forced sale, fire sale, liquidation and deleveraging: still true. No buy or sell instruction. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Best counter-evidence, Welch paragraph). Compared with the Key findings of the welch-2022-robinhood-crowd note (verified): users increased their holdings during the March 2020 bear market, read as no collective panic and no wave of margin calls. Month, direction and the author's reading unchanged. Grade labels beside links equal the linked grades (validate.py: no label warning). How to use it states that the card gives no instruction to buy or sell. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_forced_flow_p8: {date: 2026-12-26, checked: "Twin check of one sentence, How to use it, first bullet, after the forced-flow fails in mind/03 and mind/05; no other line re-read. The card is about forced selling only, and its Best counter-evidence already scopes the absence: no data study of leveraged holders facing margin calls. Absence re-run by grep of library, map and cases for margin call, fire sale, liquidation, deleveraging, forced sale and leverage: no data study of forced sales by leveraged holders; welch-2022-robinhood-crowd is a holdings study read as no wave of margin calls, not a test of that case. True as scoped to forced selling; the scope was not in the sentence, and the library holds studies of leveraged short sellers forced to buy (allen-2021-volkswagen-short-squeeze, schultz-2024-short-squeezes). Words changed, no substance: but it is untested in this library became but forced selling by such holders is untested in this library. Grade and status unchanged. wording_check --offline --cross: 0 prose hits.", verdict: minor}
glossary:
  fire sale: A sale made under compulsion at a price below what the asset fetches in calm conditions.
  natural buyer: A holder who values an asset most because it knows or uses that asset best.
  flow pressure: A measure of how much a stock is traded by funds that face large investor inflows or outflows.
  redemption: A withdrawal of money from a fund by its investors.
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "all cited source notes opened; abstracts of the load-bearing sources re-fetched; grade contested confirmed (no replication or meta-analysis, theory plus single studies)"
    - "reworded one phrase close to the Wardlaw abstract"
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): forced-selling, 1 row (reword)'
  opened:
  - 'Note welch-2022-robinhood-crowd read (Method; Key findings).'
  changes:
  - 'Best counter-evidence, Welch paragraph: one sentence reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-27, added: [cai-2019-bond-herding, brown-2022-crowded-trades, house-financial-services-2022-game-stopped], thin_lines_changed: 2}
---
## Claim
When holders must sell for reasons unrelated to the asset, and the usual buyers are constrained at the same moment, the price falls below its calm-market level until fresh capital arrives.

## Mechanism
1. A holder loses the choice to wait. The cause is a redemption, a margin call, a risk limit or a debt deadline.
2. The holder sells what it has. The sale carries no news about the asset.
3. The natural buyers hold similar assets and face the same shock. They are short of cash too.
4. The asset goes to outsiders who know it less well. They demand a discount.
5. Other traders may see the sale coming. They sell first and buy back later, which deepens the fall (see [[brunnermeier-2005-predatory-trading]]).
6. The lower price marks down every other holder. Some of them now hit their own limits (see [[liquidity-cascades]]).
7. If the discount was a pure pressure effect, the price recovers when the selling stops. A recovery is the signature. No recovery means the fall was news.

## Boundary conditions
- Strongest when holders are leveraged, similar and funded by the same lenders.
- Strongest in specialised or thinly traded assets with few outside buyers.
- Weak for unlevered funds in large, liquid stocks. There the measured effect is small.
- Fails when unconstrained buyers stand ready. Deep markets absorb one seller.
- A manager who chooses to sell on bad news is not a forced seller.

## Evidence
- [[shleifer-1992-liquidation-values]]: the founding model. The seller's loss is set by the buyers' constraints. Distress is shared within an industry, so the best buyers are absent when needed. Theory, no data.
- [[coval-2007-asset-fire-sales]]: mutual fund holdings and flows, 1980 to 2003. Funds with large outflows cut positions. Stocks held in common by such funds show price pressure. Traders on the other side earn returns for supplying liquidity. Flow-driven trades are predictable. The abstract gives no effect sizes.
- [[cai-2019-bond-herding]]: institutions in United States corporate bonds. Selling herds are followed by large price drops that later reverse, the signature named in step 7. The effect is worst in risky, small and illiquid bonds and in the financial crisis. The study measures selling together, not selling under force. Fund outflows or a downgrade can produce the same pattern. Abstracts only.
- [[brunnermeier-2009-market-funding-liquidity]], [[stein-2009-sophisticated-investors]] and [[shleifer-1997-limits-of-arbitrage]]: theory. Rising margins force sales, private leverage harms other holders, and arbitrage capital can fail when gaps are widest.

The library holds one data study of forced fund trades, one critique of its method with a source note, a second critique without one, and one study of a neighbouring pattern in bonds. It holds no replication or meta-analysis. The grade is contested. The related ledger claim [[limits-to-arbitrage-let-mispricing-persist]] is also graded contested.

## Best counter-evidence
[[wardlaw-2020-flow-pressure]] is the strongest. The standard flow-pressure measure, used by the papers that built on the 2007 design, contains the stock's own return in the same quarter. It partly measures the thing it is meant to explain. With that component removed, outflows are followed by only a very small quarterly decline. No later reversal appears, and a reversal is what a temporary discount should leave. Many published results that used the measure no longer hold.

A second critique has no source note; the [[coval-2007-asset-fire-sales]] note records its abstract. Berger (Journal of Financial and Quantitative Analysis, 2023) shows that flow-based designs assume managers sell in proportion to portfolio weights. They do not. In the author's simulations the resulting bias doubles the estimated coefficients.

The critique has limits. It tests one measure, in equity mutual funds, at quarterly frequency. It does not test leveraged holders facing margin calls. The library has no data study of that case (searched: library notes for margin call, fire sale, liquidation and leverage, 2026-12-27). Two held sources come near it. [[brown-2022-crowded-trades]] finds that hedge funds with more exposure to crowded stocks lose more when their industry is under stress; its abstract does not observe the sales or the margin calls. Its note also records an earlier study on similar data that found no reversal even in extreme stress. In January 2021 a clearing deposit demand of about $3.7 billion led a broker to restrict buying ([[house-financial-services-2022-game-stopped]]). That is a collateral shock that stopped purchases, not a forced sale.

[[welch-2022-robinhood-crowd]] adds a negative case. During the market fall of March 2020, Robinhood users added to their positions. The author reads this as no wave of margin calls. A sharp fall does not prove forced selling.

## Rival explanations
- Independent people responding to the same signal. Bad news about a firm makes funds sell and makes fund investors withdraw. Sales and price falls then share a cause. This is the core of the Wardlaw critique.
- Selection, not influence. Funds that suffer outflows chose weak stocks. Those stocks would have fallen anyway.
- Voluntary herding. Managers sell because peers sell, with no constraint binding (see [[institutional-herding]]).

## Real example
United States equity mutual funds, 1980 to 2003. [[coval-2007-asset-fire-sales]] reported that stocks shared by funds under heavy outflows came under price pressure and that buyers earned returns for stepping in. [[wardlaw-2020-flow-pressure]] later showed that the measure used by the follow-on literature was contaminated by the stocks' own returns. The record is now both an example of the mechanism and a warning about its measurement.

## How to use it
- Trading analysis: separate two cases before estimating risk. Unlevered funds meeting redemptions is the weak case. Leveraged holders with a common lender is the strong case in theory, but this library holds no direct data test of forced selling by such holders.
- A known, large, constrained position is exposed. Others have a reason to trade against it.
- Use reversal as the test. State in advance what recovery would look like and by when.
- This card describes mechanisms and probabilities. It gives no instruction to buy or sell.
- Marketing and sales: limited use. A clearance sale with a real, stated reason is the honest parallel. A false deadline is out of scope.

## How it fails or backfires
- Calling every sharp fall a fire sale. Most falls carry news.
- Assuming a rebound. A discount with no forced seller behind it does not revert.
- Stepping in early. Forced sellers can keep selling, and the buyer can become the next one.

## Diagnostic questions
1. Who is selling, and can they wait? Name the constraint: redemption, margin, risk limit or deadline.
2. Are the natural buyers hit by the same shock at the same time?
3. Did any news about the asset arrive? Would unconstrained holders also sell on it?
4. Is the selling predictable to others, and are they trading ahead of it?
5. Does the pressure measure contain the asset's own return?
6. Did the price recover after the selling stopped?
