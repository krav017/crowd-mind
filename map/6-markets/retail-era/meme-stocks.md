---
id: meme-stocks
type: model-card
title: Meme stocks
branch: 6
grade: contested
sources: [pedersen-2022-game-on, lucchini-2022-reddit-committed-minorities, bradley-2024-wallstreetbets-research, barber-2022-attention-induced-trading, eaton-2022-brokerage-outages, cookson-2023-echo-chambers, welch-2022-robinhood-crowd, aliber-2023-manias-panics-crashes, bakshy-2011-everyones-influencer, desiderio-2025-gamestop-collective-action, mancini-2022-gamestop-consensus, cookson-2024-social-signal, sec-2021-gamestop-staff-report, jin-2026-learning-digital-crowd, house-financial-services-2022-game-stopped]
related: [short-squeezes, committed-minorities, retail-herding, attention-driven-trading, trading-apps, finfluencers, social-identity-theory, shared-fate, echo-chambers, limits-to-arbitrage, minsky-kindleberger-anatomy, informational-cascades, positioning-and-crowding, narrative-economics]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: desiderio-2025 (forum led hourly volume from 13 to 27 January, price not in the test), mancini-2022 (model not validated), cookson-2024 (signal lost, loss in joiners since January 2020, formal test at the 10% level), sec-2021 (under 10,000 to nearly 900,000 accounts, covering a small share), jin-2026, house-financial-services-2022, eaton-2022. The three Reddit timing papers share one independence group and are counted as one. Replication and critique sections of all 15 notes, carryback at score 3, the sibling retail-era cards, the forum-fame hypothesis and the three ledger claims (contested today) read. No buy or sell instruction. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  meme stock: A stock whose price and volume are driven for a time by coordinated attention in online communities.
  due diligence post: A forum post that presents research and a recommendation on one stock.
  fanatic investor: In Pedersen's model, an investor with a fixed view who does not update on others' views.
  naive investor: In Pedersen's model, an investor who forms beliefs by averaging the views of the people followed.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all source notes; all verified: true after this batch. Re-fetched the abstracts of Lucchini 2022, Bradley 2024 and Pedersen 2022 on OpenAlex: timing order, network centrality, growing identity, the loss of predictive power after the squeeze and the model outputs all match. Five-times figure matches the Cookson abstract; -4.7% is in a verified note."
    - "Grade contested stands: one theory paper, one single-event observational study, one archival study; none is a replication; the three related ledger claims are contested."
    - "No retraction flags. Counter-evidence and four rivals are fair, including that posts are not trades. Ten sections, usable diagnostics. Fabricated grassroots support is named as fraud and out of scope. No buy or sell instruction."
  fixes:
    - "How it fails: the claim about single influencers had no citation; linked to bakshy-2011-everyones-influencer (verified) and added it to sources."
carryback_p8: {date: 2026-12-27, added: [desiderio-2025-gamestop-collective-action, mancini-2022-gamestop-consensus, cookson-2024-social-signal, sec-2021-gamestop-staff-report, jin-2026-learning-digital-crowd, house-financial-services-2022-game-stopped], thin_lines_changed: 0, r7_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "Evidence, Best counter-evidence and Real example: commitment no longer said to rise before the first price spike; daily counts from the lucchini-2022 note put the tenfold rise on the same day; grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Three passages against the lucchini-2022 note and PMC8984357: 14 January for both, second surge led, general posting after the price. The two official reports are unchanged. Rule 7: no instruction to buy or sell. Contested stands. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
---
## Claim
A meme stock is a price surge produced when a committed core in an online community holds a fixed view, the network spreads that view to many small buyers, and a shared identity keeps them holding against the price signal.

## Mechanism
1. A small group forms a strong view on one stock. Some of it rests on real research.
2. Members of this core post often and sit at the centre of the conversation network (see [[committed-minorities]]).
3. Other users learn from the people they follow. Stubborn voices pull the average belief toward their own.
4. Users pick sources that agree with them, so doubt reaches them less often (see [[echo-chambers]]).
5. Easy trading apps turn belief into orders from many accounts at once (see [[trading-apps]], [[retail-herding]]).
6. The price rises. If short sellers are crowded, their forced buying adds to it (see [[short-squeezes]]).
7. Holding becomes a mark of group membership. Selling is read as leaving the group (see [[shared-fate]]).
8. Fame draws in attention-seekers. The share of research in the forum falls. New buying slows, and the price falls back.

## Boundary conditions
- Needs a concentrated community with central, persistent posters.
- Needs a target small enough for retail flow to move, and a reason arbitrageurs stay out (see [[limits-to-arbitrage]]).
- A crowded short position makes the surge far sharper. Without one, expect a smaller move.
- The identity step needs an outgroup. A story of small investors against funds supplies one.

## Evidence
- [[pedersen-2022-game-on]]: formal theory. A market with naive learners, fanatics and rational investors produces bubbles, volume bursts, momentum and reversal. Which side wins depends on how many influencers follow each. Fitted to GameStop after the event. No empirical estimates.
- [[lucchini-2022-reddit-committed-minorities]]: Reddit posts joined to GameStop market data. Commitment here means posts that show a stake. A few dozen appeared per day until the count rose tenfold on 14 January 2021, the same day the price first jumped in its data. Such posts clearly led only the second surge, and general posting followed the price (Key findings). The early committed users were central in the conversation network. Group identity markers grew as the action went on. One event, observational. Two linked papers share authors and count with it as one line of evidence. [[desiderio-2025-gamestop-collective-action]]: forum activity began to predict hourly GameStop trading volume on 13 January 2021 and stopped doing so on 27 January, once Twitter had spread the story. Price was not in that test. [[mancini-2022-gamestop-consensus]]: the number and warmth of forum comments rose well before the price jump; its model of a forum tipping into consensus could not be validated with available data.
- [[bradley-2024-wallstreetbets-research]]: research posts on Wallstreetbets predicted returns and cash-flow news before the GameStop squeeze. Afterwards they did not, and more posts pushed price pressure and attention-grabbing stocks.
- [[cookson-2024-social-signal]]: a different team and platforms, same direction. After GameStop, the next-day return signal in social media sentiment vanished. On StockTwits the loss sat in users who had joined since January 2020. The formal test that new and older users differ is weak (10% level).
- [[eaton-2022-brokerage-outages]]: when Robinhood was down, stocks with high retail interest traded with more liquidity and less volatility. The authors suggest that novice herding raises inventory risk for market makers.
- [[barber-2022-attention-induced-trading]]: the most crowded Robinhood buys were followed by an average abnormal return of -4.7% over 20 days.
- [[cookson-2023-echo-chambers]]: on StockTwits, a bull is five times more likely than a bear to follow a user who is bullish on the same stock.

The three Reddit timing papers are one unit. None of these is a replication, meta-analysis or large preregistered study. Related ledger claims are all contested: [[retail-attention-herds-predict-poor-returns]], [[influencers-start-cascades]] and [[bubbles-are-identifiable-in-advance]]. The card is graded contested.

## Best counter-evidence
The mob story is too simple. [[bradley-2024-wallstreetbets-research]] shows the forum carried real information before it became famous. Early buyers may have acted on sound analysis. [[welch-2022-robinhood-crowd]] shows the pooled portfolio of app users did well from mid-2018 to mid-2020. The Reddit studies show timing at most, and for the first GameStop spike the daily counts do not show which came first. Posts are not trades, so they cannot say who bought.

The official record cuts two ways. SEC staff found that sustained buying by people with a positive view, not short covering, kept GameStop's price high for weeks ([[sec-2021-gamestop-staff-report]]). That fits a crowd holding a view. But accounts trading the stock rose from under 10,000 a day early in January to nearly 900,000 by 27 January, far more than any committed core, and staff did not study why people bought.

The newcomer story in step 8 is not general. On Seeking Alpha, outside any surge, the return signal in comments came from newer users and faded as engagement grew ([[jin-2026-learning-digital-crowd]], working paper, not peer reviewed when checked on 2026-12-13).

## Rival explanations
- Independent people responding to the same signal. Short-interest data were public. Many investors could read them and buy without persuading each other.
- Selection, not influence. Committed posters did not convert anyone. People who already held the view gathered in the forum, and a growing forum changes who posts.
- Market mechanics. Forced buying by short sellers can produce the surge with little social influence. See [[short-squeezes]]. For GameStop this rival is weak: staff found covering was a small share of all buying ([[sec-2021-gamestop-staff-report]]).
- Ordinary mania. Cheap credit and a new-era story fit the old stage pattern in [[aliber-2023-manias-panics-crashes]] and [[minsky-kindleberger-anatomy]]. It gives no timing.

## Real example
GameStop, January 2021. A small group on Reddit's Wallstreetbets was already posting proof of its stakes, a few dozen posts a day. The tenfold rise in such posts and the first price spike fell on one day, so commitment clearly led only the second surge ([[lucchini-2022-reddit-committed-minorities]], Key findings). The committed users were central in the discussion. Identity language strengthened as the episode ran. Research posts on the forum predicted returns before the squeeze and not after it. The fall had a cause outside the crowd too. On 28 January brokers restricted buying, and two official reports tie that to collateral demands from the clearing house ([[sec-2021-gamestop-staff-report]], [[house-financial-services-2022-game-stopped]]). So the reversal does not show that the crowd ran out of buyers.

## How to use it
- Trading: read a meme episode as a movement, not as a price signal. Check three things: a committed core, a crowded short position, and a falling share of research posts. Together they raise the probability of both a sharp surge and a sharp reversal. They do not give a date.
- Marketing: communities form around a shared opponent and a costly act of loyalty. A brand with real, checkable proof can earn that. Faked grassroots support is fraud and out of scope.
- Detection: coordinated posts from new accounts, price targets without analysis, and calls to hold as a duty are marks of promotion, not research.
- No instruction to buy or sell follows from this card.

## How it fails or backfires
- The forum's fame destroys its information. The signal that drew people in stops working once they arrive.
- Identity keeps late buyers holding through the fall. The loyal lose most.
- Picking the next meme stock from one loud account fails. Single influencers are unreliable triggers ([[bakshy-2011-everyones-influencer]], a result from outside finance).

## Diagnostic questions
1. Did posting commitment rise before the price, or after it?
2. Are the most active posters central and persistent, or new accounts?
3. Is there a crowded short position or other forced buyer?
4. Do posts argue from cash flows, or from loyalty and price pressure?
5. Is selling described as betrayal?
6. Could public data alone explain the buying, with no forum at all?
