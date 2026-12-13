---
id: hypothesis-run-chatter-follows-large-exits
type: note
title: "Hypothesis: in on-chain runs, large exits lead the social-media spike"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Opened all cited notes and cards: liu-2026, cipriani-2024, cornelli-2023, cookson-2026, panic-myth and informational-cascades; grades beside links match (both contested). Abstracts re-fetched: liu-2026 and cipriani-2024 at OpenAlex, cookson-2026 at IDEAS. Larger, sophisticated Terra investors reacted faster and catalysed the run; March 2023 runs were driven by large depositors rather than many small ones; negative tweet sentiment did not amplify run risk. All match."
    - "Fixed in place: the cipriani bullet said many small depositors did not move; the abstract says the runs were driven by large rather than small depositors, and it does not measure order, which the bullet now states. The panic-myth card concerns physical emergencies; the bullet now marks the financial reading as an untested analogue. The event rule now requires on-chain flows, because centralised lender freezes have no public ledger."
    - "Absence check: no direct lead-lag test of wallet outflows against post volume found; the search and two indirect results are now named in Current grade (arXiv 2612.14298 abstract read at arXiv; SSRN 6878555 abstract read at Crossref). Neither needs a re-scope. Falsifiable, with a refuting threshold and an inconclusive zone between one half and two thirds. Framed as research on run order, not as a trading signal. No close wording."
redteam:
  date: 2026-12-13
  verdict: minor
  auditor: skeptic
  defects:
    - "Decision rule (1): Confirms and Refutes were not complements. A large-wallet-first share between one half and two thirds, or a result that held only with exchange wallets included, confirmed nothing and refuted nothing; ties and events without an onset were not assigned; no minimum event count."
    - "Counter-evidence (1): cookson-2026 was cited only for its null on tone; its own hourly result, Twitter attention in the previous four hours predicting bank stock losses, runs against the hypothesised order and was not stated."
  fixes:
    - "Refutes is now every other result; ties and events with no onset count against; precondition added from the file's own target: fewer than 15 qualifying events means no test and the grade stays hypothesis."
    - "Cookson bullet now states the hourly lead of Twitter attention over stock losses and its limit (stock prices, not flows), from the verified note."
    - "Searched record extended: a 2025 dissertation on Terra (doi 10.31390/gradschool_dissertations.6886, abstract read at OpenAlex) has outflows and sentiment but no order test."
  notes:
    - "Phase 5 red-team, random.seed(20261216). All 7 wikilinks opened; grade labels match (both contested)."
    - "Re-fetched: OpenAlex abstracts for liu-2026 (larger, sophisticated investors reacted faster and catalysed the run), cipriani-2024 (22 banks; large institutional depositors drove the runs), cookson-2026 (record; abstract via note on IDEAS); arXiv API for 2612.14298 (large-transfer anomalies more frequent before depegs; no social series); Crossref for SSRN 6878555 (2,683 Reddit posts; UST sentiment 100% negative on 7 May 2022). All match the file."
    - "Untested check: OpenAlex searches from 2025 (stablecoin run with social media and on-chain outflows; whale outflows and depeg; Terra UST with Twitter and wallet timing; crypto lending runs and social media; depeg sentiment and large holders) found no lead-lag test of large-wallet outflows against post volume. Closest: the dissertation above and a 2026 cusp-model preprint (doi 10.21203/rs.3.rs-11131248/v1) on on-chain flows with no social series."
    - "Framed as research on run order; no trading advice. No 7-word run shared with the fetched abstracts."
---

Part of [[frontier-retail-investors-and-social-finance]].

## Hypothesis

In runs on stablecoins and crypto lending protocols since 2020, net outflows from the largest wallets begin before the spike in social-media posts about the run in a clear majority of events.

## Why it is plausible

- In the Terra collapse, big and expert holders acted first on bad news, and their exits set the run going ([[liu-2026-terra-luna-run]]).
- In the March 2023 bank runs, large institutional depositors drove the outflows rather than many small depositors ([[cipriani-2024-tracing-bank-runs]]). This is about who moved the money, not who moved first.
- After the 2022 crypto shocks, large holders sold while small app users bought ([[cornelli-2023-crypto-shocks-retail-losses]]).
- The one study that ties Twitter to run severity is correlational, measures mostly stock prices, and finds that negative tone adds nothing ([[cookson-2026-social-media-bank-run]]). Its hour-by-hour result points the other way on order: heavy Twitter attention in the previous four hours predicted bank stock losses, so chatter led a market outcome there, though stock prices are not deposit or wallet flows.
- Card logic: [[panic-myth]] (contested) says blind flight is uncommon in physical emergencies; the financial analogue, untested here, is that early movers act on information rather than on fear. [[informational-cascades]] (contested) says later movers copy visible early action. On an open ledger the early action is visible to all.

## What would count against it

- Post volume rises first in most events, with large-wallet outflows following.
- No stable order: the lead flips from event to event with no pattern.
- Large wallets lead only in Terra, which would make the source finding a single case.

## Proposed test

- **Design:** preregistered event study with hourly lead-lag tests. Observational.
- **Events:** every de-peg or withdrawal freeze from 2020 to 2026 with flows recorded on a public ledger that meets a fixed rule set in advance, for example a dollar-pegged token trading more than 5% off its peg for at least 6 hours. Target at least 15 events.
- **Data:** public ledger records for token redemptions and protocol withdrawals; time-stamped public posts naming the token.
- **Measures:** hourly net outflow from the top 1% of wallets by balance at the start of the event window; hourly post count. Onset is the first hour each series exceeds a preset multiple of its 30-day baseline.
- **Confirms:** large-wallet onset comes first in at least two thirds of events, and the result holds when exchange wallets are removed.
- **Refutes:** every other result: large-wallet onset comes first in fewer than two thirds of events, or the share falls below two thirds once exchange wallets are removed. An event counts for large wallets only if their onset hour is earlier than the post onset hour; ties, and events in which either series never reaches onset, count against.
- **Precondition:** if fewer than 15 events meet the event rule, no test has been run and the grade stays `hypothesis`.
- **Feasibility:** ledger data are open. Freezes at centralised lenders keep balances off-chain and drop out under the event rule. Post archives are the constraint. One analyst can finish within a year.

## Rival explanations

- **Independent people responding to the same signal.** Large holders and posters both react to the same public news, such as a reserve disclosure. Large holders are simply faster. Order then says nothing about who influenced whom.
- **Selection, not influence.** Large wallets are often exchanges or funds that monitor risk by rule. They would leave early with or without any crowd.
- **Private channels.** Coordination may run through closed chat groups that leave no public trace, so public post counts understate early talk.

## Current grade

`hypothesis`. No ledger claim grades it. Searched for a direct test on 2026-12-13: OpenAlex (stablecoin run, Terra and Twitter, USDC depeg and social media) and web searches. None compares the onset of large-wallet outflows with the onset of posts. Related but indirect, neither with a note: a fund-flow study of USDT and USDC transfers found large-transfer anomalies more frequent before depegs, with no social-media series (arXiv 2612.14298); a working paper found Reddit sentiment on UST fully negative two days before the May 2022 collapse, with no wallet series and 2,683 posts in all (Solanki and Siddi, doi 10.2139/ssrn.6878555). A 2025 dissertation on Terra (doi 10.31390/gradschool_dissertations.6886, abstract read at OpenAlex) reports capital outflows and more negative sentiment after its arbitrage mechanism broke on 7 May 2022, with no test of order between large wallets and posts. The result would not transfer to banks without a separate test, because bank deposit flows are confidential.
