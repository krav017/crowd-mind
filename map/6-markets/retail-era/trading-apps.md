---
id: trading-apps
type: model-card
title: Trading apps and gamification
branch: 6
grade: contested
sources: [barber-2002-online-investors, kalda-2021-smartphone-investing, chapkovski-2025-gamified-risk-taking, barber-2022-attention-induced-trading, eaton-2022-brokerage-outages, welch-2022-robinhood-crowd, barber-2008-all-that-glitters, barber-2024-resolving-paradox, da-2011-in-search-of-attention, cornelli-2023-crypto-shocks-retail-losses, gargano-2018-pay-attention, kelley-2013-how-wise-are-crowds, boehmer-2021-tracking-retail, ardia-2025-revisiting-retail-order-imbalance, jones-2025-retail-trading-china, barber-2009-retail-trades-move-markets]
related: [attention-driven-trading, retail-herding, meme-stocks, finfluencers, crypto-cycles, noise-traders, attention-economy, engagement-ranking, heuristics-and-biases, dual-process-thinking, feedback-loops, liquidity-cascades]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f. Sign-6 fail cured. Abstracts of Barber and Odean 2002 and Choi, Laibson and Metrick 2000 opened today at OpenAlex: lower frictions do not explain the switchers' result, overconfidence can; two 401(k) plans doubled trading frequency after 18 months of web access. barber-2009 line matches its note; five notes share the Barber and Odean team. The line that no held note reports more total trading from a phone app was tried by grep over the library notes on apps and phones: it holds. Judgement asked by the owner: the Claim may stand at contested, because the grade paragraph and mechanism step 1 say what the raise-trading half rests on. Rule 7: no instruction to buy or sell. Carryback at score 3: no candidate left. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  gamification: Game-style features, such as badges, prompts and animations, added to a product that is not a game.
  digital nudge: A screen element built to push the user toward one action without removing other options.
  lottery-type asset: An asset with a low price, high volatility and a small chance of a very large gain.
  brokerage outage: A period when one broker's platform is down and its clients cannot trade.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; all verified: true after this batch. Re-fetched the abstracts of Barber and Odean 2002, Kalda 2021 and Chapkovski 2025 on OpenAlex: 1,607 investors, 2% and 3% a year, 605 participants and 56% match. The -4.7% figure is in the verified note barber-2022-attention-induced-trading."
    - "Grade contested stands: no replication, meta-analysis or large preregistered study; four of eight sources are one team; ledger claim retail-attention-herds-predict-poor-returns is contested."
    - "No retraction flags. Welch 2022 and the Kalda versus Chapkovski disagreement are stated fairly. Four rivals, ten sections, usable diagnostics, no buy or sell instruction, no text close to a source."
  fixes:
    - "Evidence: 'Three notes share one research team' corrected to four (Barber 2002, 2008, 2022, 2024)."
    - "How to use it: the sentence claiming disclosure 'reaches the users most affected' was untested; replaced with a statement that it is untested."
    - "Evidence: one sentence added on the independent 401(k) study now summarised in the Barber 2002 note."
    - "Red-team re-audit 2026-12-13, verdict minor. Abstracts of Barber 2002, Kalda 2021, Chapkovski 2025, Barber 2022, Welch 2022 and Choi 2000 re-fetched; 1,607, 2%, 3%, 605, 56% and -4.7% match. The Eaton abstract could be opened only in part. Fixed: the Real example said an outage removes the interface; it removes the users too, so the caveat was added."
    - "Second red-team re-audit 2026-12-13, verdict minor. Abstracts of all eight sources and Choi 2000 re-fetched (OpenAlex; Eaton 2022 in full on EconPapers); 1,607, 2%, 3%, 605, 56%, -4.7% and the outage signs match. Fixed: the boundary line on apps that display movers was stated as a measured result; no cited source compares apps, so it is now marked as an expectation."
carryback_p8: {date: 2026-12-27, added: [da-2011-in-search-of-attention, cornelli-2023-crypto-shocks-retail-losses, gargano-2018-pay-attention, kelley-2013-how-wise-are-crowds, boehmer-2021-tracking-retail, ardia-2025-revisiting-retail-order-imbalance, jones-2025-retail-trading-china], thin_lines_changed: 3, r2_sign6: {date: 2026-12-27, added: [barber-2009-retail-trades-move-markets], thin_lines_changed: 0, changed: "the 2002 authors' own finding that lower costs, speed and ease did not explain the extra trading now stands in the Evidence, in mechanism step 1 and in the lower-cost rival, with the 401(k) web-channel study beside it, so the friction evidence is described as split; the grade paragraph says that no held study measures the total amount of trading on a phone app"}}
---
## Claim
Trading apps that make orders effortless and show users what is moving raise trading and risk-taking, and they point many inexperienced users at the same few stocks at the same time.

## Mechanism
1. Friction falls. An order takes a few taps. Whether this alone makes people trade more is disputed (see the first item under Evidence).
2. The screen sets the menu. Lists of popular or fast-moving stocks fill the short list of names a user considers (see [[attention-driven-trading]]).
3. Game-style prompts reward activity and holding of volatile assets. They speak to fast, intuitive thinking (see [[dual-process-thinking]]).
4. Users with little experience react most. They have fewer rules of their own to set against the prompt.
5. Many users see the same list. Their buying lands on the same names on the same day. See [[retail-herding]].
6. Concentrated buying lifts the price briefly and moves the stock up the list (see [[feedback-loops]]).
7. Attention fades and the price pressure fades with it.

## Boundary conditions
- Strongest for new investors with low financial literacy.
- Expected to be strongest on apps that display movers and popularity, since a plain order screen lacks steps 2 and 5. No source here compares apps with and without such lists.
- Applies to extreme, crowded buying days. It does not describe the average holding of app users.
- The effect of the phone and the effect of game design are separate. Evidence for each differs.

## Evidence
- [[barber-2002-online-investors]]: the founding result, from the web and not from phone apps. 1,607 clients of a United States broker moved from phone to online orders in the 1990s. Before the switch they beat the market by more than 2% a year. After it they traded more and trailed by more than 3% a year. The authors report that lower costs, faster execution and easier access did not explain the change. They point to overconfidence after good results. An independent study of two 401(k) plans, summarised in that note, points the other way on friction: 18 months after a web channel was added, trading frequency had doubled against plans without one. It did not measure returns. So the evidence that ease alone raises trading is split.
- [[kalda-2021-smartphone-investing]]: records from two German banks. Each person's phone trades are set against that person's other trades within one month. The phone trades go to riskier, more lottery-like and hotter assets. The shift does not fade. Working paper.
- [[chapkovski-2025-gamified-risk-taking]]: randomized experiment, 605 participants, virtual asset. Badges and prompts raised risk-taking. One standard deviation more financial literacy cut the effect by 56%.
- [[barber-2022-attention-induced-trading]]: Robinhood users trade on attention more than other retail investors. Each day's most-bought stocks had an average abnormal return of -4.7% over the next 20 days.
- [[eaton-2022-brokerage-outages]]: Robinhood outages improved market quality in stocks with high retail interest. Outages at traditional brokers had the opposite sign.
- [[barber-2008-all-that-glitters]] and [[barber-2024-resolving-paradox]]: the attention mechanism, and the split between crowded and ordinary retail buying. The same team's 2009 study found a like pattern without app data, using small trades as a stand-in for individuals: heavily bought stocks did well the next week and trailed heavily sold ones over the next year ([[barber-2009-retail-trades-move-markets]]).
- [[da-2011-in-search-of-attention]]: a separate team finds the same shape without app data. A jump in Google searches for a stock is followed by a 2-week price rise and a reversal within the year.
- [[cornelli-2023-crypto-shocks-retail-losses]]: downloads and use of over 200 crypto exchange apps in 95 countries, August 2015 to December 2022. User growth followed price rises by about two months on average. Almost three quarters of downloads came when bitcoin stood above $20,000. A central-bank bulletin, not peer reviewed; it measures activity, not design.

No replication, meta-analysis or large preregistered study of an app effect exists in the library. The "raise trading" half of the Claim rests on the move to the web: no held note reports that a phone app raised the total amount a person trades. Five notes share one research team. Two share one holdings dataset. The ledger claim [[retail-attention-herds-predict-poor-returns]] is graded contested. This card is graded contested.

## Best counter-evidence
[[welch-2022-robinhood-crowd]] used the same Robinhood holdings from mid-2018 to mid-2020. The pooled portfolio of users had good timing and good risk-adjusted performance. Users added to holdings in the March 2020 fall. Their main tilt was toward large, heavily traded stocks. So app users as a group were not a self-harming herd in that window. The harm shows only in the most crowded buys.

Attention and retail buying are not harmful in themselves. In [[gargano-2018-pay-attention]], brokerage clients who paid more attention earned more. [[kelley-2013-how-wise-are-crowds]] and [[boehmer-2021-tracking-retail]] find that net retail buying goes with higher returns over the next month and the next week. The weekly result is fragile: a re-run on 2016 to 2021 found it much weaker, and dependent on how trades are signed ([[ardia-2025-revisiting-retail-order-imbalance]]). In complete Chinese account data the sign depends on account size: small accounts trade the wrong way, large ones the right way ([[jones-2025-retail-trading-china]]). None of these studies isolates app users.

The supporting studies also disagree. Kalda and colleagues report that nudges do not mechanically explain the phone effect. Chapkovski and colleagues find that nudges cause risk-taking.

## Rival explanations
- Selection, not influence. Risk-loving, overconfident people choose apps, and impulsive trades get routed to the phone. The 2002 switchers chose to go online after a good run, so regression to the mean can explain part of their fall.
- Independent people responding to the same signal. A stock in the news draws buyers on every platform. The app list may only mirror news that users would have seen anyway.
- Lower cost. Free, fast orders raise trading without any game design. The authors of the 2002 study tested this reading and did not support it for their sample; the 401(k) study fits it.
- Period effect. The app boom coincided with a bull market, which raises retail trading on its own.

## Real example
Robinhood platform outages, studied in two papers. During outages, trading fell most in high-attention stocks. Order flow in the stocks its users favoured became more balanced, and those stocks became more liquid and less volatile. The outage leaves the news in place, which is why it is the nearest thing to a causal test. It removes the users along with the screen, so it cannot by itself separate app design from who the users are.

## How to use it
- Trading: treat a name at the top of an app's popularity list as a crowded-attention flag. It raises the probability of short-lived price pressure and thin liquidity. It says nothing certain about direction.
- Marketing and product: displayed lists steer choice. Showing real popularity data concentrates demand on the listed items.
- Sales and education: financial literacy is the measured buffer. Whether teaching or disclosure at the moment of the order reduces the effect is not tested in this library (searched: library notes for financial literacy, financial education, risk disclosure and cooling-off, 2026-12-27).
- This card describes mechanisms. It gives no instruction to buy or sell.

## How it fails or backfires
- Reading every app user as a fool. The pooled crowd did well in the one period measured.
- Blaming game features alone. The best field study finds the phone matters apart from nudges.
- Evidence ends in mid-2020 for the main dataset, Robinhood holdings. Outside it the library holds German bank records on phone trading and crypto app data for 95 countries to December 2022. No held study tests a popularity list or a game feature on a live app after 2020.

## Diagnostic questions
1. Does the platform show a list of popular or fast-moving assets, and is this asset on it?
2. Are the buyers new to investing, or experienced clients of a traditional broker?
3. Did trading in the asset drop when the platform was down?
4. Is the buying spread across many names or packed into a few on one day?
5. Would news alone have produced the same trades?
6. Am I describing the most crowded buys or the average holding?
