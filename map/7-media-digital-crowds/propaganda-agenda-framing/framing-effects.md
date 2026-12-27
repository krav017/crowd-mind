---
id: framing-effects
type: model-card
title: Framing
branch: 7
grade: solid
sources: [tversky-1981-framing-decisions, amsalem-2020-framing-meta-analysis, chong-2007-framing-competitive-democracies, kahneman-1979-prospect-theory, kalla-2018-minimal-persuasive-effects, coppock-2020-political-advertising, ruggeri-2020-prospect-theory-replication, klein-2014-many-labs, wulff-2018-description-experience-meta, brown-2024-loss-aversion-meta-analysis, walasek-2024-loss-aversion-meta, gal-2018-loss-of-loss-aversion]
related: [prospect-theory, loss-aversion-model, heuristics-and-biases, agenda-setting, propaganda, collective-action-framing, source-credibility, inoculation-theory]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "diff against 81371a7 read. All twelve cited notes opened; the added sentences on ruggeri-2020 (4,098 people, 19 countries, 94%), klein-2014 (13 effects, 10 consistent, the other three named in the note), wulff-2018, brown-2024 (1.955), walasek-2024 (1.31), gal-2018 and the two second-hand studies (d = 0.60; 15 Canadian advertisements) compared with the notes. Independent units counted for solid: the 1981 team, the Many Labs replication, chong-2007 and the amsalem-2020 meta-analysis. The grade covers the shift in stated preferences and attitudes; the card says the two limits are less secure. Carryback list from score 3, replication sections, the ledger claim loss-aversion and the absence lines tried by grep over library. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  equivalence framing: two wordings of logically identical outcomes, such as lives saved versus lives lost
  emphasis framing: two messages that stress different considerations about the same issue, such as free speech versus public safety
  frame competition: a setting where the audience meets opposing frames at the same time
  frame strength: how compelling an audience finds the consideration a frame stresses
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade solid stands for the bounded claim only. Amsalem and Zoizner 2020 is a meta-analysis of 138 experiments; Chong and Druckman 2007 and Tversky and Kahneman 1981 are separate teams. The equivalence leg has an independent bias-corrected reappraisal (Steiger and Kühberger 2018), now in the Tversky note. No ledger claim exists, so nothing is out-graded."
    - "Abstracts of Amsalem 2020, Chong 2007, Tversky 1981, Kalla 2018 and Coppock 2020 re-fetched on OpenAlex. 138 experiments, 40 plus 9 field experiments, 59 experiments, 49 advertisements and 34,000 people all match. 4,098 participants, 19 countries and 94% trace to the verified prospect theory note."
    - "Fix 1: the evidence-gap bullet was out of date after the Tversky note gained the reappraisal. Replaced with a heterogeneity bullet that cites it (d = 0.52 read in the opened abstract)."
    - "Fix 2: one sentence added to the grade line saying the meta-analysis probably pools the Chong and Druckman experiments."
    - "Red-team re-audit 2026-12-13, verdict fail, fixed in place; grade solid kept. (1) The grade line said three independent teams agree on the bounded claim. They do not: the 1981 paper tests neither limit and the behaviour limit rests on one meta-analysis. Rewritten to say which leg has which support. (2) The Coppock study is 59 survey experiments, not field experiments; the bullet label and this block had called both field results. Relabelled. (3) Two statements about timing (largest effects and most outcomes measured minutes after exposure) trace to no opened page. Replaced with what is known. (4) The Ruggeri 2020 result ran nine words in step with its abstract. Reworded. (5) The real example gives disease-problem details that are not in the opened 1981 abstract; they were confirmed on the Wikipedia page for the framing effect, opened 2026-12-13. Abstracts of Amsalem 2020, Chong 2007, Tversky 1981, Steiger 2018, Ruggeri 2020 (PubMed), Kalla 2018 and Coppock 2020 re-fetched; all numbers match. Three more fixes in the same pass. (6) The Kalla result was stated without its scope; it covers United States general elections only, now said. (7) The Coppock bullet now names the one campaign it tested. (8) 'A counter-frame cancels most of the effect' went beyond both sources, which say small and altered but not eliminated; reworded."
    - "Weakest leg: negligible effects on behaviour rest on the one meta-analysis; the Kalla and Coppock field results bound persuasion in general and are not framing tests. The publication-bias question for the meta-analysis stays open. A ledger claim for framing should be written."
skeptic_cut_2026_12_19h:
  date: 2026-12-19
  auditor: skeptic
  verdict: minor
  scope: "Two cuts that follow the sentence amsalem-2020-framing-meta-analysis withdrew today (mostly survey experiments, outcomes measured minutes after exposure). The body was read for every statement on the timing, durability or design of framing experiments. last_checked left as it was."
  cuts:
    - "Best counter-evidence, Timing: the second sentence is cut ('The source note says most outcomes are measured soon after exposure, but that is the librarian's reading, not a figure from an opened page.'). The source note no longer says it. The bullet now reads: 'Timing. The opened abstracts do not report how long framing effects last.' The Amsalem abstract was re-opened today at OpenAlex and Crossref and has no word on timing."
    - "Boundary conditions, first bullet: 'and one exposure' is cut. No source note of this card says framing experiments use one exposure. The Amsalem note now states that its abstract does not say what kind of experiments were pooled. The coppock-2020 note records a single forced exposure, but for advertising experiments, which this card cites only as a bound on persuasion in general."
  not_changed:
    - "'Tested mostly with a single frame' stays: the chong-2007 note says it in its Thesis. For the librarian: that sentence is not in the Chong abstract (opened today at OpenAlex), which gives no share of one-frame experiments."
    - "Evidence, meta-analysis bullet (138 experiments; medium, negligible, small) and Best counter-evidence, behaviour and publication-bias bullets: match the Amsalem note."
    - "Diagnostic question 4 and the rival explanation on demand effects are a question and a rival account, not statements about a source."
  grade_effect: "none. Status stays verified."
carryback_p8: {date: 2026-12-27, added: [ruggeri-2020-prospect-theory-replication, klein-2014-many-labs, wulff-2018-description-experience-meta, brown-2024-loss-aversion-meta-analysis, walasek-2024-loss-aversion-meta, gal-2018-loss-of-loss-aversion], thin_lines_changed: 0}
---
## Claim
How an option or issue is described shifts stated preferences and attitudes, but the shift shrinks under competing frames and barely reaches behaviour.

## Mechanism
Two mechanisms share one name.

Equivalence framing:
1. A choice is worded as gains or as losses from a reference point. The outcomes are identical.
2. People judge gains and losses differently. They prefer a sure gain and gamble to avoid a sure loss. See [[prospect-theory]].
3. The wording sets the reference point, so the preferred option flips.

Emphasis framing:
1. An issue has many sides. A message stresses one of them.
2. The stressed consideration becomes easier to recall and weighs more in the judgment.
3. The stated attitude moves toward what that consideration implies.
4. A rival frame makes a second consideration equally available. The audience then compares them, and the stronger argument wins.

## Boundary conditions
- Tested mostly with a single frame. How long the shift lasts is not established by any opened abstract.
- Small when opposing frames are both present, which is the normal state of a public debate.
- Negligible for behaviour, as opposed to stated attitudes and emotions.
- Quality of the frame matters more than repetition.
- The classic choice problems are mostly hypothetical and chosen from description. People who learn the odds by trying choose differently from people who read them, across a large pool of studies ([[wulff-2018-description-experience-meta]]).

## Evidence
- Founding experiments. Tversky and Kahneman gave respondents choice problems in two wordings with identical outcomes. Preferences shifted in a predictable direction and reversed for money and for lives lost ([[tversky-1981-framing-decisions]]). Sample sizes and percentages: not verified.
- Underlying theory and replication. Prospect theory explains the shifts by reference dependence, and it reports that people answer the same choice differently when it is presented differently ([[kahneman-1979-prospect-theory]]). A 2020 rerun of the original prospect theory items with 4,098 participants in 19 countries replicated 94% of them, though effects were somewhat weaker ([[ruggeri-2020-prospect-theory-replication]]). That is not a direct rerun of the 1981 framing problems.
- Multi-lab test. Gain and loss wording was one of 13 effects tested by the first Many Labs project. Ten replicated consistently, and the three that were weak or failed were other effects ([[klein-2014-many-labs]]). A later paper gives the framing result there as d = 0.60 (Steiger and Kühberger 2018, recorded in the tversky-1981 note; no source note of its own).
- Meta-analysis of emphasis framing. A pooling of 138 political framing experiments found medium effects on attitudes and emotions, negligible effects on behaviour, and small effects in designs with competing frames ([[amsalem-2020-framing-meta-analysis]]). Numeric effect sizes: not verified.
- Competition. Experiments on urban growth and on an extremist group's right to rally found that frame quality counts for more than repetition, and that competition changes a frame's influence without removing it ([[chong-2007-framing-competitive-democracies]]).
- Persuasion bound. These two studies test persuasion in general, not framing. In United States general elections, real campaign contact moved candidate choice by about zero on average in a meta-analysis of 40 field experiments plus 9 new ones ([[kalla-2018-minimal-persuasive-effects]]). That result does not cover other kinds of contest. Across 59 survey experiments with 49 real advertisements from the 2016 United States presidential campaign and about 34,000 people, effects were small and did not vary much by message content ([[coppock-2020-political-advertising]]). A 2026 test of 15 advertisements in a Canadian election agrees (Déry and colleagues, recorded in that note; no source note of its own).
- Grade. The first part of the claim, that description shifts stated preferences and attitudes, has three independent author teams behind it, one of them a meta-analysis, plus the Many Labs replication of the wording effect and the bias-corrected reappraisal recorded in the Tversky note. That meets the rule for solid. The two limits are less secure. The competition limit rests on the Chong and Druckman experiments and on the meta-analysis, which probably pools them. The behaviour limit rests on the meta-analysis alone. The 1981 paper tests neither limit. The grade covers the claim as worded. "Framing controls public opinion" is not supported. No ledger claim exists yet.

## Best counter-evidence
- Behaviour. The same meta-analysis that supports the card finds negligible effects on what people do.
- Publication bias. Meta-analytic averages can be inflated. Whether the meta-analysis corrected for it was not read.
- Circularity. Frame strength is set by pretest ratings, so "strong frames persuade" risks circularity.
- Timing. The opened abstracts do not report how long framing effects last.
- Heterogeneity. A bias-corrected reappraisal of risky-choice framing found a reliable effect (d = 0.52) whose size varies with the version of the task, so there is no single framing effect. See the replication section of [[tversky-1981-framing-decisions]].
- Loss aversion, one common account of step 2, is disputed in size. One meta-analysis puts the mean coefficient at 1.955 ([[brown-2024-loss-aversion-meta-analysis]]); another, which refitted choice data, gives 1.31 ([[walasek-2024-loss-aversion-meta]]). A critique argues that losses do not outweigh gains as a general rule ([[gal-2018-loss-of-loss-aversion]]). The wording effect has been replicated directly, so it does not wait on that dispute. The explanation for it does.

## Rival explanations
- Information, not framing. Emphasis frames often add facts or arguments. The audience may be updating on content.
- Demand effects. Respondents guess what the survey wants.
- Selection, not influence. In the field, people choose outlets whose frames match their views. Frame and attitude then correlate without transfer.
- Independent people responding to the same signal. An event changes both the language elites use and what the public thinks.
- Source cue. The audience follows the trusted speaker, whatever the frame. See [[source-credibility]].

## Real example
The 1981 paper posed a public health problem about a disease outbreak. One version described the programmes by lives saved, the other by lives lost. The outcomes were the same, and the majority choice reversed between versions ([[tversky-1981-framing-decisions]]). The choices were hypothetical.

## How to use it
- Marketing: test the gain and the loss wording of the same true fact. Expect a difference in stated interest. Confirm it on purchases.
- Sales: lead with the consideration the buyer already weighs most. A competitor will supply the counter-frame, so the argument must be strong.
- Trading: the reference point changes how a holder feels about the same price. See [[loss-aversion-model]]. This describes a mechanism, not a signal to act on.
- Ethics: frame true information only. A frame that hides a material fact is deception.

## How it fails or backfires
- A counter-frame arrives and the effect shrinks to small. It does not vanish.
- Repeating a weak frame adds little.
- Stated attitudes move and behaviour does not, so survey wins do not become sales or votes.

## Diagnostic questions
1. Are the two descriptions logically identical, or do they stress different considerations?
2. Did the audience also meet a rival frame?
3. Is the outcome a stated attitude or an observed behaviour?
4. How long after exposure was the outcome measured?
5. Did the message add new information, so that content, not wording, did the work?
6. Would the audience have followed this source whatever the wording?
