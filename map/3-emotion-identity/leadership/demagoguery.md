---
id: demagoguery
type: model-card
title: Demagoguery
branch: 3
grade: contested
sources: [lowenthal-1949-prophets-deceit, bos-2020-populist-identity-framing, selb-2018-hitler-speeches, mercier-2017-how-gullible, kalla-2018-minimal-persuasive-effects, coppock-2020-political-advertising, yanagizawa-drott-2014-propaganda-rwanda, adena-2015-radio-nazis, straus-2007-hate-radio, amsalem-2020-framing-meta-analysis, kalla-2020-exclusionary-attitudes]
related: [charisma, identity-leadership-model, propaganda, ingroup-and-outgroup, collective-narcissism, moral-outrage, epistemic-vigilance, le-bon-group-mind, hoffer-true-believer, collective-action-framing, affective-polarization, inoculation-theory]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
carryback_p8: {date: 2026-12-26, added: [straus-2007-hate-radio, amsalem-2020-framing-meta-analysis, kalla-2020-exclusionary-attitudes], thin_lines_changed: 2}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: straus-2007 (radio not a primary cause, conditional effects), amsalem-2020 (138 experiments, no sizes given), kalla-2020 (6,869 voters, 0.04 to 0.08, at least four months), and the four second-hand studies as recorded in the bos-2020, yanagizawa-drott-2014, selb-2018 and coppock-2020 notes. All match; none carries weight. Absence lines tried by library grep for populist, demagogue, xenophobia and scapegoat (13 notes): no replication of the 15-country experiment and no pooled test of demagogic speech is held. carryback.py at min-score 5: the 2020 book repeats the cited 2017 review, the rest are advertising, canvassing or chatbot studies. Labels match the two dead claims.", fix: "Two Rwanda lines narrowed to the note as it stands: 'served as a natural experiment' became an observational comparison of villages with and without reception, since the note says the natural-experiment reading is not verified; 'state backing and local enforcement raise the effect' became the setting in which the result was found, since no comparison is recorded.", verdict: minor}
glossary:
  demagoguery: Leadership by speech that binds an in-group against a blamed out-group and offers the speaker as the remedy.
  agitator: Lowenthal and Guterman's term for a speaker who keeps grievance alive instead of solving it.
  anti-elitist frame: A message that blames political elites for a harm done to ordinary people.
  relative deprivation: The feeling of having less than one's group deserves compared with others.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands. The positive claim rests on one unreplicated survey experiment and disputed observational studies; the popular version is the dead ledger claim mass-persuasion-is-easy."
    - "Abstracts of Bos 2020, Selb and Munzert 2018, Kalla and Broockman 2018, Coppock 2020, Yanagizawa-Drott 2014 and Adena 2015 re-fetched on OpenAlex; all numbers match."
    - "Fix: the one-sided-settings bullet cited only Kalla and Broockman; the Selb and Munzert runoff result, which is the direct evidence, is now cited there."
    - "Lowenthal and Guterman is framed as a catalogue of technique with no audience data. The card is written for detection and refuses scapegoat campaigns."
---
## Claim
Demagogic speech gathers and mobilises people who already hold a grievance by naming an enemy and a saviour, but it converts few people who did not hold that grievance.

## Mechanism
1. A population holds a diffuse discontent: economic, political or cultural.
2. The speaker turns the discontent into a grievance and ties it to a named enemy, such as foreigners, the government or the media. [[lowenthal-1949-prophets-deceit]]
3. The speaker defines "ordinary people" as the in-group and the enemy as the threat to it. [[bos-2020-populist-identity-framing]] See [[ingroup-and-outgroup]].
4. The speaker presents the movement and the leader as the only remedy. [[lowenthal-1949-prophets-deceit]]
5. The grievance is not solved. Keeping the conflict alive keeps the leader needed. [[lowenthal-1949-prophets-deceit]]
6. People who already agree hear their view said in public. That tells them others share it and makes joint action easier.

Step 6 is this card's reading of the evidence below. The 1949 catalogue describes what agitators say. It measured no audience effect.

## Boundary conditions
- It works on prior grievance. People who felt relatively deprived were more open to mobilisation by populist frames. [[bos-2020-populist-identity-framing]]
- It works on prior prejudice. Nazi radio moved people most in places with a long record of anti-Semitism and pushed the other way where there was little. [[adena-2015-radio-nazis]]
- The choice of enemy matters. Blaming elites showed the clearest persuasive power; the abstract does not report the same for blaming immigrants. [[bos-2020-populist-identity-framing]]
- One-sided settings help. Persuasion is rare where a rival side answers and party cues are strong. [[kalla-2018-minimal-persuasive-effects]] The one positive result for Hitler's speeches came in a short, one-sided campaign. [[selb-2018-hitler-speeches]]
- The Rwandan radio result came under state backing and local enforcement. It may not carry over to settings without them. [[yanagizawa-drott-2014-propaganda-rwanda]]

## Evidence
- Survey experiment, 15 European countries, N = 7,286: the anti-elitist identity frame persuaded and mobilised. No effect size verified. Not confirmed as preregistered. No direct replication was found. The note records a companion experiment by two members of the same team, with no source note: populist messages widened the perceived divide between the people and out-groups only in some cases, with small effects and no regional pattern. [[bos-2020-populist-identity-framing]]
- Rwanda, 1994: an observational study compared villages with and without reception of one radio station. It attributes about 51,000 perpetrators, roughly 10% of the violence, to that station. Spillover to nearby villages exceeded the direct effect for militia violence. Two critiques dispute the size or the inference. One, written before this study from timing, broadcast content and interviews with convicted perpetrators, rejects radio as a primary cause and finds only conditional media effects. [[straus-2007-hate-radio]] The other, recorded in the note, argues that reception is a weak proxy for listening. A 10% share is consistent with radio as a secondary factor. [[yanagizawa-drott-2014-propaganda-rwanda]]
- No replication, meta-analysis or large preregistered study tests demagogic speech itself. The nearest held pool is a meta-analysis of 138 political framing experiments: medium effects on attitudes and emotions, negligible effects on behaviour, and small effects where opposing frames compete. It covers framing in general. [[amsalem-2020-framing-meta-analysis]] The grade cannot exceed contested.
- The popular version, the spellbinding orator who converts a nation, is the ledger claim [[mass-persuasion-is-easy]], graded dead. The related [[mass-formation-psychosis]] is also dead.

## Best counter-evidence
- Hitler's speeches from 1927 to 1933 had a negligible effect on Nazi vote share, except in the 1932 presidential runoff. The note records a similar design applied to the one-sided 1896 Bryan tour in the United States: about one percentage point of vote share per visit, small and not zero. It has no source note. [[selb-2018-hitler-speeches]]
- A meta-analysis of 40 field experiments plus 9 new ones found an average persuasive effect of zero for campaign contact in United States general elections. [[kalla-2018-minimal-persuasive-effects]]
- In 59 randomised experiments on about 34,000 people, 49 real campaign advertisements had small effects whatever the sender, receiver, content or context. The note records a 2026 conceptual replication in Canada, 15 advertisements and 3,346 respondents, with very small effects; it has no source note. [[coppock-2020-political-advertising]]
- A review of demagoguery, propaganda and advertising concludes that false messages are accepted mainly when they fit existing beliefs. [[mercier-2017-how-gullible]]
- Limit of this counter-evidence: it measures conversion of votes, mostly in one country. It does not measure mobilisation of people already inside a movement. Nor does it show that nothing persuades: in three preregistered canvassing experiments with 6,869 voters by the same authors, arguments alone changed nothing, while a non-judgemental exchange of personal stories lowered exclusionary attitudes by d = 0.04 to 0.08 for at least four months. [[kalla-2020-exclusionary-attitudes]]

## Rival explanations
- **Selection, not influence.** The aggrieved choose the demagogue. The crowd at the rally was hostile to the enemy before it arrived.
- **Independent people responding to the same signal.** A slump or a defeat moves many people at once. The speaker rides the shift and is credited with causing it.
- **Coordination, not persuasion.** The speech changes no beliefs. It shows each listener that others agree and that acting is safe. The Rwandan spillover result fits this. [[yanagizawa-drott-2014-propaganda-rwanda]]
- **Organisation.** Party networks, local enforcers and money do the work.

## Real example
Radio in Germany before and after 1933. While radio carried pro-government news, areas with reception saw slower Nazi growth. After Hitler became chancellor and radio turned pro-Nazi, the effect reversed. Later, broadcasts were followed by more anti-Semitic acts, mainly where anti-Semitism was already old. The same messages repelled listeners in places without that history. No effect sizes are verified. [[adena-2015-radio-nazis]]

## How to use it
This card is for detection and resistance. Building a campaign on a scapegoat is out of scope.
- **Analysis.** Size the prior grievance first. The speech predicts little without it.
- **Marketing and sales.** A brand may name a real problem its product solves, with real proof. Inventing an enemy is the demagogic move and should be refused.
- **Trading.** Communities that blame a named villain, such as short sellers or institutions, show the same frame. See [[meme-stocks]] and [[short-squeezes]]. The frame binds the group; it carries no information about price.
- **Defence.** Warn audiences about the grievance-enemy-saviour pattern in advance. See [[inoculation-theory]] and [[prebunking]].

## How it fails or backfires
- Audiences without the grievance reject the message and may move away. [[adena-2015-radio-nazis]]
- The demagogue must keep the conflict alive. A solved grievance ends the need for the leader. [[lowenthal-1949-prophets-deceit]]
- Analysts overrate the speaker and miss the conditions. Removing the speaker then changes less than expected.

## Diagnostic questions
1. Was the grievance measurable before the speaker appeared?
2. Does the message name an enemy and offer the speaker as the only remedy?
3. Does the speaker propose to solve the problem, or to keep fighting?
4. Are new supporters converts, or people who already agreed and now act?
5. Is there a rival voice with equal reach?
6. What organisation turns the speech into action on the ground?
