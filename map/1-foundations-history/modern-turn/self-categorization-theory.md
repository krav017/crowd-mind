---
id: self-categorization-theory
type: model-card
title: Self-categorization theory
branch: 1
grade: contested
sources: [turner-1987-rediscovering-social-group, abrams-1990-self-categorization-influence, hornsey-2008-historical-review, barreto-2017-prototypical-leaders, steffens-2021-leader-prototypicality, reicher-1995-side-model, huang-2016-anonymity-conformity-meta, stott-2018-normative-dimensions-riot, bond-1996-culture-conformity, postmes-1998-deindividuation, chu-2026-anonymity-cyber-aggression, balliet-2014-ingroup-favoritism-meta]
related: [social-identity-theory, social-identity-model-of-crowds, elaborated-social-identity-model, deindividuation-and-side, identity-leadership-model, informational-conformity, normative-conformity, group-polarization]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
glossary:
  depersonalization: "Seeing oneself as an interchangeable member of a category instead of a unique person; not a loss of self."
  salience: "Which level of self-definition, personal or group, is switched on in a given situation."
  prototype: "The position or person that best represents what the group is, in contrast to other groups."
  referent informational influence: "Conforming to what defines one's own category, not to pressure from individuals."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "Red-team re-audit 2026-12-13: abstracts of Abrams 1990, Barreto 2017, Steffens 2021, Huang and Li 2016 and Stott 2018 re-fetched on OpenAlex; all numbers match. Fixes: the claim said influence flows only from the in-group, but the Abrams abstract reports out-group influence rising in private, so only became mainly and the private-response result was added to Evidence and Best counter-evidence; the month August and the word retrospective were not in the Stott abstract and were removed; reicher-1995-side-model was in sources but uncited in the body and is now cited."
    - "each cited source note opened; abstracts of the load-bearing sources re-fetched at OpenAlex; numbers traced; grade checked against the ledger claims"
carryback_p8: {date: 2026-12-26, added: [bond-1996-culture-conformity, postmes-1998-deindividuation, chu-2026-anonymity-cyber-aggression, balliet-2014-ingroup-favoritism-meta], thin_lines_changed: 1}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the four added notes: bond-1996 (Asch results shift with culture and period; the same limit stands in the abrams-1990 note), postmes-1998 (60 studies, authors of the model), chu-2026 (80 studies, 57,725 participants, r = .463, group norms not known to be coded), balliet-2014 (0.32, 0.19, 0.42). All match. Thin line on abrams-1990: library grep for self-categorization and in-group influence finds no direct replication. carryback.py at min-score 5: the leads left are other Asch studies with no group label, a review by the same school, and tiratelli-2021, none of which tests the claim. No ledger claim covers the theory. Grade contested unchanged. wording_check: 0 prose hits.", verdict: pass}
---
## Claim
When a shared category becomes salient, people define themselves as interchangeable members of it and take its norms as their own, so influence flows mainly from those seen as in-group.

## Mechanism
1. Levels. The self can be defined at several levels, from unique person to member of a group.
2. Salience. The situation switches one level on. A contrast with another group is a common switch.
3. Depersonalization. At the group level, people see themselves and fellow members as alike on what defines the category.
4. Norm inference. Members work out what the category stands for from what typical members say and do.
5. Influence. Members treat in-group others as valid guides to reality and conform to the category norm.
6. Prototypes. Members who best fit the category gain the most influence.
7. Switching. When the context changes, a different level or category takes over, and behaviour changes with it.

## Boundary conditions
- The category must be salient. A label that nobody is thinking about does nothing.
- The norm must be known or inferable. With no cue to the norm, salience gives no direction.
- Effects of identity vary with culture in the collective-action literature; see [[social-identity-model-of-crowds]].
- Online, only visual anonymity shows a clear link to conformity.
- Depersonalization is not measured directly. It is inferred from outcomes.

## Evidence
- [[turner-1987-rediscovering-social-group]]: the founding book. It was not read; no numbers are verified from it.
- [[abrams-1990-self-categorization-influence]]: three experiments by the theory's own lab, reusing the Sherif, Asch and polarization paradigms. Confederates shaped an emerging norm less as their out-group status became salient. Being observed created pressure when observers were in-group, not when they were out-group. A salient split inside a discussion group blocked convergence. When responses were private, in-group influence fell and out-group influence rose. Sample sizes are not verified. No direct replication was located, preregistered or not. The line-judgment paradigm it reuses gives results that shift with culture and period ([[bond-1996-culture-conformity]]), which limits how far one study in it can carry.
- [[barreto-2017-prototypical-leaders]]: meta-analysis of 35 studies, N = 6,678. Leader prototypicality and leader evaluation correlate at r = .49. Correlational studies give r = .60, experiments r = .35.
- [[steffens-2021-leader-prototypicality]]: meta-analysis, k = 128, N = 32,834. A moderate-to-large effect, stronger among followers who identify more with the group.
- [[huang-2016-anonymity-conformity-meta]]: meta-analysis of 13 articles by authors outside the tradition. Anonymity online goes with more conformity to group norms: weighted mean effect 0.16, and 0.33 for visual anonymity. The authors read this as in line with the anonymity model in [[reicher-1995-side-model]], a theory paper with no numbers. The earlier pooling for that model, [[postmes-1998-deindividuation]], covers 60 laboratory studies and found that anonymous members moved toward the norm of the situation; two of the model's authors wrote it.

The meta-analyses test derived predictions, not depersonalization itself. Both leadership pools have authors who built the theory. The ledger grades [[identity-leadership]] and [[crowds-follow-shared-identity-and-norms]] as contested. No ledger claim covers self-categorization directly.

## Best counter-evidence
- The core process has no direct measure. A theory whose engine is inferred from its outputs is hard to refute.
- The gap between r = .60 in surveys and r = .35 in experiments suggests reverse causation: liked leaders come to be seen as typical.
- [[huang-2016-anonymity-conformity-meta]] found no clear effect for two of three kinds of anonymity, and the overall effect is small.
- [[chu-2026-anonymity-cyber-aggression]]: a meta-analysis of 80 studies with 57,725 participants found anonymity correlated with cyber aggression at r = .463, and its authors read that as support for the older loss-of-restraint account. The pool is correlational and the abstract does not say whether group norms were coded, so it neither tests nor fits the norm reading cleanly.
- [[balliet-2014-ingroup-favoritism-meta]]: in-group favouritism in cooperation is d = 0.32 overall, d = 0.19 when the parties do not depend on each other and d = 0.42 when they do. A bare category does less than a category plus expected reciprocity.
- [[hornsey-2008-historical-review]] discusses limitations of the approach. Its abstract does not list them, so none is credited to it here.
- In [[abrams-1990-self-categorization-influence]], in-group influence dropped when people answered in private and out-group influence rose. Part of the in-group effect may be public compliance, not norms taken as one's own, and influence did not stop fully at the group boundary.
- Salience is often identified after the fact. Then any outcome can be assigned to whichever identity fits.

## Rival explanations
- Normative and informational influence: people conform to be liked or to be right, with no category needed. See [[normative-conformity]] and [[informational-conformity]]. One lab's experiments do not settle it.
- Independent people responding to the same signal: members of a category often share information and interests. They may reach the same view separately, without influencing each other.
- Selection, not influence: people join groups whose norms they already hold. Uniformity inside the group then reflects who joined. See [[homophily]].
- Bounded reciprocity: people follow in-group norms because they expect repayment and fear exclusion, not because the self is redefined.

## Real example
Haringey, London, 2011. Interviewees described a shared anti-police identity that let people from rival postcodes act together. A higher-level category replaced the local ones for the duration of the event. The account rests on 41 interview accounts, gathered shortly after the events and analysed by proponents of the approach. See [[stott-2018-normative-dimensions-riot]].

## How to use it
- Analysis: ask which identity is switched on, and what its norm is, before predicting conduct.
- Marketing: a message from a typical member of the audience's own category should carry more weight than the same message from an outsider. Use real members and real testimony only.
- Sales: establish a true shared category before making a claim. Do not invent one.
- Trading: an investor community with a salient "us against them" frame may discount outside analysis and weight insiders. That is a risk of one-sided information, not a price forecast. See [[meme-stocks]] and [[echo-chambers]].
- Leadership: see [[identity-leadership-model]].

## How it fails or backfires
- Making a category salient also makes its boundary salient. Outsiders may be pushed away.
- Guessing the norm wrong. Salience then amplifies conduct the communicator did not want.
- A spokesperson seen as untypical loses the effect.
- Naming the salient identity only after the behaviour is known.

## Diagnostic questions
1. Which category were people using for themselves at the time, and how do we know from evidence gathered beforehand?
2. Was there a contrast group present or in mind?
3. What did members believe the group norm to be?
4. Did influence stop at the group boundary?
5. Did conduct change when the context made a different identity relevant?
6. Could prior similarity among those who joined explain the uniformity?
