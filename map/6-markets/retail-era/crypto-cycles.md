---
id: crypto-cycles
type: model-card
title: Crypto cycles
branch: 6
grade: contested
sources: [liu-2021-risks-returns-cryptocurrency, kogan-2024-cryptos-different, griffin-2020-bitcoin-untethered, aliber-2023-manias-panics-crashes, shiller-2019-narrative-economics, greenwood-2019-bubbles-for-fama, da-2011-in-search-of-attention, cornelli-2023-crypto-shocks-retail-losses, benedetti-2021-digital-tulips, goetzmann-2015-bubble-investing, cftc-2021-tether-bitfinex-order, liu-2026-terra-luna-run, roos-2024-narratives-economics, hale-2018-futures-bitcoin-prices, goetzmann-2026-bubbles-booms-crashes]
related: [market-reflexivity, feedback-loops, minsky-kindleberger-anatomy, narrative-economics, attention-driven-trading, retail-herding, noise-traders, limits-to-arbitrage, trading-apps, finfluencers, meme-stocks, diffusion-of-innovations, sentiment-measures, collective-euphoria]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD: one changed bullet (Evidence, greenwood-2019) against the goetzmann-2026 note and the abstract opened today at api.openalex.org/works/doi:10.3386/w34903: a working paper on United States shares, abstract only; the 2019 industry findings repeated out of sample without being named; booms no reliable sign of a crash but of higher volatility; weight scoped to the 2019 finding on crash probability; no number added. The 2015 abstract re-opened: national markets, about 10% after a doubling. Same first author on the 2015 and 2026 papers (Crossref), so one unit, as the bullet says. None of the three is a crypto study: the Method sections of the three notes. Impact bullets L7 and L71 cured. Units 14 before and 14 after. Contested stands; both linked claims are contested today. Absence line tried by library grep: no held note with bitcoin, crypto, coin, token, Terra or Tether in its title is a replication, a meta-analysis or a large preregistered study. No instruction to buy or sell. wording_check --offline --cross: 0 prose hits.", verdict: pass}
o3_p8: {date: 2026-12-27, added: [goetzmann-2026-bubbles-booms-crashes], changed: "Evidence, greenwood-2019 bullet: the 2026 working paper is linked and named as a study of United States shares; the repeated findings are said to be unnamed; its weight is scoped to the 2019 finding on crash probability; the 2015 and 2026 counts are marked as one unit; the closing sentence covers all three stock studies"}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: cornelli-2023 (downloads follow price by about two months, almost three quarters above 20,000 dollars, large wallets down while small ones rise), benedetti-2021, goetzmann-2015, cftc-2021, liu-2026, roos-2024, hale-2018, and Wei 2018 as the griffin-2020 note records it. Replication and critique sections of all 14 notes, carryback at score 3, the crypto-cycle-2021 and bitcoin-bubble-2017 cases and the two linked ledger claims (contested today) read. Absence lines tried by library grep for bitcoin, crypto and token. No buy or sell instruction. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Evidence, Kogan bullet). Compared with the Method and Key findings of the kogan-2024-cryptos-different note (verified): eToro account data, the same traders contrarian in stocks and gold and momentum-like in cryptocurrencies. The card now says momentum-like, the note's word; no number is involved. Grade labels beside links equal the linked grades (validate.py: no label warning). How to use it states that no instruction to buy or sell follows. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  time-series momentum: The tendency of an asset's own past return to predict its next return with the same sign.
  network factor: A measure of user adoption of a cryptocurrency, such as growth in active users.
  stablecoin: A token designed to hold a fixed value against a currency, used to trade other tokens.
  momentum trader: A trader who buys after price rises and sells after price falls.
  contrarian trader: A trader who buys after price falls and sells after price rises.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all seven source notes; all verified: true after this batch. Re-fetched the abstracts of Liu and Tsyvinski 2021, Kogan 2024 and Griffin and Shams 2020 on OpenAlex: every statement matches; none gives magnitudes and the card records none. The Da 2011, Greenwood 2019, Aliber and Shiller statements match their verified notes."
    - "Grade contested stands: two crypto studies, neither a replication; independent momentum tests disagree; related ledger claims are contested."
    - "No retraction flags. Four rivals, ten sections, usable diagnostics. Inflated adoption counts are named as fabricated social proof. No buy or sell instruction; no timing claim."
  fixes:
    - "Red-team re-audit 2026-12-13: abstracts of Liu and Tsyvinski 2021, Kogan 2024, Griffin and Shams 2020, Da 2011 and Grobys and Sapkota 2019 re-fetched on OpenAlex; all statements match. Fix: the Detection line stated a disputed inference as fact; softened."
    - "Red-team re-audit 2026-12-13, second fix: the card called the momentum result disputed without saying that the null result uses a cross-coin test and the supporting study a time-series test; caveat added from the source note."
    - "Best counter-evidence: added the independent null result on cross-coin momentum (Grobys and Sapkota 2019) and the aggregate Tether tests (Wei 2018), both opened by the skeptic and now in the source notes. The card had stated momentum without its main challenge."
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): crypto-cycles, 1 row (reword)'
  opened:
  - 'Note kogan-2024-cryptos-different read (Method; Key findings): contrarian in stocks and gold; momentum-like in cryptocurrencies.'
  changes:
  - 'Evidence, Kogan bullet: one sentence reworded in my own words. The note says momentum-like, and the card now uses that word. No other change of meaning.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-27, added: [cornelli-2023-crypto-shocks-retail-losses, benedetti-2021-digital-tulips, goetzmann-2015-bubble-investing, cftc-2021-tether-bitfinex-order, liu-2026-terra-luna-run, roos-2024-narratives-economics, hale-2018-futures-bitcoin-prices], thin_lines_changed: 2, r2_sign34: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "greenwood-2019 bullet: both halves of the 2026 working paper, counted neither way"}}
---
## Claim
Cryptocurrency prices move in strong boom and bust cycles because retail traders treat a rising price as proof of future adoption, so attention, adoption and past returns feed each other until new buyers run out.

## Mechanism
1. A coin has no cash flows to anchor its price. Its value rests on how many people will use and hold it.
2. A price rise draws attention. Searches, posts and news follow the price.
3. Traders read the rise as a sign that wide adoption is more likely. This raises the price they expect later.
4. So they buy after rises. In stocks the same people buy after falls.
5. Buying lifts the price again. This is a loop from price to belief to price (see [[market-reflexivity]], [[feedback-loops]]).
6. A new-era story spreads with the price (see [[narrative-economics]]).
7. Few traders can bet against the rise at low cost (see [[limits-to-arbitrage]]).
8. The inflow of new buyers slows. The same rule now runs in reverse: falls lower expected adoption, and holders sell. The held data on 2022 do not show small holders doing this (see Best counter-evidence).

## Boundary conditions
- Applies to assets valued on expected adoption, with no earnings anchor.
- Needs a large share of retail, momentum-style traders.
- The two core studies cover a period when crypto prices mostly rose. The falls of 2022 are covered by a central-bank bulletin and one study of a single collapse.
- It gives no date for a top or a bottom.
- Concentrated holders or issuers can move prices without any crowd. Check supply before reading a rally as herding.

## Evidence
- [[liu-2021-risks-returns-cryptocurrency]]: asset-pricing study. Crypto returns load on measures of user adoption and not on production cost. Returns show strong time-series momentum. Proxies for investor attention forecast future returns. The abstract gives no coefficients.
- [[kogan-2024-cryptos-different]]: account data from the retail platform eToro. In stocks and gold these retail traders act as contrarians; in cryptocurrencies the same people follow a momentum-like strategy. Trader traits, fees and a taste for lottery-like assets do not explain the gap. The adoption-belief reading is the authors' conjecture. Beliefs were not measured.
- [[cornelli-2023-crypto-shocks-retail-losses]]: app and ledger data, not peer reviewed. Across 95 countries, growth in users of crypto exchange apps lagged rises in the bitcoin price by about two months on average. Almost three quarters of users downloaded an app when bitcoin was above $20,000. This supports entry after rises, from a second team and other data.
- [[benedetti-2021-digital-tulips]]: 2,390 token sales. Buyers earned 179% on average from sale price to first market price, and token prices were related to Twitter activity. Averages from a 2018 working paper that hide the spread and predate the later fall.
- [[da-2011-in-search-of-attention]]: in stocks, a search spike is followed by a 2-week price rise and a reversal within the year. Not a crypto result.
- [[greenwood-2019-bubbles-for-fama]]: in stock industries, a sharp run-up raises crash probability while average returns stay ordinary. [[goetzmann-2026-bubbles-booms-crashes]], a 2026 working paper on United States shares read in abstract only, says two things: the 2019 industry findings were repeated on data outside the sample, without saying which findings, and booms are no reliable sign of a crash but of higher volatility. Here it counts neither as a confirmation nor as a refutation of the 2019 finding on crash probability. [[goetzmann-2015-bubble-investing]] counts booms in national stock markets: after a doubling, the chance of giving back the gain was about 10%. It shares its first author with the 2026 paper, so those two are one unit. None of the three is a crypto study.
- [[aliber-2023-manias-panics-crashes]]: the eighth edition gives Bitcoin its own chapter within the mania stage pattern. Only chapter titles were read.

The crypto-specific studies have different teams and data. None is a replication, a meta-analysis or a large preregistered study. The ledger grades [[bubbles-are-identifiable-in-advance]] and [[retail-attention-herds-predict-poor-returns]] as contested. This card is graded contested.

## Best counter-evidence
[[griffin-2020-bitcoin-untethered]] traced blockchain flows in the 2017 boom. Purchases with the stablecoin Tether came after price falls and were followed by sizable rises in Bitcoin. The flow traced to one entity. Buying clustered just below round-number prices. The authors conclude that supply-side support fits better than demand from cash investors. If so, part of that boom was pushed by one actor. The finding is itself disputed. Entity labels rest on clustering rules, and a large real customer buying dips could leave a similar trace. One aggregate time-series study summarised in that note found that Tether issuance did not move later Bitcoin returns. A regulator later found that fiat reserves covered the tokens on only 27.6% of days in a 26-month sample from 2016 through 2018 ([[cftc-2021-tether-bitfinex-order]]). That bears on the backing, not on whether issuance moved the price.

The bust half of the loop fits the 2022 data poorly. In the days after the Terra and FTX shocks, bitcoin held in the largest wallets fell while holdings in small wallets rose ([[cornelli-2023-crypto-shocks-retail-losses]]). In the Terra collapse the largest holders ran first; small ones started almost two days later, and most of what they held was still there days into the run ([[liu-2026-terra-luna-run]]). Small holders were left behind or bought the fall. The run was set off by weak design and visible exits, not by a fading adoption story.

The momentum result is disputed too. A study of 143 coins over 2014 to 2018, summarised in [[liu-2021-risks-returns-cryptocurrency]], found no significant momentum payoffs. Its abstract does not state the design. If it ranked coins against each other, the usual test, it differs from the supporting study, which compares each coin with its own past, and the two results do not contradict each other directly. A 2025 paper recorded in the same note argues that crypto momentum returns vary so wildly that the measured premium may not be realisable. The momentum finding is not general.

On the story step, [[shiller-2019-narrative-economics]] concedes that narratives are hard to study scientifically. A story may spread because the price moved. A survey of the field adds that counting words finds topics, not stories ([[roos-2024-narratives-economics]]).

## Rival explanations
- Independent people responding to the same signal. Real adoption news, such as new users or new uses, reaches everyone at once. Traders may each update on it without copying anyone.
- Selection, not influence. People who open crypto accounts may be trend-followers by temperament. Comparing the same person across assets weakens this, but eToro users are one self-selected group, and the platform promotes copying.
- Supply-side price support, as above.
- One-sided markets. Bitcoin was easy to buy and hard to bet against until futures opened. The 2017 peak fell on 17 December, the day futures began on the larger exchange ([[hale-2018-futures-bitcoin-prices]]). That is one coincidence in time. Two later tests recorded in the note disagree on whether the futures played a part.
- Rational trend-following. If adoption has network effects, a price rise can carry real information. Momentum buying need not be an error.

## Real example
The 2017 Bitcoin boom. Prices rose steeply through the year. The Griffin and Shams study later found dip-timed stablecoin purchases from one entity inside that rise. The episode shows both readings at once: a crowd chasing price, and a concentrated buyer supporting it.

## How to use it
- Trading: retail flow amplifies crypto moves, where in stocks it often damps them. That raises the probability of long trends and sharp reversals. It gives no timing.
- Detection: dip-timed buying from one source and clustering just below round numbers are the patterns one study read as price support. That reading is disputed, so treat them as flags to check, not proof.
- Marketing: adoption counts are the proof this audience responds to. Report real, auditable user numbers. Inflated counts are fabricated social proof.
- No instruction to buy or sell follows from this card.

## How it fails or backfires
- In this account the loop has no brake on the way down: the belief that built the boom drives the bust. The 2022 data show small holders buying into falls instead.
- Past predictors were fitted to a short, rising sample. They may not survive later cycles or trading costs.

## Diagnostic questions
1. Do buyers cite the price rise itself as evidence of future adoption?
2. Are the same traders buying dips in stocks and chasing rises here?
3. Is measured user adoption growing, or only the price?
4. Do large purchases trace to a few entities, and are they timed after falls?
5. Does attention lead the price or follow it?
6. Who could bet against the move, and what stops them?
