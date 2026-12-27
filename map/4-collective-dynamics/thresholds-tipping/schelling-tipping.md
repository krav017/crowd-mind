---
id: schelling-tipping
type: model-card
title: Schelling tipping
branch: 4
grade: contested
sources: [schelling-1971-dynamic-models-segregation, schelling-1978-micromotives, card-2008-tipping-segregation, easterly-2009-racial-tipping-point, granovetter-1978-threshold, windrum-2007-empirical-validation-abm, bruch-2006-neighborhood-choice]
related: [threshold-models, critical-mass, committed-minorities, homophily, agent-based-models, feedback-loops, cumulative-advantage, positioning-and-crowding]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f. Sign-5 fail cured. The 2009 reply (PMC4214614, full text by eutils) and the comment's preprint abstract (arXiv 0801.0719v1) opened today: code error and corrected runs, mild preferences (step rule segregates more), strong preferences (both segregate, smooth rule faster), the commenters' weak-preference result, the dispute at the strong end and the Detroit survey point all match. windrum-2007 and bruch-2006 notes read; carryback at score 3 read. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["Shape-of-the-rule bullet: the lead-in 'Mild is not the measured case' is cut. The reply says the race-specific Detroit answers together imply high segregation, while the Black respondents' preference for mixed areas, if shared by all, would imply little, so the lead-in went further than the source."]}
carryback_p8: {date: 2026-12-26, added: [windrum-2007-empirical-validation-abm, bruch-2006-neighborhood-choice], thin_lines_changed: 0, r2_sign5: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "the shape of the preference rule matters most when preferences are mild; written from the 2009 reply (PMC4214614) and the comment's preprint abstract, both opened 2026-12-27"}}
glossary: {tipping point: "the mix at which departures by one group start to feed further departures", tolerance: "the largest share of unlike neighbours a person accepts before moving", regression discontinuity: "a design that looks for a jump in an outcome at a cut-off value of another variable", micro-macro gap: "the mismatch between what individuals want and the pattern their choices add up to"}
---
## Claim
When each person stays in a place only while enough similar people remain, a mixed population can unravel once the mix passes a certain ratio, even if nobody wants the separated result.

## Mechanism
1. Two visible groups share a bounded place: a neighbourhood, a school, a club, a platform.
2. Each person has a tolerance. It is the largest share of the other group that person accepts before leaving.
3. Tolerances differ. The least tolerant members of one group leave first when the mix shifts a little.
4. Their departure changes the mix. Newcomers from the other group often fill the gaps.
5. The new mix now exceeds the tolerance of the next people. They leave too.
6. Past the tipping point each departure triggers the next. The process stops at a new stable state, often near full separation.
7. The end state is more separated than most individuals asked for. Motives cannot be read from the map.

This is the same chain logic as [[threshold-models]], applied to staying and leaving. The two models are companions ([[granovetter-1978-threshold]]).

## Boundary conditions
- People must be able to see group membership and the local mix.
- Moving must be possible and affordable. Lock-in, contracts or housing shortages slow or block the chain.
- The tipping point is not one number. Field estimates differ by city and move with attitudes ([[card-2008-tipping-segregation]]).
- The model shows that mild preferences can be enough for strong sorting when people follow a step rule: they stay up to a limit and leave beyond it. It does not show that such preferences are the actual cause in any real place. A proof of possibility is still useful when unvalidated; the step to actual cause needs outside data ([[windrum-2007-empirical-validation-abm]]).
- The shape of the rule matters most when preferences are mild. A 2006 study argued from its simulations that only step rules give high segregation. A published comment rebuilt the model and disputed that. In their 2009 reply the authors reported an error in their code and gave corrected runs. With mild preferences, the step rule still segregated the city more than a smooth rule did. With strong preferences, both ended highly segregated and the smooth rule got there faster. The commenters agree on the weak end: in their runs smooth rules could give mixing, but only where ethnic preference was weak against chance. They disagree on the strong end, where the commenters found more segregation under a smooth rule and the reply rejects that. The authors also accept that the smooth preferences estimated from a Detroit survey fit with high segregation ([[bruch-2006-neighborhood-choice]], Replication and critique). The founding book's note also records an older survey study, with no source note, in which measured preferences had a different shape from the assumed one and still pointed to mixed neighbourhoods being hard to sustain.

## Evidence
- [[schelling-1971-dynamic-models-segregation]]: the founding paper. It is theory with no field data. A simulation of two groups moving across a space, plus an analysis of a bounded area, shows that movement produces more separation than individual preferences ask for.
- [[schelling-1978-micromotives]]: the book version. It adds the general warning about the micro-macro gap.
- [[card-2008-tipping-segregation]]: an observational study of United States census tracts, 1970 to 2000, using a regression discontinuity design. White population growth dropped sharply once the minority share of a tract passed a city-specific level. Estimated tipping points ranged from 5% to 20% minority share.

The field evidence is one observational study against one critique. The note for [[card-2008-tipping-segregation]] records a same-design study in Sweden that also reports a drop in native population growth past a tipping point; it has no source note yet and does not count toward the grade. No replication, meta-analysis or large preregistered study is in the library. The grade is contested. No ledger claim on neighbourhood tipping exists yet.

## Best counter-evidence
- [[easterly-2009-racial-tipping-point]] tested the model on similar tract data for the same decades. It concludes the model "largely fails the tests". White departure was larger from tracts that began heavily white than from mixed tracts. The model predicts the reverse.
- The two studies test different predictions. Neither settles the question.
- In [[card-2008-tipping-segregation]] rents and house prices showed little sign of a jump at the tipping point.
- The design is observational. It cannot rule out every outside cause of a jump.

## Rival explanations
- **Independent people responding to the same signal.** A plant closes, a school is rezoned or a highway opens. Many households leave for the same outside reason. Nobody reacted to a neighbour's departure.
- **Selection, not influence.** People who were going to leave anyway, because of age, income or job, are concentrated in certain tracts.
- **Discrimination and policy.** Lending rules, steering by agents and zoning sort people directly. No resident preference is needed.
- **Prices.** Households sort by what they can pay.

## Real example
United States census tracts, 1970 to 2000. Two studies used tract data for these decades and reached opposite headlines. One found tipping-like jumps in white population flows in most cities studied ([[card-2008-tipping-segregation]]). The other found that the model's wider predictions mostly failed ([[easterly-2009-racial-tipping-point]]).

## How to use it
- Analysis: when a mixed group turns uniform, do not infer strong preferences. Test the rivals first.
- Marketing and sales: a community, venue or brand used by two distinct audiences can lose one of them quickly once that audience feels outnumbered. Track the mix among real active users.
- Markets: a venue or holder base shared by two kinds of participant, such as long-term holders and short-term traders, may thin on one side as the other grows. This describes a possible mechanism. It gives no threshold, timing or direction.

## How it fails or backfires
- Quoting one tipping percentage as a law. The field range is wide and local.
- Blaming residents' preferences when rules or prices did the sorting.
- Announcing a tipping point can create one, if people leave because they expect others to leave. See [[feedback-loops]].

## Diagnostic questions
1. Can people see group membership and the current mix where they are?
2. Did departures speed up after the mix passed some level, or was the rate steady throughout?
3. Did an outside event hit the area at the same time?
4. Did prices move at the supposed tipping point?
5. Were rules, lenders or gatekeepers sorting people before anyone chose?
