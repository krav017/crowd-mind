---
id: crypto-cycles
type: model-card
title: Crypto cycles
branch: 6
grade: contested
sources: [liu-2021-risks-returns-cryptocurrency, kogan-2024-cryptos-different, griffin-2020-bitcoin-untethered, aliber-2023-manias-panics-crashes, shiller-2019-narrative-economics, greenwood-2019-bubbles-for-fama, da-2011-in-search-of-attention]
related: [market-reflexivity, feedback-loops, minsky-kindleberger-anatomy, narrative-economics, attention-driven-trading, retail-herding, noise-traders, limits-to-arbitrage, trading-apps, finfluencers, meme-stocks, diffusion-of-innovations, sentiment-measures, collective-euphoria]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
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
8. The inflow of new buyers slows. The same rule now runs in reverse: falls lower expected adoption, and holders sell.

## Boundary conditions
- Applies to assets valued on expected adoption, with no earnings anchor.
- Needs a large share of retail, momentum-style traders.
- The evidence comes from a period when crypto prices mostly rose.
- It gives no date for a top or a bottom.
- Concentrated holders or issuers can move prices without any crowd. Check supply before reading a rally as herding.

## Evidence
- [[liu-2021-risks-returns-cryptocurrency]]: asset-pricing study. Crypto returns load on measures of user adoption and not on production cost. Returns show strong time-series momentum. Proxies for investor attention forecast future returns. The abstract gives no coefficients.
- [[kogan-2024-cryptos-different]]: account data from the retail platform eToro. In stocks and gold these retail traders act as contrarians; in cryptocurrencies the same people follow a momentum-like strategy. Trader traits, fees and a taste for lottery-like assets do not explain the gap. The adoption-belief reading is the authors' conjecture. Beliefs were not measured.
- [[da-2011-in-search-of-attention]]: in stocks, a search spike is followed by a 2-week price rise and a reversal within the year. Not a crypto result.
- [[greenwood-2019-bubbles-for-fama]]: in stock industries, a sharp run-up raises crash probability while average returns stay ordinary. A later working paper disputes the crash result. Not a crypto study.
- [[aliber-2023-manias-panics-crashes]]: the eighth edition gives Bitcoin its own chapter within the mania stage pattern. Only chapter titles were read.

The two crypto-specific studies have different teams and data. Neither is a replication, a meta-analysis or a large preregistered study. The ledger grades [[bubbles-are-identifiable-in-advance]] and [[retail-attention-herds-predict-poor-returns]] as contested. This card is graded contested.

## Best counter-evidence
[[griffin-2020-bitcoin-untethered]] traced blockchain flows in the 2017 boom. Purchases with the stablecoin Tether came after price falls and were followed by sizable rises in Bitcoin. The flow traced to one entity. Buying clustered just below round-number prices. The authors conclude that supply-side support fits better than demand from cash investors. If so, part of that boom was pushed by one actor. The finding is itself disputed. Entity labels rest on clustering rules, and a large real customer buying dips could leave a similar trace. One aggregate time-series study summarised in that note found that Tether issuance did not move later Bitcoin returns.

The momentum result is disputed too. A study of 143 coins over 2014 to 2018, summarised in [[liu-2021-risks-returns-cryptocurrency]], found no significant momentum payoffs when coins are ranked against each other. That test differs from the one in the supporting study, which compares each coin with its own past. The two results do not contradict each other directly, but they show the momentum finding is not general.

On the story step, [[shiller-2019-narrative-economics]] concedes that narratives are hard to study scientifically. A story may spread because the price moved.

## Rival explanations
- Independent people responding to the same signal. Real adoption news, such as new users or new uses, reaches everyone at once. Traders may each update on it without copying anyone.
- Selection, not influence. People who open crypto accounts may be trend-followers by temperament. Comparing the same person across assets weakens this, but eToro users are one self-selected group, and the platform promotes copying.
- Supply-side price support, as above.
- Rational trend-following. If adoption has network effects, a price rise can carry real information. Momentum buying need not be an error.

## Real example
The 2017 Bitcoin boom. Prices rose steeply through the year. The Griffin and Shams study later found dip-timed stablecoin purchases from one entity inside that rise. The episode shows both readings at once: a crowd chasing price, and a concentrated buyer supporting it.

## How to use it
- Trading: retail flow amplifies crypto moves, where in stocks it often damps them. That raises the probability of long trends and sharp reversals. It gives no timing.
- Detection: dip-timed buying from one source and clustering just below round numbers are the patterns one study read as price support. That reading is disputed, so treat them as flags to check, not proof.
- Marketing: adoption counts are the proof this audience responds to. Report real, auditable user numbers. Inflated counts are fabricated social proof.
- No instruction to buy or sell follows from this card.

## How it fails or backfires
- The loop has no brake on the way down. The belief that built the boom drives the bust.
- Past predictors were fitted to a short, rising sample. They may not survive later cycles or trading costs.

## Diagnostic questions
1. Do buyers cite the price rise itself as evidence of future adoption?
2. Are the same traders buying dips in stocks and chasing rises here?
3. Is measured user adoption growing, or only the price?
4. Do large purchases trace to a few entities, and are they timed after falls?
5. Does attention lead the price or follow it?
6. Who could bet against the move, and what stops them?
