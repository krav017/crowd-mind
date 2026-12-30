---
id: ellul-total-propaganda
type: model-card
title: "Ellul: propaganda as total environment"
branch: 1
grade: contested
sources: [ellul-1965-propaganda, voigtlander-2015-nazi-indoctrination, cantoni-2017-curriculum-ideology, huang-2018-hard-propaganda, adena-2015-radio-nazis, yanagizawa-drott-2014-propaganda-rwanda, mercier-2020-not-born-yesterday, kalla-2018-minimal-persuasive-effects, straus-2007-hate-radio, shen-2025-forced-selective-propaganda, coppock-2020-political-advertising, pfander-2025-news-judgements-meta, dechene-2010-truth-effect-meta]
related: [lippmann-pseudo-environment, bernays-engineering-consent, arendt-mass-atomization, hoffer-true-believer, propaganda, preference-falsification, spiral-of-silence-model, pluralistic-ignorance, descriptive-and-injunctive-norms, epistemic-vigilance, obedience-to-authority, what-died-and-why]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Claim and Boundary conditions: the German exposure given as school, youth organisation and state media together, from the study's abstract; only the Chinese one was schooling; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "claim and boundary sentences against the OpenAlex abstract of 10.1073/pnas.1414822112, opened today (schools, Hitler Youth, radio, print, film), and the Cantoni note: match; agrees with the propaganda card", verdict: pass}
glossary:
  integration propaganda: "Ellul's term for slow, many-channel messaging that fits a person to a society and its way of life."
  agitation propaganda: "Ellul's term for short, intense messaging that pushes people toward revolt or attack."
  hard propaganda: "Crude, heavy-handed messaging that an authoritarian state imposes on society."
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; all verified: true. Re-fetched the abstracts of Voigtlander 2015, Cantoni 2017 and Huang 2018 (OpenAlex): survey years, the 2 to 3 times ratio, the pre-1914 result, the 2004 to 2010 rollout and the backfire-plus-deterrence finding match. Adena and Yanagizawa-Drott (about 51,000 perpetrators, roughly 10%) match their verified notes. Ellul's steps 2, 3 and 6 were checked against the Wikipedia article source (dual need, total use of media, encirclement)."
    - "Grade contested stands. Support is single primary studies under narrow conditions, none a replication or meta-analysis of the total-environment idea; the counter-side has a meta-analysis. Voigtlander 2015 sits in independence group voigtlander-voth and is counted once. The ledger grades mass-persuasion-is-easy dead; the card's strong version is marked unsupported."
    - "Searched for failed replications, critiques and retractions of Voigtlander 2015, Cantoni 2017 and Huang 2018: none; found extensions of Huang. Four rivals, ten sections, six diagnostic questions. Ellul framed as a lens with no measurements."
  fixes:
    - "Boundary conditions: the near-zero sentence was broader than the cited evidence; tied to the United States studies."
    - "Best counter-evidence: \"not replicated\" corrected after finding the Lutscher and Donnay 2024 extension."
    - "Real example: \"no clear shift\" changed to \"mixed\", the abstract's word."
    - "Red-team re-audit 2026-12-13, verdict minor: abstracts of Voigtlander 2015, Cantoni 2017, Huang 2018, Yanagizawa-Drott 2014, Adena 2015 and Kalla 2018 re-fetched on OpenAlex; all numbers match. Ellul's steps re-checked against the Wikipedia article text. Two loose phrases fixed: the glossary said few believe hard propaganda, which no source states; the real example said students were compared just before and just after the change, a design detail not in the abstract."
redteam_fix_r1: {date: 2026-12-26, changed: "Voigtlander sentence reworded in own words; the Huang bullet now carries the held China study that bounds it."}
carryback_p8: {date: 2026-12-26, added: [straus-2007-hate-radio, shen-2025-forced-selective-propaganda, coppock-2020-political-advertising, pfander-2025-news-judgements-meta], thin_lines_changed: 0, twins_14: {date: 2026-12-27, added: [dechene-2010-truth-effect-meta], thin_lines_changed: 2, changed: "Huang bullet given its design and its later extensions; the repetition line set against the held meta-analysis; Pfander authors close to Mercier"}}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the added notes: straus-2007 (disputes radio as a main cause), shen-2025 (six experiments, 5,165 people), coppock-2020 (59 experiments), pfander-2025, dechene-2010, and the rewritten huang-2018 bullet (598 crowdsourced volunteers, 0.069 on a 0 to 1 scale, later extensions). All match. The red-team C1 line on Voigtlander and the two twin lines are cured. carryback.py at min-score 5: no lead left that changes the narrow or the strong version of the claim. Grade contested unchanged. Fix in place: the Boundary list (childhood, years of schooling, state monopoly) was headed as if it covered all supporting evidence, but the radio studies and the Chinese experiments under Evidence concern adults; the heading now names the schooling evidence only. wording_check: 0 prose hits.", verdict: minor}
---
## Claim
Ellul argued that modern propaganda is a permanent, many-channel environment that aims at action and conformity more than belief, and that people take part in it willingly; the strong version of near-total effect is unsupported, while a narrow version has support: years of state-controlled schooling, in one case together with a youth organisation and state media, shift attitudes, and crude propaganda can deter dissent without persuading.

## Mechanism
The steps are Ellul's claims in [[ellul-1965-propaganda]], as secondary descriptions report them. The book was not opened and it contains no measurements.

1. A technological mass society produces more events than a person can judge alone.
2. People want ready opinions about those events. The audience is a partner, not a victim.
3. Propaganda fills school, work, media and small groups at once. No single message carries it.
4. Integration propaganda works slowly and fits people to a way of life. Agitation propaganda works fast and pushes people to act against an enemy.
5. The target is action. Once a person has acted, the person defends the act.
6. Because all channels agree, there is no outside position from which to doubt.

Ellul's categories have no agreed measure and cannot fail a test as stated. The model is a lens.

## Boundary conditions
The long-exposure evidence comes from a narrow set of conditions. The Chinese exposure was years of schooling ([[cantoni-2017-curriculum-ideology]]). The German one mixed school, the Hitler Youth, and radio, print and film ([[voigtlander-2015-nazi-indoctrination]]), so it cannot be put down to schooling alone. The conditions are:
- Childhood and adolescence, not adulthood.
- Years of exposure, not single messages.
- A state monopoly over school and media.
- A local culture already leaning the same way.

Outside those conditions, the adult studies cited below, from United States elections, find average effects near zero.

## Evidence
- [[voigtlander-2015-nazi-indoctrination]]: cohort comparison using German surveys from 1996 and 2006. People raised under the regime held more anti-Semitic views decades later than cohorts born before or after. The share of committed anti-Semites in those cohorts was 2 to 3 times the share in the whole population. The effect was largest in districts that had voted for anti-Semitic parties before 1914. Observational design.
- [[cantoni-2017-curriculum-ideology]]: natural experiment from the staggered rollout of a new Chinese high-school curriculum between 2004 and 2010. Students under the new textbooks reported views closer to those the government intended. Evidence on behaviour was mixed. Sample size: not verified.
- [[adena-2015-radio-nazis]]: observational study of radio access in Germany. Radio slowed Nazi growth while it carried pro-government news and helped the party after the takeover. No effect sizes verified.
- [[yanagizawa-drott-2014-propaganda-rwanda]]: village-level radio reception in 1994. The paper attributes about 51,000 perpetrators, roughly 10% of the violence, to one station. The size is disputed. [[straus-2007-hate-radio]], working from timing, broadcast content and perpetrator interviews, rejects radio as a primary cause and finds conditional effects only. The note also records a 2018 critique that reception is a weak proxy for listening.

These are single primary studies. None is a replication or meta-analysis, and none tests the total-environment idea itself. The grade is `contested`.

## Best counter-evidence
- [[huang-2018-hard-propaganda]]: a survey experiment in China with 598 volunteers from a crowdsourcing site. Pooled over three real messages, crude state propaganda lowered opinion of the regime; the mildest message did not do so significantly. It also lowered stated willingness to protest, by 0.069 on a 0-to-1 scale, because it signalled state strength. This counts against belief control and fits Ellul's point that the target is conduct. One experiment in one country. The source note records extensions by overlapping outside teams in Venezuela, the United States and Turkey, none with a note of its own and none a direct replication: the pattern is similar in Venezuela, and in Turkey the put-off effect on protest was weaker during an election campaign. A later study in China bounds the result: in six survey experiments with 5,165 respondents, an ordinary state-media article raised pro-regime attitudes when people were made to read it and did not move those who chose it ([[shen-2025-forced-selective-propaganda]]). The outcome was measured in the same session, the articles were not crude, and the result reverses the author's registered prediction.
- [[adena-2015-radio-nazis]]: Nazi radio moved people most where anti-Semitism was long established and pushed the other way where it was not.
- [[kalla-2018-minimal-persuasive-effects]]: 40 pooled field experiments plus 9 new ones, average persuasion effect zero in United States general elections. A different team reached the same result for advertising: 59 randomized experiments with 49 real advertisements on about 34,000 people, with small effects for every sender, receiver and context tested ([[coppock-2020-political-advertising]]).
- [[mercier-2020-not-born-yesterday]]: people filter messages by source and prior belief. Accounts of the book add that volume and repetition are weak; on repetition a held meta-analysis of 51 studies points the other way, since repeated trivia statements were rated truer ([[dechene-2010-truth-effect-meta]]). A preregistered meta-analysis of 194,438 participants found people rate true headlines well above false ones and err more by doubting true news ([[pfander-2025-news-judgements-meta]]); its second author has published with Mercier, so it is not an arm's-length test.
- The ledger grades [[mass-persuasion-is-easy]] `dead`.

## Rival explanations
- Independent people responding to the same signal. Cohorts raised under a regime also shared war, loss and scarcity. Those experiences, not the lessons, may explain their later views.
- Selection, not influence. Propaganda is aimed at, and received best in, places that already agree. Radio effects tracked prior prejudice.
- Compliance without belief. See [[preference-falsification]]. The ledger grades [[preference-falsification-and-sudden-cascades]] `contested`.
- Coordination, not persuasion. A broadcast tells already-willing people that others will act. The Rwanda spillover result points this way.

## Real example
China's high-school textbook reform, 2004 to 2010. The government rewrote the curriculum, and provinces adopted it in different years. [[cantoni-2017-curriculum-ideology]] compared students taught from the old books with students taught from the new ones. Students taught from the new books held more favourable views of China's governance and were more sceptical of free markets. Evidence on their behaviour was mixed. The case fits Ellul's slow integration channel and shows the gap between stated attitude and action.

## How to use it
- Trading: in markets with state-directed media, unanimous official messaging is a signal of state intent and capacity. It is weak evidence of what holders privately believe. Mechanism only.
- Marketing: saturation buys familiarity and a sense that "everyone does this", not conviction. Durable habits form through long, repeated, lived exposure, not a burst. Use only true claims.
- Sales and organisations: what people repeatedly do together plausibly shapes them more than what they are told once. No size is verified.

## How it fails or backfires
- Heavy-handed messaging lowers approval while it enforces quiet.
- The model assumes strong effects. Check the measured size first.
- Because conformity can hide dissent, a saturated public can look stable and not be. The ledger grades [[spiral-of-silence]] `contested`.

## Diagnostic questions
1. Is exposure years long and many-channel, or a short campaign?
2. Does the sender control school, media and workplace, or do rivals reach the audience?
3. Did the audience already lean this way before exposure?
4. Is the measured outcome belief, stated attitude or behaviour?
5. Would people pay a cost for saying otherwise?
6. Does the message persuade, or does it signal what is safe to do?
