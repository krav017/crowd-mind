---
id: ingroup-and-outgroup
type: model-card
title: Ingroup favouritism and outgroup bias
branch: 3
grade: solid
sources: [tajfel-1971-social-categorization, balliet-2014-ingroup-favoritism-meta, lane-2016-discrimination-laboratory, mullen-1992-ingroup-bias-meta, brewer-1999-ingroup-love, yamagishi-2008-shared-group-membership, romano-2021-national-parochialism, tajfel-1979-intergroup-conflict, rubin-1998-self-esteem-hypothesis, brown-2000-social-identity-theory]
related: [social-identity-theory, self-categorization-theory, shared-fate, identity-fusion, collective-narcissism, affective-polarization, homophily, need-to-belong, moral-outrage, echo-chambers]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
carryback_p8: {date: 2026-12-26, added: [rubin-1998-self-esteem-hypothesis, brown-2000-social-identity-theory], thin_lines_changed: 0}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: rubin-1998 (narrative review of more than 40 studies, no convincing support for the full self-esteem hypothesis), brown-2000 (self-esteem hypothesis among five problems, minimal group effect not disputed), the author correction in romano-2021 (listed on Crossref, not opened). All match. Solid re-counted: three independent meta-analyses (Mullen 1992, Balliet 2014, Lane 2016), and the ledger claim minimal-group-favouritism is solid today. Library grep for minimal group, in-group bias and self-esteem hypothesis (15 notes) and carryback.py at min-score 1: no held replication or critique is missing. Sources all verified and cited; labels match; wording check clean.", verdict: pass}
glossary:
  minimal group: A group created in the laboratory on a trivial basis, with no history, no contact and no shared interest.
  ingroup favouritism: Giving better treatment or ratings to members of one's own group.
  outgroup derogation: Actively harming or downgrading members of another group.
  bounded generalised reciprocity: The expectation that help given inside the group will be repaid by some other member of it.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade solid stands and matches ledger claim minimal-group-favouritism (solid). Three meta-analyses with different first authors: Mullen 1992, Balliet 2014, Lane 2016. Lane is from economics and independent of the other two."
    - "Abstracts of Balliet 2014, Lane 2016 and Mullen 1992 re-fetched on OpenAlex. d = 0.32, 0.19 and 0.42, 137 tests, 441 results and 'roughly a third' all match. 18,411 participants and 42 nations match the verified note."
    - "Fix: '77 experiments' changed to '77 studies', the abstract's word."
    - "The solid grade covers favouritism only. The card says so and keeps hostility and effect size outside it. Tajfel 1971 is framed as the origin and graded against later pooled evidence."
---
## Claim
People treat members of their own group better than outsiders, even when the group is arbitrary, but the effect is small, depends on context, and is mostly help for one's own side, not harm to the other.

## Mechanism
1. A category is made salient: a label, a team, a nation, a side in a dispute.
2. People place themselves and others in it. One identity account says part of self-image now rides on the group, so a favourable gap to other groups feels good. [[tajfel-1979-intergroup-conflict]]
3. A second account says people treat the group as a pool of mutual help. Being generous to members is the entry ticket, and repayment is expected from the group as a whole. [[yamagishi-2008-shared-group-membership]]
4. Either way, choices tilt toward members: more money allocated, more cooperation, better ratings.
5. The tilt grows when members depend on each other and when both sides know who belongs where. [[balliet-2014-ingroup-favoritism-meta]]
6. Preference does not by itself become hostility. That step needs something extra, and the sources here do not settle what. [[brewer-1999-ingroup-love]]

## Boundary conditions
- Strongest in pure allocation tasks between passive recipients, the design used in minimal group studies. [[lane-2016-discrimination-laboratory]]
- Salience and group status change its size. [[mullen-1992-ingroup-bias-meta]]
- It is not universal. In the economics pool about two thirds of results showed no significant discrimination, and gender experiments favoured the opposite gender. [[lane-2016-discrimination-laboratory]]
- Whether real groups show more bias than artificial ones is unsettled. Two meta-analyses disagree.

## Evidence
- Origin: participants sorted on a trivial criterion gave more to anonymous members of their own group, with no personal gain. The clearest pattern was a wish to widen the gap between groups, even at a cost. [[tajfel-1971-social-categorization]]
- Meta-analysis, social psychology: 137 tests, a significant bias of moderate size. No pooled number is given in the abstract. [[mullen-1992-ingroup-bias-meta]]
- Meta-analysis, costly cooperation: d = 0.32 overall, d = 0.19 with no interdependence, d = 0.42 with interdependence. [[balliet-2014-ingroup-favoritism-meta]]
- Meta-analysis, economics with real stakes: 441 results from 77 studies. Significant discrimination in roughly a third of cases, stronger for laboratory-made identities than for ethnicity or nationality. [[lane-2016-discrimination-laboratory]]
- Generality: 18,411 participants in 42 nations cooperated more with fellow nationals, in private and in public. It shares authors with the cooperation meta-analysis, so it is not independent. An author correction is listed on Crossref; it was not opened. [[romano-2021-national-parochialism]]

Grade: solid. Three meta-analyses with different first authors, fields and outcome measures agree on direction. The ledger claim [[minimal-group-favouritism]] is solid. The grade covers favouritism only, not hostility and not a large effect.

## Best counter-evidence
- Size. With mere categorisation the pooled effect is a small d = 0.19. [[balliet-2014-ingroup-favoritism-meta]]
- Direction. A review argues that attachment to the ingroup and negative attitudes to outgroups are independent. The cooperation meta-analysis agrees. [[brewer-1999-ingroup-love]]
- Mechanism. In a dictator game, favouritism appeared when membership was mutually known and not when only the giver knew it. That fits expected repayment, not identity alone. One experiment. [[yamagishi-2008-shared-group-membership]]
- Motive. The identity account in step 2 says bias serves self-esteem. A narrative review found no convincing support for that hypothesis in its full form. [[rubin-1998-self-esteem-hypothesis]] A later review of the theory lists it among five standing problems, and does not dispute the minimal group effect itself. [[brown-2000-social-identity-theory]]
- None of the three meta-analytic abstracts reports a check for publication bias.

## Rival explanations
- Expected reciprocity, not identity. People give because they expect the group to pay back. Bias under private choice in the 42-nation study fits this less well.
- Statistical beliefs, not taste. People may predict that members will behave better. The economics pool finds taste drives the general pattern. [[lane-2016-discrimination-laboratory]]
- Selection, not influence. Outside the laboratory, people choose their groups. Similar people cluster, and that looks like group bias. See [[homophily]]. Random assignment rules this out in the laboratory, not in the field.
- Independent people responding to the same signal. Members of one group often read the same news and face the same incentives. They can act alike with no group motive.

## Real example
The 42-nation cooperation experiment. Each participant played a prisoner's dilemma with a fellow national, a foreigner and a partner of unknown nationality. Cooperation was higher with fellow nationals, to a similar degree across nations. Nations are real groups with history, so this shows reach, not the arbitrary-group effect. [[romano-2021-national-parochialism]]

## How to use it
- Marketing: a real shared membership, such as a profession, a city or a user community, raises cooperation toward the sender. Expect a modest lift. The membership must be true.
- Sales: referrals inside a group work partly because members expect fair dealing from each other.
- Trading: loyalty to a "community" stock or token can be read as favouritism toward one's own side. That is one candidate description of holders, not a signal.
- Online: outgroup hostility drawing engagement is a separate claim, contested: [[moral-outgroup-content-spreads-further]]. Trust moving from institutions to ingroups is a hypothesis: [[trust-migration-from-institutions-to-in-groups]].

## How it fails or backfires
- Inferring hatred from preference. A group that helps its own is not thereby hostile.
- Building "us" by inventing "them". The tactic invites real conflict. See [[affective-polarization]].
- Expecting a large effect.

## Diagnostic questions
1. Is the behaviour extra help for members, or active harm to outsiders? Count them separately.
2. Do both sides know each other's group, and can members repay each other later?
3. Do members depend on each other for an outcome?
4. Did people choose the group, or were they placed in it?
5. Are members reacting to the same outside information?
6. How large is the gap against the base rate for strangers?
