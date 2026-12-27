---
id: epistemic-vigilance
type: model-card
title: "Epistemic vigilance"
branch: 5
grade: contested
sources: [sperber-2010-epistemic-vigilance, pfander-2025-news-judgements-meta, dechene-2010-truth-effect-meta, mercier-2017-how-gullible, kalla-2018-minimal-persuasive-effects, coppock-2020-political-advertising, shapiro-2021-tv-advertising, adena-2015-radio-nazis, mercier-2020-not-born-yesterday, costello-2025-just-the-facts, yanagizawa-drott-2014-propaganda-rwanda, straus-2007-hate-radio, dellavigna-2007-fox-news, kalla-2020-exclusionary-attitudes, amsalem-2020-framing-meta-analysis, lin-2025-ai-voter-persuasion, tay-2026-short-format-claims, godel-2021-crowdsourced-fact-checking, aslett-2023-online-search-misinformation, shen-2025-forced-selective-propaganda, peisakhin-2018-russian-television-ukraine, guess-2020-counter-attitudinal-backlash, goldstein-2024-ai-generated-propaganda, bail-2018-opposing-views-polarization]
related: [le-bon-group-mind, source-credibility, elaboration-likelihood-model, propaganda, misinformation-spread, informational-conformity, informational-cascades, social-proof, inoculation-theory, debunking, wisdom-of-crowds, ai-persuasion]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: the changed sentences against the dechene-2010 note, signed today and now holding both figures, and the 2026 full text (PMC13066098): d = 0.39 to 0.50 by model and criterion, g = 0.37 (0.30 to 0.44), headlines g = 0.17 (0.01 to 0.34): match. Grade unchanged; sources verified and cited; carryback.py at score 5 read. wording_check --cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f. Sign-5 fail cured. peisakhin-2018 (pattern by prior belief, reception not viewing, no sizes), goldstein-2024 (8,221 adults; 24.4%, 47.4%, 43.5%; asked straight after reading), guess-2020 (three nulls) and bail-2018 (Republicans only) match their notes; backfire-effect is graded dead today. Repelling is now stated as the exception with both sides given. All figures in the body traced by script to the linked notes. Carryback at score 3 read. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [mercier-2020-not-born-yesterday, costello-2025-just-the-facts, yanagizawa-drott-2014-propaganda-rwanda, straus-2007-hate-radio, dellavigna-2007-fox-news, kalla-2020-exclusionary-attitudes, amsalem-2020-framing-meta-analysis, lin-2025-ai-voter-persuasion, tay-2026-short-format-claims, godel-2021-crowdsourced-fact-checking, aslett-2023-online-search-misinformation], thin_lines_changed: 0, r2_handon: {date: 2026-12-27, added: [shen-2025-forced-selective-propaganda], thin_lines_changed: 0, changed: "Best counter-evidence: forced-reading experiments added from the shen-2025 note"}, r2_sign5: {date: 2026-12-27, added: [peisakhin-2018-russian-television-ukraine, guess-2020-counter-attitudinal-backlash, goldstein-2024-ai-generated-propaganda, bail-2018-opposing-views-polarization], thin_lines_changed: 0, changed: "second field case for the prior-belief filter, the preregistered forced-reading experiment and the null on backlash carried in; repelling an opposed audience now stated as the exception; closeness of one meta-analysis to the thesis's authors stated in the grade paragraph"}, late_twins: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "truth-effect line: the 2010 sizes as the 2026 meta-analysis reports them replace 'not read'; the headline figure, g = 0.17, added; grade untouched"}}
glossary:
  epistemic vigilance: "The proposed set of mental checks that filter what other people tell us before we believe it."
  truth effect: "A statement seen before is rated as more likely true than a new one; also called illusory truth."
  discernment: "The gap between how accurate people rate true items and how accurate they rate false items."
  processing fluency: "The ease of reading or understanding a statement, which people can mistake for a sign of truth."
---
## Claim
People filter what they are told by checking the source and the fit with what they already believe, so crowds resist most mass persuasion by default and err toward doubt more than toward belief.

## Mechanism
The theory is from [[sperber-2010-epistemic-vigilance]]. Only its abstract was opened, so the step detail follows the review in [[mercier-2017-how-gullible]]. That review's author co-wrote the 2010 paper, and his book [[mercier-2020-not-born-yesterday]] expands the review. Count the three as one voice.

1. Humans depend on communication. That dependence exposes them to error and deception.
2. A listener checks the message against prior beliefs. A poor fit is rejected or discounted.
3. A listener weighs the source: is it competent, and does it wish me well?
4. A listener examines the arguments offered. Good reasons can overcome a poor fit.
5. Without trust or good reasons, the default is rejection, not acceptance.
6. The more costly a belief would be to act on, the higher the bar.

## Boundary conditions
- The filter guards belief. It does not stop people copying behaviour without believing; see [[informational-cascades]] and [[social-proof]].
- Messages that match prior beliefs pass easily. Vigilance does not protect against congenial falsehoods.
- Repetition raises rated truth without any check; see the counter-evidence below.
- The best data come from United States elections, established brands and fact-checked news items. Transfer to other settings is not shown.
- Vigilance has a price: people also doubt true information.

## Evidence
- [[pfander-2025-news-judgements-meta]]: preregistered meta-analysis, 303 effect sizes, 67 articles, 194,438 participants, 40 countries. True news was rated more accurate than false news, d = 1.12. Readers rejected false news better than they accepted true news, d = 0.32. Politically uncongenial stories drew more scepticism, d = 0.78. The authors did not write the 2010 paper but are close to its group, so this is not an arm's-length test.
- [[kalla-2018-minimal-persuasive-effects]]: meta-analysis of 40 field experiments plus nine new ones. Campaign contact moved candidate choice in general elections by about zero on average. Two uncommon cases differed: a candidate with an unusually unpopular position facing heavy spending to find persuadable voters, and contact long before election day, whose effect faded.
- [[coppock-2020-political-advertising]]: 59 randomised experiments, 49 real advertisements, about 34,000 people. Effects were small for every sender, audience and context tested. A conceptual repeat in the 2025 Canadian election, logged in that note, agrees (15 advertisements, 3,346 respondents).
- [[shapiro-2021-tv-advertising]]: 288 brands. The marginal return on television advertising was negative for more than 80% of them.
- Step 2 has field evidence from two broadcasters. Nazi radio moved people most in places with a long record of anti-Semitism ([[adena-2015-radio-nazis]]). In Ukraine in 2014, Russian television reception raised support for pro-Russian parties mostly among voters who already leaned that way; among firmly pro-Western voters the effect was weaker and partly reversed ([[peisakhin-2018-russian-television-ukraine]]; no effect sizes read). Both studies use signal reach, which is not viewing or listening.
- Step 4 has a partial test. An AI chat that argues against a conspiracy theory lowers belief in it, and the drop shrinks substantially when the model may not use facts or arguments ([[costello-2025-just-the-facts]], a preprint; two experiments, N = 2,193). The ledger claim [[ai-dialogue-reduces-conspiracy-belief]] is contested.
- The ledger grades [[mass-persuasion-is-easy]] as dead.

Why the grade is contested, not solid. The behavioural pattern has two meta-analyses behind it. Their teams are unrelated to each other, but the first is close to the thesis's authors, so arm's-length support is thinner than the count suggests. The card's claim is larger: that an evolved set of checks causes the pattern. That is theory. Apart from the partial evidence on steps 2 and 4, the studies above do not test the checks, and a meta-analysis opposes the strong form.

## Best counter-evidence
- [[dechene-2010-truth-effect-meta]]: meta-analysis of 51 studies. Repeating a statement raised its rated truth under both measures used. The authors explain this by processing fluency. No check on source or content is involved. A 2026 meta-analysis, logged in that note, reports the 2010 sizes as d = 0.39 to 0.50, depending on the model and the measure. Its own larger pool (182 studies, 31,184 participants) gives a small effect once small-study bias is corrected: g = 0.37, interval 0.30 to 0.44. For news headlines the effect is smaller still: g = 0.17, interval 0.01 to 0.34. The 2010 materials were trivia statements. A 2015 study logged there found the effect even for statements that contradicted what people knew.
- The default itself is disputed. Step 5 says the default is rejection. The critiques recorded in [[sperber-2010-epistemic-vigilance]] argue the reverse: one set of experiments supports acceptance as the starting point when people are distracted or rushed, and one argues that honest speakers, not vigilant listeners, keep communication reliable. Those papers have no source note yet.
- Sustained propaganda has moved behaviour. [[adena-2015-radio-nazis]] links Nazi radio to party recruitment and to more anti-Semitic acts. [[yanagizawa-drott-2014-propaganda-rwanda]] attributes about 10% of the violence in the Rwandan genocide to one station; [[straus-2007-hate-radio]] had rejected radio as a primary cause there. [[dellavigna-2007-fox-news]] finds that towns that gained a slanted news channel moved 0.4 to 0.7 percentage points toward its party. The Ukrainian case above also moved votes on average, by an amount its abstract calls substantial. All are observational.
- Part of the filter may sit in what people choose to read. In six survey experiments in China (5,165 people pooled, all by one author), an assigned state-media article raised pro-regime attitudes. The gain came from readers who would have picked another article, and those who picked it themselves did not move ([[shen-2025-forced-selective-propaganda]]). Attitudes were taken in the same session, and the forced groups also faced a warning and a summary task. So weak effects in daily life do not prove that people reject a message once they have read it. See [[propaganda]].
- One assigned reading can move stated agreement a long way. In a preregistered survey experiment, 8,221 United States adults took part: 24.4% agreed with the propaganda theses when they had read no article, 47.4% after a real foreign propaganda article and 43.5% after one written by GPT-3 ([[goldstein-2024-ai-generated-propaganda]]). Agreement was asked straight after reading, so how long it lasts is not known.
- Reasons do not always carry, against step 4. In preregistered field experiments with 6,869 voters, arguments alone left attitudes to unauthorised immigrants unchanged. Adding a non-judgemental exchange of personal stories moved them, and the change lasted at least four months, but the sizes were only d = 0.04 to 0.08 across three experiments ([[kalla-2020-exclusionary-attitudes]]).
- Stated views move more easily than votes. A meta-analysis of 138 framing experiments finds medium-sized effects on political attitudes and emotions, negligible effects on behaviour, and small effects when frames compete ([[amsalem-2020-framing-meta-analysis]]). One chat with an AI advocate shifted stated candidate preference in three national elections by more than video advertisements usually do ([[lin-2025-ai-voter-persuasion]]; size not read; see [[ai-persuasion]]).
- The news studies used fact-checked items rated in surveys. Ratings of short claims say little about high-stakes decisions ([[tay-2026-short-format-claims]], an argument with no new data). Fresh falsehoods look harder to spot. On 135 popular articles from low-quality sources, judged within 72 hours, crowds of 25 readers matched the verdict of professional fact-checkers 61.5% of the time, against 72.8% for one fact-checker judged by the others ([[godel-2021-crowdsourced-fact-checking]]). The same team found that being asked to search online raised belief in fresh false articles ([[aslett-2023-online-search-misinformation]]). No held study compares fresh and old items in the same readers; see [[hypothesis-fresh-falsehood-discernment-gap]].
- A zero average can hide real effects in some campaigns, and small effects can decide close contests.

## Rival explanations
- Independent people responding to the same signal. Audiences may reject a claim because each person already holds private evidence against it. No special filter is needed.
- Selection, not influence. Messages mostly reach people who already agree. Small measured effects then reflect who is exposed, not how hard they resist.
- Inattention. Many people barely process an advertisement. Low impact can mean low exposure, not active scrutiny.
- Stubbornness. Ignoring all new input and filtering it wisely look alike when the message is false. The difference shows only when the message is true, and there readers under-accept.

## Real example
Nazi radio in 1930s Germany. [[adena-2015-radio-nazis]] reports that broadcasts moved people most in places with a long record of anti-Semitism. In places with little such history the broadcasts pushed the other way. A regime with a monopoly on radio still depended on what listeners already believed. The design is observational, and radio access is not the same as listening.

## How to use it
- Marketing: expect small average effects from broadcast messages. Budget and forecast on that prior. Proof that fits what the audience already knows travels further than volume.
- Sales: trust comes first. Show competence and shared interest with real evidence: verifiable results, real customers, checkable claims.
- Trading: discount stories that a promotion "convinced the market". Ask who already held the view. Price can move through copying without any change in belief.
- Public information: the larger gain is in raising acceptance of true reports, per [[pfander-2025-news-judgements-meta]].

## How it fails or backfires
- A persuader who reads the model as "people cannot be fooled" will miss repetition effects and congenial falsehoods.
- A defender who reads it that way will neglect [[inoculation-theory]] and [[debunking]].
- Warnings about deception can raise doubt of true information as well.
- Expecting a message to repel everyone who disagrees. That is the exception. The two broadcast studies report a reversal in audiences that leaned the other way, and in a one-month Twitter trial Republicans who followed a liberal bot became more conservative, while Democrats in the mirror condition showed no significant change ([[bail-2018-opposing-views-polarization]]). Against this, three survey experiments found no backlash, even in conditions picked to favour it ([[guess-2020-counter-attitudinal-backlash]]). The ledger grades [[backfire-effect]] as dead.

## Diagnostic questions
1. Did beliefs change, or only behaviour?
2. Did the audience already lean toward the message before exposure?
3. Who was the source, and did this audience have reason to trust it?
4. How often was the claim repeated, and could familiarity alone explain acceptance?
5. Was acceptance costly or cheap for the people who accepted?
6. Are true messages being rejected as well as false ones?
