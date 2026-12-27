---
id: charisma
type: model-card
title: Charisma
branch: 3
grade: contested
sources: [weber-1978-economy-society, antonakis-2021-charismatic-speech, degroot-2000-charismatic-leadership-meta, van-knippenberg-2013-charisma-critique, selb-2018-hitler-speeches, antonakis-2010-causal-claims, hogg-2001-social-identity-leadership, steffens-2021-leader-prototypicality, barreto-2017-prototypical-leaders]
related: [identity-leadership-model, demagoguery, freud-leader-identification, le-bon-group-mind, source-credibility, prestige-bias, parasocial-bonds, epistemic-vigilance, obedience-to-authority, finfluencers]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
carryback_p8: {date: 2026-12-26, added: [steffens-2021-leader-prototypicality, barreto-2017-prototypical-leaders], thin_lines_changed: 0}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: the five-country figures in antonakis-2021 (0.52 in person k = 4, 0.21 overall k = 10, 0.01 virtual k = 6), steffens-2021 (k = 128, N = 32,834, no pooled coefficient stated), barreto-2017 (35 studies, N = 6,678, .49 and .35), the 2017 meta-analysis whose abstract could not be opened (van-knippenberg-2013 note) and the 1896 campaign tour, about one percentage point (selb-2018 note). All match; second-hand studies are worded as recorded and carry no weight. Library grep for charisma (8 notes besides the generated bibliography, all cited or opened): no held replication or critique is missing. No ledger claim names charisma. Sources all verified and cited; wording check clean.", verdict: pass}
glossary:
  charismatic authority: Weber's term for rule that rests on followers treating one person as exceptional.
  charismatic signalling: A style of speech, built from learnable verbal and delivery elements, that can be manipulated in an experiment.
  attribution account: The view that followers construct a leader's charisma after the fact to explain the leader's standing.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands. No ledger claim on charisma exists; the causal evidence is one lab plus mixed replications, and the survey meta-analysis is correlational."
    - "Abstracts of Antonakis 2021, DeGroot 2000, van Knippenberg and Sitkin 2013, Selb and Munzert 2018 and Hogg 2001 re-fetched on OpenAlex; Antonakis 2010 on HAL. Numbers match. Weber is framed as history."
    - "Fix: the card said no independent replication was found. Meslec 2020 and Ernst 2021 exist (abstracts opened on Semantic Scholar); the sentence now reports their mixed results."
    - "Open item for the librarian: van-knippenberg-2013-charisma-critique is verified: true but still status: draft; its abstract was re-fetched here and matches the card."
---
## Claim
Charisma is a standing that followers grant to a leader, and a charismatic style of speech can raise effort in small groups, but there is no good evidence that it converts mass audiences.

## Mechanism
The word covers three different models. Keep them apart.

1. **Weber, as history.** Followers treat one person as set apart and gifted. Authority rests on that belief, not on law or custom. It fades when belief fades or the leader goes. This is a typology, not a tested finding. [[weber-1978-economy-society]]
2. **Attribution.** A member who fits the group prototype gains liking and status. Followers then explain that status by personality. Charisma is the result of leadership, not its cause. [[hogg-2001-social-identity-leadership]] See [[identity-leadership-model]].
3. **Signalling.** A speaker uses a charismatic style. Listeners work harder for the shared goal at a cost to themselves, with no change in pay. [[antonakis-2021-charismatic-speech]]

In all three the steps are the same in outline: a leader appears, followers judge the leader as exceptional, and followers give effort or loyalty that pay alone would not buy.

## Boundary conditions
- The tested effect is short-run effort on one task in small groups. It is not votes, loyalty or belief. [[antonakis-2021-charismatic-speech]]
- The effect varies with the social context of the speech. [[antonakis-2021-charismatic-speech]]
- Survey links are stronger at group level than at individual level, and shrink under cleaner measurement. [[degroot-2000-charismatic-leadership-meta]]
- Charisma needs continued belief. It does not survive visible failure well. [[weber-1978-economy-society]]

## Evidence
- Field experiment with temporary workers: a charismatic speech raised output by about 17% over a standard speech. That was similar to the effect of strong financial incentives. Laboratory public goods games: contributions rose by up to 19%. Sample sizes are not verified. Independent replication is mixed: one team found no charisma effect with video speeches (n = 118) and a positive effect in a second study (n = 274). A preregistered five-country study, pooled with earlier experiments, gave d = 0.52 for performance in person (k = 4), d = 0.21 overall (k = 10) and d = 0.01 in virtual settings (k = 6). So the effect has partial independent support in person and none online. [[antonakis-2021-charismatic-speech]]
- Meta-analysis of charismatic leadership surveys: r = 0.31 with subordinate performance at individual level and r = 0.49 at group level. The link to leader effectiveness is much weaker once common-method variance is controlled. The number of studies is not verified. [[degroot-2000-charismatic-leadership-meta]]
- Attribution model: two pooled tests of leader prototypicality are held, one with k = 128 and N = 32,834, one with 35 studies and N = 6,678 (r = .49 overall, r = .35 in experiments). Both come from inside the theory's own tradition. [[steffens-2021-leader-prototypicality]] [[barreto-2017-prototypical-leaders]] See [[identity-leadership-model]].
- No ledger claim on charisma exists yet.

## Best counter-evidence
- A 60-page critique finds four faults in charismatic-transformational research: no clear definition, no causal model, a concept measured partly by its own effects, and questionnaires that fail to reproduce the theory's dimensions. The authors advise dropping the label. One author favours a rival group-based theory. The note records a 2017 meta-analysis of charismatic leadership whose abstract could not be opened; it has no source note and its results are not used here. [[van-knippenberg-2013-charisma-critique]]
- Hitler's speeches from 1927 to 1933 are a most-likely case for a charismatic orator. Their effect on local Nazi vote share was negligible, with one exception in the 1932 presidential runoff. The authors say the result "questions the importance of charismatic leaders for the success of populist movements." The note records a study with a similar design in another setting: campaign visits in William J. Bryan's one-sided 1896 tour raised his vote share by about one percentage point. That is small, not zero, and it matches the one-sided exception. It has no source note. [[selb-2018-hitler-speeches]]
- Most leadership surveys cannot support causal claims. [[antonakis-2010-causal-claims]]

## Rival explanations
- **Circular labelling.** Leaders are called charismatic because they succeeded. The trait is read backward from the outcome. [[van-knippenberg-2013-charisma-critique]]
- **Selection, not influence.** People who already agree come to the rally. Their enthusiasm was there before the speech.
- **Independent people responding to the same signal.** A crisis moves many people toward the same demand. The leader who voices it gets the credit.
- **Group prototype.** The leader's pull comes from fit to the group, not from a personal gift. [[hogg-2001-social-identity-leadership]]
- **Organisation.** Party machinery, press coverage and money do the work that is credited to the speaker.

## Real example
Selb and Munzert matched Hitler's public speeches to Nazi vote shares across five national elections between 1927 and 1933. The party chose speech sites on purpose, so the authors used a difference-in-differences design. The speeches were well targeted and still moved few votes. The short, intense, one-sided 1932 runoff campaign was the exception. The design measures local appearances only. It does not capture press coverage or the commitment of existing members. [[selb-2018-hitler-speeches]]

## How to use it
- **Sales and management.** A well-built talk can lift team effort for a task. Expect a modest, short-lived, context-dependent gain. Back the talk with true claims.
- **Marketing.** A founder's presence can hold existing fans. Do not expect it to convert strangers. See [[parasocial-bonds]].
- **Trading.** A magnetic executive or [[finfluencers]] figure draws attention. Attention is not information about value. Charisma depends on belief, so one public failure can reverse the crowd. This is a mechanism, not a signal to act on.
- **Analysis.** When a leader is called charismatic, ask what the followers already wanted. Start from the group, then look at the person.

## How it fails or backfires
- Belief collapses when the leader fails in public. [[weber-1978-economy-society]]
- Style without substance meets [[epistemic-vigilance]]. Listeners check claims against what they know.
- A group built on one person has no succession. Weber called this instability. [[weber-1978-economy-society]]
- Analysts who credit charisma miss organisation and grievance, then misjudge what happens when the leader leaves.

## Diagnostic questions
1. Was the leader called charismatic before the success, or only after?
2. Is the outcome behaviour measured by a third party, or a rating by admirers?
3. Did the audience hold the view before the speech?
4. What does the organisation behind the speaker do without the speaker?
5. Does support survive a visible failure by the leader?
6. Is the effect seen in a small group on a task, or claimed for a mass electorate?
