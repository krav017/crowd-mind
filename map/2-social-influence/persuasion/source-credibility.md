---
id: source-credibility
type: model-card
title: Source credibility
branch: 2
grade: contested
sources: [hovland-1951-source-credibility, wilson-1993-source-effects-meta, kumkale-2004-sleeper-effect-meta, petty-1986-elaboration-likelihood-model, coppock-2020-political-advertising, brand-2020-prestige-online, jimenez-2019-prestige-bias-review, mercier-2017-how-gullible, brand-2021-domain-specific-prestige, huang-2023-ai-persuasion-meta-analysis, bailey-2022-weight-of-advice-meta, walter-2019-continued-influence-meta, carpenter-2014-elm-argument-quality-meta, martin-2003-source-status-processing, chellappoo-2020-rethinking-prestige, boissin-2025-ai-perceived-human, ballot-2026-chatbots-conspiracy-ai-label, rauchfleisch-2026-persuasive-intent-disclosure, kitchen-2014-elm-review-critique]
related: [elaboration-likelihood-model, cialdini-principles, prestige-bias, epistemic-vigilance, obedience-to-authority, charisma, finfluencers, parasocial-bonds, analyst-herding, propaganda]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 read in full. Compared with the notes: wilson-1993 (9% on significant results only, 16% for expertise, the 2004 narrative review with its liability finding: both failed points cured), bailey-2022 (32, 37 and 48%), walter-2019, carpenter-2014, kitchen-2014, martin-2003, chellappoo-2020, boissin-2025, ballot-2026 (d = 0.30, 87 doubters excluded), rauchfleisch-2026 (12.6 to 6.3 points), huang-2023, coppock-2020 with its recorded Canadian repeat, kumkale-2004. The absence line on expert against non-expert tests was tried by grep over library/ and holds. Fixed in place, two slips: the 955 people of boissin-2025 include 449 who discussed another unwarranted belief; the 1993 pooled numbers are now called the only ones on sender credibility, since huang-2023 also pools persuasive messages. carryback.py at score 3 read. Wording check: 0 prose hits.", verdict: minor}
last_checked: 2026-12-27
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
carryback_p8: {date: 2026-12-26, added: [brand-2021-domain-specific-prestige, huang-2023-ai-persuasion-meta-analysis], thin_lines_changed: 1, r2_sign: {date: 2026-12-27, added: [bailey-2022-weight-of-advice-meta, walter-2019-continued-influence-meta, carpenter-2014-elm-argument-quality-meta, martin-2003-source-status-processing, chellappoo-2020-rethinking-prestige, boissin-2025-ai-perceived-human, ballot-2026-chatbots-conspiracy-ai-label, rauchfleisch-2026-persuasive-intent-disclosure, kitchen-2014-elm-review-critique], thin_lines_changed: 1, changed: "recorded 2004 narrative review added with its liability finding; significant-only caveat kept to the 9% figure; pooled advice and correction studies, two label experiments and an intent-disclosure experiment added; 'can reverse' cut; the only-pooled-numbers line narrowed to persuasive messages; grade untouched"}}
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
- Meta-analysis of source experiments: source manipulations accounted for 9% of explained variance on average, a figure that covers only studies with significant results. Expert versus non-expert manipulations did best, at 16%. [[wilson-1993-source-effects-meta]]
- Meta-analysis of advice taking, 129 data sets with 17,296 participants: people closed 32% of the gap to an adviser described as low in quality, 37% for a neutral one and 48% for a good one. The task is to revise an estimate in private, not to judge a persuasive message. [[bailey-2022-weight-of-advice-meta]]
- Meta-analysis of corrections, 32 studies with 6,527 participants: a false claim was harder to correct when it had come from a credible source. [[walter-2019-continued-influence-meta]]
- Theory: the elaboration likelihood model treats the source as a peripheral cue, strongest under low thought. [[petty-1986-elaboration-likelihood-model]] A pool of 134 cases generally fits the model's prediction about argument quality, which is not a test of source cues. [[carpenter-2014-elm-argument-quality-meta]] Critics say the model describes more than it predicts. [[kitchen-2014-elm-review-critique]] Two laboratory experiments on majority and minority sources found that status can also change how carefully a message is read, and that personal stakes flip which source does so. [[martin-2003-source-status-processing]]
- Online experiment with 269 participants: people copied those whom others had already copied, when that cue signalled success and no direct success information was available. [[brand-2020-prestige-online]] A conceptual critique doubts that such results show a prestige bias and not plain goal-directed copying. [[chellappoo-2020-rethinking-prestige]]
- Review of prestige-bias work: evidence on both sides, no verdict in the abstract. [[jimenez-2019-prestige-bias-review]]

Grade: contested. The only pooled numbers on sender credibility in persuasive messages date from 1993, and the average there leaves out null results. The newer pool on advisers concerns estimates, not messages. No replication or preregistered test of expert against non-expert persuasion is in the library (searched 2026-12-27: library notes naming source credibility, a source cue, a source label or an adviser). No ledger claim is specific to this card. The related claim [[mass-persuasion-is-easy]] is dead.

## Best counter-evidence
- The 9% figure is an upper estimate. Studies that found nothing were left out. Its note also records a 2004 narrative review of five decades of studies, with no note of its own and no pooled size. Main-effect studies there favour the high-credibility source, while interaction studies show that high credibility can be a liability under some conditions. [[wilson-1993-source-effects-meta]]
- In 59 randomised experiments with 49 real campaign advertisements and about 34,000 people, effects were small and did not vary in any substantial way by sender, whether candidate or outside group. [[coppock-2020-political-advertising]] Its note records a 2026 Canadian repeat, with no note of its own, that also found very small and mostly uniform effects.
- Who the source is said to be made no pooled difference in one large comparison: a meta-analysis of 121 randomised experiments, total N = 53,977, found artificial-intelligence and human sources equally persuasive overall, with humans ahead on behavioural intentions only. It compares kinds of source, not expert against non-expert, so it bounds the claim without testing it. [[huang-2023-ai-persuasion-meta-analysis]]
- Two preregistered chat experiments on conspiracy beliefs, the first with other unwarranted beliefs as well, disagree about the label. Told that the partner was an expert or an AI, 955 people changed their minds by amounts that did not differ significantly, though fewer than half of the expert group clearly took the partner for a person. [[boissin-2025-ai-perceived-human]] In the other, with 554 people, a human label did better than an AI label by d = 0.30, after those who doubted the human label had been removed. [[ballot-2026-chatbots-conspiracy-ai-label]] Neither compares an expert with a layperson.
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
- A visible motive to persuade weakens the message. In a preregistered experiment with 1,500 UK adults, reported in a preprint, telling people that a chatbot had been instructed to persuade them cut its effect from 12.6 to 6.3 points on a 0 to 100 scale. That halved the effect and did not reverse it. [[rauchfleisch-2026-persuasive-intent-disclosure]]
- A source trusted by one group can be a discounting cue for its rival group. See [[ingroup-and-outgroup]].
- A discounted false message can regain some force later if people remember the claim and forget the source.

## Diagnostic questions
1. Would the audience accept this message from an unknown sender?
2. Is the sender judged on relevant expertise, on goodwill, or only on fame?
3. Did the audience already agree before the sender spoke?
4. How much is the audience thinking about the arguments?
5. Did the audience learn who the source was before or after the message?
6. Which group is this source credible to, and which group distrusts it?
