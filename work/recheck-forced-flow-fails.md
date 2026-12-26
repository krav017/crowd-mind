# Forced-flow re-sign (phase 8, step 4b): no fails

Date: 2026-12-26. Reviewer: skeptic. Diff base: `f7afa23`. Owner's record: `forced_flow_fix_p8`. My record: `skeptic_forced_flow_p8`.

| file | verdict | status |
|---|---|---|
| mind/03-mechanism-selector.md | minor | verified |
| mind/05-forecasting-protocol.md | minor | verified |
| synthesis/unified-model.md | minor | verified |
| mind/playbooks/detect-capitulation.md (twin) | minor | verified, kept |
| map/6-markets/microstructure/forced-selling.md (twin) | minor | verified, kept |
| applications/trading/crowd-patterns-in-markets.md (twin) | minor | verified, kept; `last_checked` left at 2026-12-13, one row read |

No file failed. No correction is owed by an owner.

## What was opened

- Cards `forced-selling` and `short-squeezes`.
- Notes: coval-2007-asset-fire-sales, wardlaw-2020-flow-pressure, allen-2021-volkswagen-short-squeeze, schultz-2024-short-squeezes, sec-2021-gamestop-staff-report, welch-2022-robinhood-crowd, house-financial-services-2022-game-stopped, brown-2022-crowded-trades, cai-2019-bond-herding, richardson-2013-stock-market-crash-1929, kirilenko-2017-flash-crash, liu-2026-terra-luna-run, cornelli-2023-crypto-shocks-retail-losses, barroso-2022-crowding-momentum, mitchell-2002-limited-arbitrage.
- Abstracts fetched again: Wardlaw and Schultz at OpenAlex; the Coval and Allen working papers at Crossref. No retraction flag.
- SEC staff report PDF fetched again at sec.gov, printed pp. 25-26 read. Staff say covering likely contributed to price rises in some discrete periods (p. 25) and that buying by short holders was a minor share of all buying (p. 26).
- Case `gamestop-2021` (Timeline, Who moved first, the short-squeezes and liquidity-cascades paragraphs, counter-account).
- Grep of library, map and cases for margin call, fire sale, liquidation, deleveraging, forced sale, forced closure, short covering, squeeze, price pressure, price impact and leverage.

## The three "not measured" lines

- Margin calls forcing leveraged holders to sell: stands. No note, card or case holds a data study of it.
- A size for the price rise from covering: stands. Neither squeeze note gives one, and no case does.
- A margin call dated before holders' sales: did not stand as written. See fix 2 below.

## Fixes made in place (wording only; W34: a second key may want to read fixes 1 and 2)

1. All three part 1 files. "the one data study on the card" became "the one data study of forced sales on the card". The `forced-selling` card also cites welch-2022-robinhood-crowd, a holdings study the card uses as a negative case. It is a data study on the card, but not a study of forced sales. The count is now exact.
2. Synthesis, section 6. "no case dates a margin call ahead of sales by holders" became "no case dates a margin call on holders ahead of their sales". The GameStop case dates clearing margin calls on brokers on 27 and 28 January, ahead of the fall. Section 9 already says that margin event fell on brokers. Section 6 now says the same.
3. Synthesis, link 7, case test. "Short covering added to the price" became "Short covering likely added to the price". The case, SEC p. 25 and section 6 all carry "likely".
4. detect-capitulation, step 3. "the one measured case, fund outflows" became "the one measured case of forced selling on the card, fund outflows".
5. forced-selling card, How to use it. "but it is untested in this library" became "but forced selling by such holders is untested in this library".
6. Trading manual, line 87. "The leveraged case is untested in the library" became "Forced selling by leveraged holders is untested in the library".

## Noted for owners, no change made

- `forced-selling` card, Evidence, count line: "The library holds one empirical study and one critique of its method". It is unscoped ("of forced sales" is meant) and sits above the Welch paragraph on the same card. Three notes name this card under "Cards that depend on it" without being cited by it: brown-2022-crowded-trades, kirilenko-2017-flash-crash and cftc-sec-2010-flash-crash-findings. None is a study of forced sales, so the line holds when scoped. For the theorist.
- `short-squeezes` card words its base as "one case study, one lending-market study and theory". mind/03 and mind/05 list the two data studies and leave out "theory". The list is incomplete, not wrong. Left.
- coval-2007 also covers funds with large inflows, which buy. The three files describe it under forced selling only. That is how the card uses it. Left.
- `mind/02-diagnostic-questions.md`, question 34, carries "untested in th..." for the leveraged case. The earlier skeptic passed it. Not in this list; not re-read.
- Not read: the full texts of Coval, Wardlaw, Allen and Schultz (abstracts only, as the notes say). SEC report pages other than 25-26.
