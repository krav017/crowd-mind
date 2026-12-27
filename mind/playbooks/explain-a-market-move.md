---
id: explain-a-market-move
type: playbook
title: "Explain a market move"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
carryback_p8: {date: 2026-12-27, added: [], thin_lines_changed: 2, changed: "Common errors: the 2016 to 2021 re-run of the retail-flow result added; worked example, step 6: commitment did not rise before the first price spike; steps 8 and 11: search scopes match the case as it stands"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Changed sentences against the lucchini-2022 full text (PMC8984357), the ardia-2025 note and the case gamestop-2021: same-day rise, second surge led, weaker re-run on 2016 to 2021. Rule 7 read over the whole file: no instruction to buy or sell. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
skeptic_mind_final_2_p8: {date: 2026-12-26, checked: "git diff f7afa23: the worked example only (owner record mind_final_fix_p8). Every changed line read against cases/markets/gamestop-2021.md and the SEC staff report pages opened today. F1 is fixed: step 6 no longer says accounts surged first; it gives the rise in unique accounts on 13 January (p. 20, note 60), buying by large short holders from around 22 January (p. 26) and the limit that this measure covers 19 January to 5 February and misses positions built before 24 December 2020 (p. 28, note 78, read on the page); the counter-account lists the case's four points of agreement and none on order. F2 is fixed: the two absence lines equal the case's recorded searches, three sources under committed-minorities and five under Rival explanations. S1 and S2 are in. Also checked: news before the jump (p. 18); margin calls in the plural with brokers' limits on trading, and the SEC and House pages the case lists under liquidity-cascades; the limit on the research-posts rival matches the case, Who moved first; orchestrated or targeted matches the case. No price, volume, account or dollar figure is stated, so none of the 13 figures recorded as not opened appears. No buy or sell instruction. wording_check --offline --cross on this file: 0 prose hits.", verdict: minor, fix: "Opening sentence: the report gives closing prices for 12 and 27 January and a price low, not a close, by 19 February (p. 21). The clause on the fall now has the price as its subject. No change of substance."}
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: steps 4 and 8, one Checks bullet and the whole worked example. The worked example read line by line against cases/markets/gamestop-2021.md and the sec-2021-gamestop-staff-report note, and against the SEC staff report PDF opened today (web-fetch copy, 45 pages; the cited passages read on printed pp. 15, 18, 20, 21, 25, 26, 28, 29 and 31). Steps 4 and 8 compared with the cards forced-selling and institutional-herding, the claim institutional-herding-is-modest and synthesis/unified-model.md sections 3, 6 and 9 (draft today); step 4 absence line re-run by library grep, 18 notes, none a data study of margin calls forcing sales by leveraged holders. No figure from the 13 recorded as not opened is stated; the dates 11, 13 and about 22 January were read on the page. No buy or sell instruction. wording_check --offline --cross --paths mind/playbooks: 0 prose hits.", verdict: fail, reasons: "Worked example. (1) Step 6 says the report's account data show individual accounts surging first, and the counter-account says the SEC report agrees on the order of trading. The case states the limit that the report's short-holder measure starts on 19 January and so does not show what those holders did on 13 January (SEC p. 28, note 78, read today), and its list of where the report agrees has no item on order. The order is stated wider than the case and the agreement is not on the page. (2) Steps 8 and 11 carry two absence lines worded as no source the case read; the case's lines cover three and five sources, and neither playbook line ends with what was searched, which the file's own new Checks bullet asks for. Two should-fix lines go with them: the opening sentence says every fact is cited by report page, and the forum facts are cited by abstract; the surge is placed in the second half of January while the next paragraph dates the first jump to 13 January. Steps 4 and 8 and the Checks bullet pass. Exact corrections: work/recheck-mind-B-fails.md, section 2."}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: two body places changed (step 9; the Checks line on grades). Compared with ledger/claims/loss-aversion.md as it stands (contested since 2026-12-20, direction only) and the card loss-aversion-model (contested). 'One re-analysis puts balanced tasks near 1' compared with the walasek-2024-loss-aversion-meta note, Replication and critique (about 1.07 for equal-sized, unordered items, not significantly above 1). Checks line: the laboratory cascade claim is the one solid item the playbook names; lab-cascades-form-but-subjects-under-follow is graded solid in the ledger today. validate.py: no grade-label warning. wording_check --offline --cross: 0 prose hits.", verdict: pass}
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/fix-skeptic-ledger-handoffs.md, For the theorist: loss-aversion claim downgraded solid to contested on 2026-12-20'
  opened:
  - 'ledger/claims/loss-aversion.md read as it stands (grade contested, grade_history entry of 2026-12-20, status draft). Card loss-aversion-model read (contested).'
  changes:
  - 'Step 9: the direction of loss aversion is no longer called solid. Claim and card are both contested; the contrast between them is dropped.'
  - 'Checks: the line that listed the direction of loss aversion as one of two solid items now names the laboratory cascade claim alone.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "every grade next to a link checked against the linked card or claim file; all match"
    - "fix: removed 'within weeks' from the worked example; the meme-stocks card gives no duration"
    - "no buy or sell instruction; only the two solid ledger claims are called solid"
mind_final_fix_p8: {date: 2026-12-26, changed: "Worked example only, rewritten from cases/markets/gamestop-2021.md as it stands: step 6 no longer says individual accounts surged first and carries the case's limit (the short-holder measure covers 19 January to 5 February; SEC p. 28, note 78); the counter-account lists the case's four points of agreement and no agreement on order; the two absence lines are kept to the three and five sources the case searched; also narrowed: opening sentence on locators, the price path named to the report's closes, news before the jump, margin calls in the plural with limits on trading, the common-information rival with the case's limit on the research finding, squeeze orchestrated or targeted."}
mind_final_p8:
  date: '2026-12-26'
  agent: theorist
  brief: work/brief-mind-final.md
  opened:
  - 'Case gamestop-2021 (Who moved first, Mechanisms that fired, Strongest counter-account, Rival explanations; verified, procedure 2); note sec-2021-gamestop-staff-report (Key findings; verified: true); cards forced-selling, short-squeezes, meme-stocks, institutional-herding; claim institutional-herding-is-modest; synthesis/unified-model.md sections 3, 6 and 9.'
  changes:
  - 'synthesis: Step 4 now says forced actors can trade whatever they believe, and gives the thin state of measurement from the forced-selling card. No number added.'
  - 'synthesis: Step 8, the institutional reading is tied to the same-quarter measure, with the lower-bound caveat from one team''s model.'
  - 'synthesis and absence: Worked example rewritten from the case gamestop-2021. Individual accounts moved first in trading; short covering was a small part of buy volume on the one report that measured it; the margin event fell on brokers; posts are not linked to trades. Three no-card lines are replaced by what the case records or by absence lines that end in what was searched. The answer no longer makes forced buying a joint lead.'
  - 'procedure: Worked example gains a strongest counter-account paragraph; Checks, one bullet added on case procedure 2.'
  - 'Numbers: none beyond dates (11, 13 and 22 January 2021), as in the case and the SEC note. No price, volume or dollar figure is given.'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths mind after the edits: 23 files scanned, 0 prose hits, 0 long quotes.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
# Explain a market move

## When to use

Use this when a price moved sharply and someone asks whether a crowd did it. The playbook separates four causes: new information, forced trading, herding and noise. It describes mechanisms and probabilities. It gives no instruction to buy or sell.

## Inputs needed

- The price and volume path, with times.
- A dated list of public news on the asset, its sector and the wider market.
- The move in comparable assets over the same window.
- Positioning data where it exists: short interest, share lending, leverage, options activity, fund flows.
- Who traded: retail, institutions, market makers, if any source reports it.
- Attention measures: search interest, forum activity, press volume, with times.

## Steps

1. **Restate the move.** Size, speed, window and volume.
2. **Check for news first.** If public information arrived before the move, independent traders responding to the same signal is the default explanation.
3. **Check the comparables.** If the sector or the whole market moved the same way, the cause is probably common. If one asset moved alone, look closer.
4. **Check for forced actors.** Margin calls, redemptions, recalled share loans and risk limits can make people trade whatever they believe. See [[forced-selling]], [[liquidity-cascades]] and [[short-squeezes]] (all `contested`). The price effect is thinly measured: very small after fund outflows once the measure was corrected, and the library holds no data study of margin calls forcing sales by leveraged holders. The squeeze card warns that short interest alone says little; scarce lendable shares matter more.
5. **Check positioning.** Many similar, leveraged holders carry a hidden exit risk, but the evidence that crowding alone predicts crashes is mixed ([[positioning-and-crowding]], `contested`).
6. **Check the order of attention and price.** Individual investors buy what catches their attention ([[attention-driven-trading]], `contested`). Attention that follows price suggests people chasing the move.
7. **Check for a cascade.** People who see earlier choices but not earlier evidence can rationally copy ([[informational-cascades]], `contested`; [[rational-herding-and-fragile-cascades]], `contested`). The laboratory result is firmer: cascades form, but subjects follow less often than would pay ([[lab-cascades-form-but-subjects-under-follow]], `solid`). One limit matters here: a price that moves with the order flow removes the gain from copying, and two laboratories found little or no herding in priced markets.
8. **Check who herded.** Small investors trade the same stocks at the same time more than chance predicts ([[retail-herding]], `contested`). Crowded retail buying followed by poor returns is `contested` ([[retail-attention-herds-predict-poor-returns]]). Professionals have their own driver, career risk ([[reputational-herding]], `contested`), and the same-quarter measure reads modest ([[institutional-herding]], `contested`; [[institutional-herding-is-modest]], `contested`). One team's model says that measure reads low when herding is present, so a modest reading may be a lower bound.
9. **Check for a loop.** Did the price rise itself recruit buyers? Name each link. See [[market-reflexivity]] and [[feedback-loops]] (both `contested`). On the way down, losses may weigh more than equal gains. Since 2026-12-20 even the direction is `contested` in the ledger ([[loss-aversion]]), and so is the card [[loss-aversion-model]]: the size is disputed, and one re-analysis puts balanced tasks near 1.
10. **Ask why the gap lasted.** Informed traders may be unable or unwilling to lean against the move ([[limits-to-arbitrage]], [[noise-traders]], both `contested`).
11. **Build the rivals.** Use [[tell-herding-from-common-information]] and [[04-rival-explanations]]. Include selection: these traders may be an unusual group who would act alike anyway.
12. **Weigh and answer.** Give rough shares to information, forced flow, herding and noise. Add confidence and what would change it. Use [[05-forecasting-protocol]] for any forward claim.

## Checks

- Every candidate cause has a timestamp that precedes the part of the move it explains.
- Forced-flow evidence comes from positioning data, not from a guess.
- The write-up contains an explicit "noise" share. Some moves have no findable cause.
- Each mechanism named carries its grade. None is called `solid` except the laboratory cascade claim. The direction of loss aversion was `solid` until 2026-12-20 and is `contested` now.
- No sentence tells the reader what to trade.
- If the answer is written up as a case, it meets case procedure 2 in `cases/README.md`. Each timeline entry and each claim about who moved first cites its source and the place in it. Each price, volume and time names its report. Each "no source shows" line ends with what was searched. The strongest counter-account has its own section.

## Common errors

- **Reading the headline backwards.** Press reports attach a reason to every move after the fact. See [[narrative-economics]] (`contested`) and [[07-failure-modes]].
- **Assuming the crowd is retail, or that retail is noise.** Professionals herd too, and the [[noise-traders]] card notes that pooled retail order flow predicts returns in the right direction at short horizons. That signal is fragile: in a re-run on 2016 to 2021 it was much weaker under the original way of flagging retail trades, and better supported under a second way ([[ardia-2025-revisiting-retail-order-imbalance]]).

## Worked example

GameStop, January 2021, read from the case [[gamestop-2021]]. That case gives a located source for each fact below: a page of an official report, a section of a paper, or an abstract. Per the SEC staff report, the closing price rose many times over between 12 and 27 January, and the price had fallen far back by 19 February (pp. 18, 21; case, Timeline).

Step 2: there was news before the jump. Per the SEC staff report, a board announcement on 11 January drew media attention before the jump of 13 January (p. 18). So the common-signal reading starts alive: many buyers could have acted on the news alone.

Steps 4 and 5: short interest stood above the whole float, so forced buying was possible ([[short-squeezes]], `contested`). The measured part is small. Per the SEC staff report, buying by holders of large short positions rose from about 22 January, likely added to the price in discrete periods, and was a small fraction of total buy volume. The report found no evidence of a squeeze driven by options. The margin calls on record fell on brokers, not on holders: brokers' limits on trading followed clearing margin calls ([[liquidity-cascades]], `contested`). The case found no trace of forced sales among holders (searched: the SEC and House report pages listed in the case under [[liquidity-cascades]]).

Step 6: on Reddit's Wallstreetbets, posts that showed a stake rose tenfold on 14 January, which by the study's count is also when the price first jumped, and general posting followed the price (case, Timeline and Who moved first). Commitment clearly led only the second surge ([[lucchini-2022-reddit-committed-minorities]], Key findings). In trading, per the SEC staff report, the count of unique accounts trading the stock rose sharply on 13 January (p. 20, note 60), and buying by holders of large short positions rose from around 22 January (p. 26). That second measure covers buying from 19 January to 5 February only and misses positions built before 24 December 2020 (p. 28, note 78). So the report does not show what those holders did on 13 January (case, Who moved first). Posts are not trades. The sources the case read do not link forum users to the accounts that bought first (searched: the six sources listed in the case under Who moved first).

Step 8: the committed users sat at the centre of the discussion, and identity language strengthened as the episode ran. The [[meme-stocks]] card (`contested`) reads this as a committed core plus a shared identity that kept holders in ([[committed-minorities]], [[social-identity-theory]], both `contested`). The case marks the tipping reading untested: the three sources it read on this point do not measure the committed share (searched: the Lucchini full text, sections 1-4; the Mancini abstract; the Desiderio abstract and Results pp. 3-4 as its note records them; case, Mechanisms that fired, [[committed-minorities]]).

Step 11, rivals. Common information: the news of 11 January, public short-interest data, and forum research posts that predicted returns before the squeeze, per [[finfluencers]] (`contested`). Many buyers could have acted on the news alone, with no imitation. The case adds a limit: the research finding covers informed retail trading in general before the event, not the accounts that bought this stock first. The case's test is whether accounts with no forum exposure bought at the same time. The sources it searched do not report such data (searched: SEC staff report, pp. 15-21, 25-34; the Desiderio abstract and Results pp. 3-4 as its note records them; the Lucchini full text, sections 1-4; the Mancini and Bradley abstracts; case, Rival explanations). So this rival is alive and untested. Selection: people already bullish gathered in the forum and would act alike anyway. Alive.

Strongest counter-account: the SEC staff report itself. Per the case, it agrees on four points: a buying wave of individual accounts, short covering as a small part of buy volume, no squeeze driven by options, and restrictions that followed clearing margin calls (pp. 20, 26, 29, 32-33). The report departs on cause. It calls the social causes outside its scope, and it names belief in the company's fundamentals as one possible motive beside a wish to squeeze short sellers. The Reddit studies dissent the other way: their abstracts describe a squeeze orchestrated or targeted by forum investors, which the report's volume finding does not support.

Answer: a buying wave of individual accounts, with a committed online core moving first in the conversation, is the leading account. On the one report that measured it, short covering was an episode inside the wave and not its engine. Confidence is low to moderate. Every card involved is `contested`, the short-covering finding rests on one staff report, and the link from posts to trades is missing. Trade-level data showing who supplied the buying would change the weights most.
