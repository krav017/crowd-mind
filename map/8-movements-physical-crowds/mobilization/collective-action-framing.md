---
id: collective-action-framing
type: model-card
title: Collective action frames
branch: 8
grade: contested
sources: [snow-1986-frame-alignment, benford-2000-framing-processes, benford-1997-insiders-critique, amsalem-2020-framing-meta-analysis, chong-2007-framing-competitive-democracies, vanzomeren-2008-simca, bos-2020-populist-identity-framing, mcadam-1986-high-risk-activism, agostini-2021-collective-action-meta, mcadam-1993-social-ties-activism, opp-1993-dissident-groups-networks, kalla-2018-minimal-persuasive-effects, us-doj-2016-neshoba-murders-report, mcadam-1989-biographical-consequences, da-costa-2023-collective-behavior-review]
related: [framing-effects, resource-mobilization, political-opportunity, networked-protest, moral-outrage, social-identity-theory, ingroup-and-outgroup, demagoguery, narrative-economics, agenda-setting]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: the changed lines against the da-costa-2023 note and the full text (PMC10162496): 0.44 is the largest of the abstract's eight links, a footnote rests it on four studies with N = 1,209, two on value and expectation and two on agreement, and Table 7 leaves it out: match; 138 framing experiments match the amsalem-2020 note. The softer grade sentence is right. Grade unchanged; sources verified and cited; carryback.py at score 5 read. wording_check --cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f read in full. Failed point cured. da-costa-2023 compared with its note and with the abstract re-opened on OpenAlex (10.3389/fpsyg.2023.1096877): 16 reviews and meta-analyses, r = 0.44 for attitudes, expectations or agreement with goals, largest of eight; the three limits are fair. The reading that sets mcadam-1986 beside it is marked as a reading and fits the note (all had applied, 720 and 241). No ledger claim on framing exists, as the card says. The line on no direct test of alignment holds. Grade contested kept. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [agostini-2021-collective-action-meta, mcadam-1993-social-ties-activism, opp-1993-dissident-groups-networks, kalla-2018-minimal-persuasive-effects], thin_lines_changed: 0, r2_handon: {date: 2026-12-27, added: [us-doj-2016-neshoba-murders-report, mcadam-1989-biographical-consequences], thin_lines_changed: 0, changed: "Freedom Summer: the purpose now rests on the federal report; accepted is kept only for the 1989 sample; 1986 supports applicants who withdrew"}, r2_sign58: {date: 2026-12-27, added: [da-costa-2023-collective-behavior-review], thin_lines_changed: 1, changed: "a review of 16 reviews and meta-analyses carried on the link between agreement with goals and taking part (r = 0.44), with three limits; the sentence on independent evidence now names two neighbouring points; the 1964 applicant study set beside it; grade untouched"}, late_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "da-costa-2023 line: r = 0.44 rests on four studies with 1,209 people and is missing from the review's summary table; the sentence on outside evidence follows; grade untouched"}}
glossary:
  collective action frame: A shared reading of a situation that names a wrong, a culprit and a remedy, and calls for joint action.
  frame alignment: The fit between how a person reads a situation and how a movement reads it.
  frame bridging: Linking a movement to people who already hold its view but are not yet connected to it.
  frame amplification: Sharpening a value or belief the audience already holds.
  frame extension: Widening a movement's message to cover concerns the audience has.
  frame transformation: Replacing the audience's old reading of a situation with a new one.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; each is verified: true and status verified after this batch. Re-fetched the abstracts of Snow et al. 1986, Benford and Snow 2000, Benford 1997, Amsalem and Zoizner 2020, McAdam 1986 and Bos et al. 2020. Numbers match: 182 effects, 15 countries and N = 7,286, 138 experiments, 720 and 241 applicants."
    - "Grade contested stands. The three framing papers are one research group. The independent meta-analysis covers issue frames and finds negligible effects on behaviour. No direct test of alignment as a cause of joining. No ledger claim covers the model."
    - "No retraction flags. Counter-evidence is stated fairly and carries real weight. Four rival explanations, ten sections, usable diagnostic questions. No text close to source wording. The marketing line allows only provable claims; the blame-frame risk is flagged."
  fixes:
    - "Best counter-evidence and Real example: 'did not separate' and 'did not predict' overstated McAdam's abstract, which says the groups differed primarily on structural factors; softened in both places."
---
## Claim

People join a movement when its account of what is wrong, who is to blame and what to do fits what they already believe, and organizers work to produce that fit.

## Mechanism

1. A condition exists that people may read as bad luck, as normal, or as an injustice.
2. Organizers offer a frame: this is a wrong, this actor caused it, this action will fix it.
3. They align the frame with the audience in one of four ways: bridging, amplification, extension or transformation.
4. Where the fit holds, people feel the injustice as shared and see themselves as part of a group. See [[moral-outrage]] and [[social-identity-theory]].
5. Felt injustice and group identity raise willingness to act.
6. Opponents, media and the state offer counter-frames. The fit must be kept up in interaction. It is not achieved once.
7. Willingness becomes turnout only when networks and resources carry it. See [[resource-mobilization]].

## Boundary conditions

- Frames move stated attitudes and emotions far more than behaviour.
- Effects shrink when a rival frame is present, which is the normal case.
- Frames work best on people who already hold the grievance.
- The founding paper calls alignment a necessary condition. It does not claim it is sufficient.
- Context limits which frames are available. Organizers do not choose freely.

## Evidence

- [[snow-1986-frame-alignment]]: the founding paper. Four alignment processes, illustrated by fieldwork on religious, peace and neighbourhood movements. The cases illustrate. They do not test.
- [[benford-2000-framing-processes]]: the standard review, by two founders. It places framing beside resources and opportunity. No pooled effects.
- [[vanzomeren-2008-simca]]: meta-analysis of 182 effects. Felt injustice has a medium-sized effect on collective action, stronger when it is emotional. This supports step 5. A later synthesis with one shared author repeats the pattern on a wider base: 1,235 effects from 403 samples and 123,707 people, with emotional injustice among the strongest single motives [[agostini-2021-collective-action-meta]]. Neither tests whether an organizer's frame produced the feeling. Outcomes are mostly intentions.
- [[da-costa-2023-collective-behavior-review]]: a review of 16 systematic reviews and meta-analyses. Its abstract links positive attitudes, expectations or agreement with the goals to taking part at r = 0.44, the largest of the eight links listed there. That is the pattern the claim expects. Three limits apply. The figure is thin: it rests on four studies with 1,209 people, two on valuing the goal and expecting success and two on agreement with goals or values, and the review's own summary table leaves it out. The link is a correlation. And nothing in it shows that an organizer's frame produced the agreement.
- [[bos-2020-populist-identity-framing]]: experiment in 15 countries, N = 7,286. A frame that blames elites persuaded most clearly. People who felt deprived were more open to its mobilising effect. Self-reported readiness, one exposure. A companion experiment by two of the same authors found that such messages widened the felt gap between the people and out-groups only in some cases, and by little (Hameleers and Fawzi 2020, recorded in the Bos note; no source note).
- [[amsalem-2020-framing-meta-analysis]]: 138 political framing experiments. Medium effects on attitudes and emotions.

The three framing papers share authors and count as one source. Evidence from outside that group exists on two neighbouring points. Agreement with the goals goes with taking part, though the pooled figure rests on four studies. Issue frames in political communication move attitudes, across 138 experiments. Neither shows that a movement's frame brings people out. No direct test of alignment as a cause of joining is in the library. No ledger claim covers it. The grade is contested.

## Best counter-evidence

- [[amsalem-2020-framing-meta-analysis]]: effects on behaviour were negligible, and effects under competing frames were small. The framing claim is about participation, which is behaviour.
- [[chong-2007-framing-competitive-democracies]]: under competition, the quality of a frame matters more than its repetition. Loud framing alone does little.
- [[mcadam-1986-high-risk-activism]]: agreement with the cause was not what mainly separated Freedom Summer volunteers from applicants who withdrew. Ties, memberships and past activism were. Everyone in that sample had already applied, so most probably shared the cause to begin with. Read that way, the study fits beside the r = 0.44 above: agreement may mark who comes near a movement, while ties mark who goes through with it. In 1993 the same author and a colleague went back to the same applicants and argued that a tie matters when it backs or opposes the decision, not as mere contact [[mcadam-1993-social-ties-activism]]. That is a refinement, not a second test.
- [[opp-1993-dissident-groups-networks]]: a survey of Leipzig residents, taken in 1990 about the protests of 1989. Per the abstract, opposition groups could not shape what moved the population to march. Discontent joined to a sense of having political influence predicted taking part, and friends were the main setting. This speaks against the part of the claim that gives organizers the work. Answers were given a year later, after the regime fell.
- [[kalla-2018-minimal-persuasive-effects]]: a neighbouring field, not a movement test. Across 49 field experiments, campaign contact in U.S. general elections had an average effect of zero on candidate choice. It does not cover turnout or joining.
- [[benford-1997-insiders-critique]]: a founder lists seven flaws, among them few systematic tests, lists of frames in place of tests, and a focus on leaders. This is self-criticism, not an outside audit.

## Rival explanations

1. **Independent people responding to the same signal.** An event is plainly unjust to most observers. They react alike without any organizer's frame. The frame only names what they already felt.
2. **Selection, not influence.** People who already agree seek out the movement and its messages. Alignment is then a trait of joiners, not an effect of framing. Frame bridging, by its own definition, recruits the already-convinced.
3. **Networks.** People go because friends go. They adopt the frame afterward to explain their choice.
4. **Hindsight.** Movements that grew are said to have had resonant frames. Failed movements with similar frames go unstudied.

## Real example

Freedom Summer, 1964. A Mississippi civil rights organization, COFO, planned that summer's drive to register Black voters ([[us-doj-2016-neshoba-murders-report]]). People applied to take part. McAdam argues that sharing the movement's values made a person readier to go. Values were not the main difference between those who went and those who did not. Of the applicants he compared, 720 went and 241 withdrew, and they differed mainly in memberships, past activism and ties ([[mcadam-1986-high-risk-activism]]). His later follow-up of the same pool says its own no-shows had been accepted, so in that sample the project had not turned them away ([[mcadam-1989-biographical-consequences]]). The case fits the modest version of the model: alignment is a filter for entry, not the engine of turnout.

## How to use it

- Marketing: build the message from a belief the audience already holds. Amplify or bridge. Transformation is rare and slow. Use only claims you can prove.
- Sales: name the problem in the buyer's own terms, name its cause, then show the remedy. Expect a competitor's counter-frame and prepare a stronger argument, not more repetition.
- Markets: a shared story about who is to blame can gather attention fast. See [[narrative-economics]]. Stated agreement is a weak guide to what people then do with money.
- Forecasting: discount stated support. Ask what carries it into action.

## How it fails or backfires

- The frame wins agreement and no one shows up.
- A counter-frame from a credible source cancels it.
- A frame extended to please many audiences loses its core supporters.
- A blame frame aimed at a group can feed hostility. See [[demagoguery]].
- A frame that outruns the evidence damages the source when checked.

## Diagnostic questions

1. Did the audience hold this view before the message, or after?
2. Does the frame name a wrong, a culprit and a remedy?
3. Is a rival frame in circulation, and from whom?
4. Did attitudes move, or did behaviour move?
5. What network or organization turned agreement into turnout?
6. Was the frame called resonant before the outcome was known?
