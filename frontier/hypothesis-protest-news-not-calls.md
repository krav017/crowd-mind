---
id: hypothesis-protest-news-not-calls
type: note
title: "Hypothesis: news of protest elsewhere, not calls to act, carries online diffusion"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---

Part of [[frontier-movements-and-mobilization]].

## Hypothesis

In a protest wave, the number of online posts that report protest in other places predicts where protest appears next, and the number of posts that call for action adds little once reports are counted.

## Why it is plausible

- In China, protests and strikes spread between cities although the platform carried very little openly organizing content ([[qin-2024-social-media-china]]).
- The Russian study names cheaper coordination as the channel ([[enikolopov-2020-social-media-protest]]). The two designs agree on direction and disagree on channel. No study in the library measures both channels in one wave.
- Riot interviews from England in 2011 describe the same route: news of rioting elsewhere made the events self-relevant or showed police could be beaten ([[drury-2020-riot-diffusion]]).
- Egypt's 2011 blackout dispersed protest instead of stopping it ([[hassanpour-2014-media-disruption]]). Coordination tools were not necessary.
- Card logic: [[threshold-models]] (contested) says people act when they see enough others acting. A report supplies that count. See also [[networked-protest]] (contested) and [[riot-escalation]] (contested).

## What would count against it

- Calls to act predict next-week onset and reports do not.
- Both predict equally, with no gap.
- Reports predict onset only in places that already hosted calls, which would make reports a by-product of organizing.

## Proposed test

- **Design:** place-by-day panel for one recent protest wave. Outcome: first protest event in a place. Predictors: lagged counts of two post types reaching that place.
- **Data:** public Telegram channels collected through the API, the method of [[urman-2021-telegram-hong-kong]], joined to a public event dataset of the kind used in [[kishi-2020-acled-summer-demonstrations]].
- **Coding:** each post labelled as report (what happened, where), call (time, place, instruction) or other. Two coders on a sample of at least 2,000 posts, then a classifier.
- **Sample:** at least 200 places and 8 weeks.
- **Measure:** hazard of first event per place per day, with place size, prior protest history and day effects controlled.
- **Confirms:** the report coefficient is positive and at least twice the call coefficient, and holds in places with no prior local calls.
- **Refutes:** the call coefficient equals or exceeds the report coefficient.
- **Timeline:** data collection and coding 6 months, analysis 3 months. Preregister the coding scheme and the comparison.

## Rival explanations

- **Independent people responding to the same signal.** A national trigger, such as a video or a law, moves all places. Reports and events then rise together without one causing the other. Day fixed effects and the lag structure address part of this.
- **Selection, not influence.** Places with many activists both receive more reports and protest sooner.
- **Hidden coordination.** Calls travel in private groups that public data miss, the limit noted in [[urman-2021-telegram-hong-kong]].
- **Geographic contagion.** Closeness, not messages, carried the 2005 French riots in one model ([[bonnasse-gahot-2018-french-riots-contagion]]).

## Current grade

hypothesis. The parent ledger claim [[social-media-lowers-protest-coordination-costs]] is contested and its "narrowing" note anticipates this question. No ledger claim grades the channel itself.
