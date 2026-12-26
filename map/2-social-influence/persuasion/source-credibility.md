---
id: source-credibility
type: model-card
title: Source credibility
branch: 2
grade: contested
sources: [hovland-1951-source-credibility, wilson-1993-source-effects-meta, kumkale-2004-sleeper-effect-meta, petty-1986-elaboration-likelihood-model, coppock-2020-political-advertising, brand-2020-prestige-online, jimenez-2019-prestige-bias-review, mercier-2017-how-gullible, brand-2021-domain-specific-prestige, huang-2023-ai-persuasion-meta-analysis]
related: [elaboration-likelihood-model, cialdini-principles, prestige-bias, epistemic-vigilance, obedience-to-authority, charisma, finfluencers, parasocial-bonds, analyst-herding, propaganda]
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-26
glossary:
  source credibility: How expert and how trustworthy an audience judges the sender of a message to be.
  discounting cue: Information, such as a distrusted source, that leads people to mark a message down.
  sleeper effect: A rise in the persuasive impact of a discounted message as time passes.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "All eight cited notes are verified: true and status: verified after this batch."
    - "Abstracts re-fetched: Hovland 1951 and Kumkale 2004 (OpenAlex). The Wilson 1993 figures were confirmed in search snippets of the DOI page; the publisher page blocked the skeptic. 59 experiments, 49 advertisements, about 34,000 people and 269 participants trace to verified notes."
    - "Grade contested holds: the only pooled numbers come from one 1993 review that excludes null results, and no replication or preregistered test of the basic effect is in the library."
    - "The Hovland study is framed as a founding experiment and the popular sleeper reading is marked unsupported. Ten sections, three rivals, six diagnostic questions."
carryback_p8: {date: 2026-12-26, added: [brand-2021-domain-specific-prestige, huang-2023-ai-persuasion-meta-analysis], thin_lines_changed: 1}
---
## Claim
The same message persuades somewhat more when the audience sees its sender as expert and trustworthy, and the size of that advantage is modest, conditional and not fixed over time.

## Mechanism
1. A person receives a message and cannot check its content directly.
2. The person judges the sender on two things: does this source know, and does this source mean well toward me.
3. A high judgment raises acceptance. A low judgment works as a discounting cue and the message is marked down.
4. The cue weighs most when the person is not thinking hard about the arguments. When the person scrutinises the arguments, their quality takes over. See [[elaboration-likelihood-model]].
5. Over time, memory for the content can separate from memory for who said it. The discount may then weaken.

## Boundary conditions
- Expertise is the strongest source trait in the pooled record. [[wilson-1993-source-effects-meta]]
- The cue matters less when the audience holds firm prior beliefs or can judge the content itself. [[mercier-2017-how-gullible]]
- People use indirect cues of standing mainly when direct evidence of success is missing. [[brand-2020-prestige-online]]
- Standing is read by domain. In a follow-up with the same quiz design and lead author, participants overwhelmingly chose a model whose standing was earned on the same topic over one with standing on another topic, and fell back on general standing only when no same-topic cue was on offer. No effect sizes in the abstract. Its note records a study sharing one of its authors that found no support for prestige-biased copying in an online social dilemma game. [[brand-2021-domain-specific-prestige]]
- The delayed fading of the discount needs specific conditions, listed below.
- Credibility is a perception. The same sender is credible to one group and not to another.

## Evidence
- Founding experiment: material attributed to untrustworthy sources was discounted at exposure. Later the scepticism faded as content and source came apart in memory. The abstract gives no sample size or effect size. [[hovland-1951-source-credibility]]
- Meta-analysis of source experiments: source manipulations accounted for 9% of explained variance on average. Expert versus non-expert manipulations accounted for 16%. Both figures cover only studies with significant results. [[wilson-1993-source-effects-meta]]
- Theory: the elaboration likelihood model treats the source as a peripheral cue, strongest under low thought. [[petty-1986-elaboration-likelihood-model]]
- Online experiment with 269 participants: people copied those whom others had already copied, when that cue signalled success and no direct success information was available. [[brand-2020-prestige-online]]
- Review of prestige-bias work: evidence on both sides, no verdict in the abstract. [[jimenez-2019-prestige-bias-review]]

Grade: contested. The only pooled numbers date from 1993 and exclude null results. No replication or preregistered test of the basic effect is in the library (searched 2026-12-26: library for source credibility, expert source and source cue; eleven notes, none a replication of the expert-source effect). No ledger claim is specific to this card. The related claim [[mass-persuasion-is-easy]] is dead.

## Best counter-evidence
- The 9% figure is an upper estimate. Studies that found nothing were left out. [[wilson-1993-source-effects-meta]]
- In 59 randomised experiments with 49 real campaign advertisements and about 34,000 people, effects were small and did not vary in any substantial way by sender, whether candidate or outside group. [[coppock-2020-political-advertising]]
- Who the source is said to be made no pooled difference in one large comparison: a meta-analysis of 121 randomised experiments, total N = 53,977, found artificial-intelligence and human sources equally persuasive overall, with humans ahead on behavioural intentions only. It compares kinds of source, not expert against non-expert, so it bounds the claim without testing it. [[huang-2023-ai-persuasion-meta-analysis]]
- The popular reading of the sleeper effect, that distrusted sources win in the end, is not supported. The pooled record shows a delayed rise only when arguments and cue both hit hard at first, when recipients think about the message, and when the cue comes after the message. [[kumkale-2004-sleeper-effect-meta]]
- People calibrate trust to competence and goodwill and check claims against what they already believe. A credible label does not carry an implausible claim far. [[mercier-2017-how-gullible]]

## Rival explanations
- Independent people responding to the same signal. Experts are more often right. Audiences who follow them may be reacting to better content, not to the label.
- Selection, not influence. People choose sources they already agree with. The followers of a trusted analyst or commentator shared the view before the message arrived.
- Prior fit. A message is accepted because it matches existing beliefs, and the audience then rates the source as credible. Credibility is the result, not the cause.

## Real example
During the 2016 United States presidential campaign, a research team tested 49 real advertisements in 59 weekly randomised experiments on about 34,000 people. Some advertisements came from the candidates and some from outside groups. Effects on favourability and vote choice were small for every sender and every type of audience. The case marks the limit of the mechanism: source cues matter least where priors are strong.

## How to use it
- Marketing and sales: put the real qualification next to the claim it supports. Expertise in the relevant domain does more than general fame. Invented credentials and impersonation are out of scope.
- Trading: an endorsement by a known name is a cue. Ask whether the name has a checkable record in this domain and what the person gains from the statement. See [[finfluencers]] and [[analyst-herding]].
- Forecasting: expect a source effect in low-attention audiences and close to none in committed ones.

## How it fails or backfires
- A visible motive to sell cuts perceived trustworthiness and can reverse the effect.
- A source trusted by one group can be a discounting cue for its rival group. See [[ingroup-and-outgroup]].
- A discounted false message can regain some force later if people remember the claim and forget the source.

## Diagnostic questions
1. Would the audience accept this message from an unknown sender?
2. Is the sender judged on relevant expertise, on goodwill, or only on fame?
3. Did the audience already agree before the sender spoke?
4. How much is the audience thinking about the arguments?
5. Did the audience learn who the source was before or after the message?
6. Which group is this source credible to, and which group distrusts it?
