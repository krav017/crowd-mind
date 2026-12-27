---
id: short-squeezes
type: model-card
title: Short squeezes
branch: 6
grade: contested
sources: [brunnermeier-2005-predatory-trading, allen-2021-volkswagen-short-squeeze, schultz-2024-short-squeezes, shleifer-1997-limits-of-arbitrage, gromb-2010-limits-of-arbitrage, lamont-2003-carve-outs, battalio-2006-options-bubble, muravyev-2025-anomalies-short-sale-costs, sec-2021-gamestop-staff-report]
related: [forced-selling, liquidity-cascades, positioning-and-crowding, limits-to-arbitrage, meme-stocks, retail-herding, trading-apps, noise-traders, feedback-loops]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: muravyev-2025 (borrow fees take the average anomaly return from 0.14% to -0.01% a month) and sec-2021 (short covering a small share of buy volume, sustained buying by people with a positive view), beside the older Volkswagen and base-rate lines (allen-2021, schultz-2024). Replication and critique sections of all 9 notes, carryback at score 3, the sibling microstructure and meme-stocks cards and the linked ledger claim (contested today) read. Absence line on replication and meta-analysis tried by library grep for squeeze. No buy or sell instruction. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Best counter-evidence, base-rate bullet). Compared with the Thesis and Key findings of the schultz-2024-short-squeezes note (verified, abstract only): a squeeze in the strict sense starts with a lender's recall and is very unlikely for most stocks; no percentage in the note and none in the card. Grade labels beside links equal the linked grades (validate.py: no label warning). How to use it states that the card gives no instruction to buy or sell. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  short sale: Selling a borrowed share in order to buy it back later at a lower price.
  short squeeze: A forced early closing of short positions that pushes the price up.
  share recall: A lender's demand for the return of shares it has lent to a short seller.
  hard-to-borrow stock: A stock with few shares available to lend and a high lending fee.
  free float: The shares of a company that are available for public trading.
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "all cited source notes opened; abstracts of the load-bearing sources re-fetched; grade contested confirmed (no replication or meta-analysis, theory plus single studies)"
    - "claim narrowed to what the recall-only base-rate study shows; added the 2025 prevalence study to counter-evidence and adjusted the base-rate line in How to use it; reworded Volkswagen phrases close to the abstract"
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): short-squeezes, 1 row (reword)'
  opened:
  - 'Note schultz-2024-short-squeezes read (Thesis; Key findings).'
  changes:
  - 'Best counter-evidence, base-rate bullet: one sentence reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-27, added: [muravyev-2025-anomalies-short-sale-costs, sec-2021-gamestop-staff-report], thin_lines_changed: 1}
---
## Claim
When short sellers are forced to buy back shares at the same time, their buying lifts the price and forces more of them out, but the base-rate study held here, which covers recall-driven squeezes only, finds this very unlikely outside the hardest-to-borrow stocks.

## Mechanism
1. Short sellers borrow shares and sell them. Their loss grows as the price rises and has no ceiling.
2. A trigger arrives. It is a share recall with no replacement loan, a sharp price rise that raises margin, or news that shrinks the shares available.
3. The short seller must buy to close. The purchase carries no view about value.
4. Few shares are for sale, so the buying lifts the price.
5. The higher price raises losses and margin for the remaining shorts. More of them must buy. The loop is [[forced-selling]] with the signs reversed.
6. Traders who know the shorts are trapped can buy first and sell to them later. This is my reading of the predatory model, which is stated for forced sellers.
7. The squeeze ends when the shorts are out or new shares reach the market. The price then loses its support.

## Boundary conditions
- Needs scarce lendable shares or a small free float. Short interest alone says little.
- Needs shorts who cannot wait: recalled loans, margin limits or risk limits.
- Rare in most stocks. Material in the hardest to borrow.
- Weaker where options allow cheap synthetic shorts.
- Deliberate cornering to trap shorts is manipulation. It is described here only for detection.

## Evidence
- [[brunnermeier-2005-predatory-trading]]: the founding logic. When a trader must exit, others trade the same way first and reverse later. Prices overshoot. Theory, no data.
- [[allen-2021-volkswagen-short-squeeze]]: a case study with hand-collected data. A surprise disclosure by a large holder on 26 October 2008 set off a squeeze that damaged price efficiency. One event.
- [[schultz-2024-short-squeezes]]: share recalls and forced closures in the stock lending market. In the hardest-to-borrow stocks squeezes are not rare. Their costs cut the returns to shorting significantly. Squeezed shorts are forced out before the price falls and miss those gains. The abstract gives no percentages.
- [[shleifer-1997-limits-of-arbitrage]] and [[gromb-2010-limits-of-arbitrage]]: squeeze risk is one cost that keeps traders from correcting overpricing.
- [[lamont-2003-carve-outs]]: technology carve-outs, 1998 to 2000, where shorting the overpriced share was costly or impossible.
- [[muravyev-2025-anomalies-short-sale-costs]]: how concentrated the hazard's home is. High borrow fees cover 12% of stock-dates across 162 anomalies. Average anomaly returns of 0.14% a month before fees become -0.01% after them. It studies borrow costs, not squeezes.
- [[sec-2021-gamestop-staff-report]]: the best-known modern episode, GameStop in January 2021. Short interest reached 122.97% of the float. Covering by short sellers coincided with the run from 22 January but was a small share of all buying. Staff found no evidence of a gamma squeeze. A staff report on one event.

The base on squeezes themselves is one case study, one lending-market study, one official report on a second event, and theory. There is no replication or meta-analysis. The grade is contested. No ledger claim covers squeezes directly. The related claim [[limits-to-arbitrage-let-mispricing-persist]] is graded contested.

## Best counter-evidence
- The most famous squeeze was mostly something else. SEC staff conclude that sustained buying by people with a positive view, not covering, kept GameStop's price high for weeks ([[sec-2021-gamestop-staff-report]]). The forced buying was an episode inside a larger buying wave.
- [[schultz-2024-short-squeezes]] is also the base-rate check. Most stocks face a very low chance of a recall-driven squeeze. The hazard is concentrated, not general. The definition is narrow: squeezes that begin with a lender's recall, not with a price rise.
- [[battalio-2006-options-bubble]]: at the height of the internet boom, option-implied prices matched stock prices and shorting through options was cheap. This conflicts with the shorting costs inferred in the carve-out study.
- The base rate depends on the definition. Allen, Haas, Pirovano and Tengulov (Journal of Banking & Finance, 2025, DOI 10.1016/j.jbankfin.2025.107436; abstract opened at OpenAlex, no note yet) measure squeezes set off by sharp price rises as well as by recalls. Single stock-day squeezes are rare and short. Yet 9.9% of United States stocks have a price-driven squeeze in a quarter and 8.7% a recall-driven one. That paper has no note in the library yet and shares three authors with the Volkswagen study.
- The base rate also depends on the population. The [[schultz-2024-short-squeezes]] note records a 2025 study (Stice-Lawrence, Wong and Zhao, Journal of Accounting Research; abstract only, no source note) that estimates a squeeze after 15% of public short-selling attacks.
- The Volkswagen case is a single extreme event. The manipulation reading is the authors' argument and not a court finding.

## Rival explanations
- Independent people responding to the same signal. Good news arrives. New buyers and covering shorts both act on it. The price rise is repricing, and the covering is a side effect.
- Selection, not influence. The squeezes people remember are the extreme ones. Heavily shorted stocks that simply fell are forgotten, so short interest looks like a better predictor than it is.
- Coordinated retail buying. A crowd buys for its own reasons, and shorts are incidental (see [[meme-stocks]] and [[retail-herding]]).

## Real example
Volkswagen, October 2008. On 26 October Porsche announced a plan to take control of the company that few had expected. A short squeeze followed. Volkswagen was for a short time the world's most valuable listed company. [[allen-2021-volkswagen-short-squeeze]] documents that prices stopped carrying information while the squeeze lasted. The authors argue that it was a deliberate manipulation aimed at keeping Porsche solvent. That is their reading.

## How to use it
- Trading analysis: start from the base rate, which is very low for recall-driven squeezes in most stocks and higher when price-driven squeezes are counted. Raise the estimate only for hard-to-borrow names with scarce float.
- Judge squeeze risk from borrow conditions and float, not from short interest alone.
- A surprise disclosure by a large holder is the documented trigger.
- This card describes mechanisms and probabilities. It gives no instruction to buy or sell.
- Marketing and sales: not relevant.
- Detection: a campaign urging a crowd to squeeze a stock makes a claim about other people's constraints. Ask for evidence that the constraint exists.

## How it fails or backfires
- Predicting a squeeze from high short interest. Most heavily shorted stocks are not squeezed.
- Joining late. When the shorts are out, forced buying stops.
- Calling every sharp rise a squeeze. Many are news.
- Organising a squeeze can cross into manipulation.

## Diagnostic questions
1. How hard is the stock to borrow, and how much of the float is free?
2. Are shorts being forced, by recalls or margin, or are they choosing to cover?
3. Did news arrive that would justify a higher price by itself?
4. Did a large holder disclose a stake that removed shares from the market?
5. Can shorts hedge through options or wait for new shares?
6. Did the price fall back once covering ended?
