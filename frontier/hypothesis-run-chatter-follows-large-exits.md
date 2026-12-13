---
id: hypothesis-run-chatter-follows-large-exits
type: note
title: "Hypothesis: in on-chain runs, large exits lead the social-media spike"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---

Part of [[frontier-retail-investors-and-social-finance]].

## Hypothesis

In runs on stablecoins and crypto lending protocols since 2020, net outflows from the largest wallets begin before the spike in social-media posts about the run in a clear majority of events.

## Why it is plausible

- In the Terra collapse, big and expert holders acted first on bad news, and their exits set the run going ([[liu-2026-terra-luna-run]]).
- In the March 2023 bank runs, large institutional depositors drove the outflows and many small depositors did not move ([[cipriani-2024-tracing-bank-runs]]).
- After the 2022 crypto shocks, large holders sold while small app users bought ([[cornelli-2023-crypto-shocks-retail-losses]]).
- The one study that ties Twitter to run severity is correlational, measures mostly stock prices, and finds that negative tone adds nothing ([[cookson-2026-social-media-bank-run]]).
- Card logic: [[panic-myth]] (contested) says fast movers in a crisis are usually informed, not stampeding. [[informational-cascades]] (contested) says later movers copy visible early action. On an open ledger the early action is visible to all.

## What would count against it

- Post volume rises first in most events, with large-wallet outflows following.
- No stable order: the lead flips from event to event with no pattern.
- Large wallets lead only in Terra, which would make the source finding a single case.

## Proposed test

- **Design:** preregistered event study with hourly lead-lag tests. Observational.
- **Events:** every de-peg or withdrawal freeze from 2020 to 2026 that meets a fixed rule set in advance, for example a dollar-pegged token trading more than 5% off its peg for at least 6 hours. Target at least 15 events.
- **Data:** public ledger records for token redemptions and protocol withdrawals; time-stamped public posts naming the token.
- **Measures:** hourly net outflow from the top 1% of wallets by balance at the start of the event window; hourly post count. Onset is the first hour each series exceeds a preset multiple of its 30-day baseline.
- **Confirms:** large-wallet onset comes first in at least two thirds of events, and the result holds when exchange wallets are removed.
- **Refutes:** post onset comes first in half or more of events.
- **Feasibility:** ledger data are open. Post archives are the constraint. One analyst can finish within a year.

## Rival explanations

- **Independent people responding to the same signal.** Large holders and posters both react to the same public news, such as a reserve disclosure. Large holders are simply faster. Order then says nothing about who influenced whom.
- **Selection, not influence.** Large wallets are often exchanges or funds that monitor risk by rule. They would leave early with or without any crowd.
- **Private channels.** Coordination may run through closed chat groups that leave no public trace, so public post counts understate early talk.

## Current grade

`hypothesis`. No ledger claim grades it. The result would not transfer to banks without a separate test, because bank deposit flows are confidential.
