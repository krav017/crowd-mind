---
id: hypothesis-ai-persuasion-attention-cap
type: note
title: "Hypothesis: voluntary attention cuts the effect of AI persuasion by more than half"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
review:
  verdict: fail
  date: 2026-12-13
  reasons:
    - "A close test now exists and the file does not know it. Velez, Nikolovski and Kalla 2026 (arXiv 2611.36730, abstract opened at arXiv 2026-12-13): preregistered eight-week field experiment, 3,160 people, a chatbot that argued against users' prior view only when the topic arose. Covert persuasion moved attitudes 0.034 SD; one overt chat moved them 0.36 SD. That is about a tenth, in the direction this hypothesis predicts. The hypothesis must be re-scoped to what Velez did not test: a labelled, optional message, and uptake that depends on prior stance. The 'less than half' threshold should be re-argued against the Velez ratio."
    - "The first plausibility bullet ('every persuasion result comes from participants paid to read or chat') is true of the card's sources but now needs Velez as the field contrast; Velez participants were also paid to keep chatting, which the re-scope must state."
    - "Related new evidence for the Label-effects rival: Rauchfleisch and Jungherr 2026 (arXiv 2608.11794, abstract opened at arXiv): an AI-identity disclosure left the shift unchanged (12.6 vs 13.1 points on 100); disclosing persuasive intent halved it (6.3). Needs a note before it can be cited."
  notes:
    - "Opened all 10 cited notes, cards and claims; grades beside links match (ai-persuasion contested, epistemic-vigilance contested, mass-persuasion-is-easy dead, llms-persuade-as-well-as-humans contested). Numbers trace: 1% of users and 70% of exposures (eady-2023), 59 experiments and about 34,000 people (coppock-2020)."
    - "Fixed in place: the Label-effects rival now notes the independent human-label result recorded in the boissin note."
    - "Design is otherwise sound: intention-to-treat comparison, a control arm, a stated refutation rule. No manipulation recipe; the test message is labelled and fact-checked. No close wording."
---

Part of [[frontier-generative-ai-and-synthetic-crowds]].

## Hypothesis

When people are free to ignore an AI-written persuasive message, the average attitude shift among all people who were sent it is less than half the shift found when the same message is shown to paid readers who must read it.

## Why it is plausible

- Every persuasion result in [[ai-persuasion]] (contested) comes from participants paid to read or chat. The card names voluntary attention as an open boundary.
- A commentary argues that demand and attention, not supply, limit false content ([[simon-2023-misinformation-reloaded]]). It has no data on AI.
- Real covert campaigns reached few people. In 2016, 1% of users took 70% of exposures to Russian accounts, mostly strong partisans ([[eady-2023-ira-exposure-2016]]). Trolls mostly met people already convinced ([[bail-2020-ira-twitter-attitudes]]).
- Bots were less visible than verified accounts in two events ([[gonzalez-bailon-2021-bots-less-central]]).
- Forced-exposure effects of human advertising are already small: 59 experiments on about 34,000 people ([[coppock-2020-political-advertising]]). The ledger grades [[mass-persuasion-is-easy]] as dead.
- People filter what they attend to: [[epistemic-vigilance]] (contested).

## What would count against it

- An opt-in arm whose average shift is more than half the forced arm's shift.
- High uptake: most recipients open and read the message without payment.
- Equal uptake among opponents and supporters of the message. The hypothesis expects opponents to skip it.

## Proposed test

- **Design:** preregistered experiment inside an existing survey panel. Three arms: forced reading of an AI-written message on a policy; the same message offered as one optional item in a feed of eight items; no message. The message is labelled as AI-written, accurate and fact-checked.
- **Sample:** 9,000 adults, 3,000 per arm.
- **Measures:** attitude on a 100-point scale in an unrelated-looking survey two days later, for everyone assigned. Logged opening and reading time as the uptake check. Prior stance, to test who opens.
- **Confirms:** the optional arm's shift against control is under half the forced arm's shift, and uptake is lower among those who start opposed.
- **Refutes:** the optional arm's shift is at least half the forced arm's.
- **Feasibility:** one panel, one week in the field. It fits within a year.

## Rival explanations

- **Selection, not influence.** Those who open the message already lean its way. This is the mechanism under test, so the comparison must use everyone assigned, never openers only.
- **Independent people responding to the same signal.** A news event between message and survey moves all arms. The control arm absorbs it.
- **Feed design.** Eight items is an arbitrary level of competition. A second optional arm with 20 items would show whether the cut scales with clutter.
- **Label effects.** The AI label, not free choice, may lower uptake. Related evidence finds little label penalty once people read ([[boissin-2025-ai-perceived-human]]), though an independent study recorded in that note found a larger effect under a human label; uptake is untested.

## Current grade

`hypothesis`. No ledger claim grades it. [[llms-persuade-as-well-as-humans]] (`contested`) concerns forced-exposure settings only.
