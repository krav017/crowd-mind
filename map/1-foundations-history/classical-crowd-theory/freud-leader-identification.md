---
id: freud-leader-identification
type: model-card
title: "Freud: identification with the leader"
branch: 1
grade: dead
sources: [freud-1921-group-psychology, steffens-2021-leader-prototypicality, barreto-2017-prototypical-leaders, haslam-2020-leadership, van-knippenberg-2013-charisma-critique, selb-2018-hitler-speeches, quarantelli-1954-panic, antonakis-2021-charismatic-speech, degroot-2000-charismatic-leadership-meta, thomas-2023-disrupting-hate-deplatforming, antonakis-2010-causal-claims, hogg-2001-social-identity-leadership]
related: [le-bon-group-mind, tarde-imitation, mcdougall-group-emotion, identity-leadership-model, charisma, demagoguery, engaged-followership, social-identity-theory, identity-fusion, panic-myth, what-died-and-why]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 read in full. Compared with the notes: degroot-2000 (.31 and .49, weaker with common-method variance controlled), thomas-2023 (six removals at Meta, audience measured, closest users up and then down, both authors at the company), antonakis-2010, hogg-2001, antonakis-2021, selb-2018. The untested leader-removal line was tried by grep over library/: thomas-2023 is the only held study that touches it and the card names it with its limits. carryback.py at score 3 read. Wording check: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "grade dead confirmed for Freud's mechanism: no test exists; equals the ledger claim the-group-mind; successor evidence is labelled contested"
    - "re-fetched abstracts of steffens-2021, barreto-2017 and selb-2018; all numbers match"
    - "fix: 'panic is rare' attributed to the standard reading, since the Quarantelli abstract gives no frequency"
    - "caution: selb-2018-hitler-speeches is verified: true but its note is still status: draft"
last_checked: 2026-12-27
glossary:
  libidinal tie: "Freud's term for an emotional bond driven by redirected love or sexual energy."
  ego ideal: "In Freud, the inner standard a person measures themselves against; followers are said to put the leader in its place."
  leader prototypicality: "How far followers see a leader as standing for what the group is; the modern, testable successor idea."
redteam_fix_r1: {date: 2026-12-26, changed: "Counter-evidence now carries the held speech experiments and the 1896 Bryan study recorded in the Selb note."}
carryback_p8: {date: 2026-12-26, added: [antonakis-2021-charismatic-speech], thin_lines_changed: 0, r2_sign: {date: 2026-12-27, added: [degroot-2000-charismatic-leadership-meta, thomas-2023-disrupting-hate-deplatforming, antonakis-2010-causal-claims, hogg-2001-social-identity-leadership], thin_lines_changed: 1, changed: "held charisma meta-analysis added beside the unread 2017 one; leader-removal line now marked untested, with the nearest held test and its limits; grade untouched"}}
---
## Claim
Freud claimed in 1921 that a group is held together because each member puts the same leader in the place of their own ideal and then identifies with the other members; the mechanism was never tested, and modern leadership evidence points to shared group identity instead.

## Mechanism
The steps are Freud's propositions in [[freud-1921-group-psychology]]. He reported no data. His cases were the church and the army.

1. Freud accepts Le Bon's description of the crowd. He rejects suggestion as an explanation, because it explains nothing by itself. See [[le-bon-group-mind]].
2. Each member forms a libidinal tie to the leader. The leader replaces the member's own ego ideal.
3. Because all members share that one object, they identify with one another. The tie between members is derived from the tie to the leader.
4. The follower's state resembles being in love or under hypnosis.
5. When the ties break, for example when the leader is lost, panic follows.
6. Freud ends with a speculation: the group revives a primal horde ruled by a father.

## Boundary conditions
- The account needs a leader. It says little about leaderless crowds or markets.
- No study in the library tests a libidinal tie or an ego-ideal swap.
- One idea survived in a changed form: shared identification binds a group. In the modern form, the group identity comes first and the leader gains influence by standing for it ([[hogg-2001-social-identity-leadership]], a theory paper).

## Evidence
- For Freud's mechanism: none. [[freud-1921-group-psychology]] is the origin of the claim, not support for it. The grade is dead on the rule "no traceable evidence".
- For the successor idea, the evidence is real but contested:
  - [[steffens-2021-leader-prototypicality]]: meta-analysis, k = 128, N = 32,834. A moderate-to-large effect of leader prototypicality on evaluations and behaviour. Stronger among followers who identify more with the group. The note records a 2024 repeat of one moderator result by four of the same five authors; it adds no independent unit.
  - [[barreto-2017-prototypical-leaders]]: meta-analysis of 35 studies, N = 6,678. Overall r = .49. Correlational studies gave r = .60, experiments r = .35.
  - [[haslam-2020-leadership]]: book-length synthesis. Leaders gain influence by creating, representing, advancing and embedding a shared identity.
- Both meta-analyses come from inside the theory's own tradition. The ledger claim [[identity-leadership]] is graded contested. The ledger claim [[the-group-mind]], which lists Freud as an origin, is graded dead.

## Best counter-evidence
- Direction of the tie. Freud says the bond to the leader creates the bond between members. The identity evidence fits the reverse order: the effect of a leader is stronger where group identification is already high. Neither meta-analysis tests the causal order directly.
- [[van-knippenberg-2013-charisma-critique]]: charisma research is the main modern attempt to measure the leader's personal hold. This critique finds no clear definition, no causal model, measures confounded with outcomes, and invalid questionnaires. Its link to Freud is indirect. An older meta-analysis is held: [[degroot-2000-charismatic-leadership-meta]] puts the correlation of charismatic leadership with subordinate performance at r = .31 when performance is scored for individuals and r = .49 for groups. The link with leader effectiveness is far weaker once common-method variance is controlled. The pooled studies are correlational; [[antonakis-2010-causal-claims]] explains why such leadership data cannot show cause. None of this tests a libidinal tie. A newer 2017 meta-analysis is recorded in the notes, but its abstract could not be opened, so it is not used here.
- [[antonakis-2021-charismatic-speech]] answers the measurement objection by varying the speech itself and measuring what listeners then do. In a field experiment, temporary workers who heard a charismatic speech produced about 17% more than workers who heard a standard one. In laboratory public goods games, contributions rose by as much as 19%. The authors say the effect varied with the social setting. The note records two later tests that have no notes: one team found no effect with video speeches (118 participants) and a positive effect in a second sample (274 participants); a preregistered five-country set pooled with earlier studies gave d = 0.52 in person and d = 0.01 in virtual settings. So delivery can move short-run effort on a task. That is not a test of a libidinal tie, of lasting loyalty or of votes.
- [[selb-2018-hitler-speeches]]: Hitler's campaign speeches had a negligible effect on the Nazi vote share, with one exception. See the real example. The note records a study of similar design in another setting, with no note of its own: campaign visits by William J. Bryan on the one-sided 1896 United States tour raised his vote share by about one percentage point. That is small, not zero, and it matches the one-sided exception.
- [[quarantelli-1954-panic]]: panic depends on perceived entrapment, powerlessness and isolation. On the standard reading it is rare. Freud's claim that panic follows the loss of the leader has no field support.
- Fair point for Freud: he saw that suggestion was a label, not an explanation.

## Rival explanations
- Shared identity first: members already see themselves as "us" and follow whoever best stands for the group. See [[identity-leadership-model]] and [[social-identity-theory]].
- Selection, not influence: people who already hold the leader's views join the movement or attend the rally. The leader gathers followers more than creates them.
- Independent people responding to the same signal: an economic shock or a war moves many people toward one leader at once.
- Organisation and incentives: armies and churches hold together through pay, discipline, routines and small-unit ties.

## Real example
Hitler's election speeches, 1927 to 1933. If any leader bound a mass by personal pull, this case should show it. [[selb-2018-hitler-speeches]] matched his public speeches to Nazi vote shares at five national elections and corrected for the fact that speech sites were chosen on purpose. The effect on votes was negligible, except in the short and one-sided 1932 presidential runoff. The study does not measure press coverage, party organisation or the devotion of members. It weakens the spell-binding leader as an explanation for the movement's vote.

## How to use it
- Analysis: "under the spell of the leader" is a Freud sentence. Ask what group identity the leader stands for and who built the organisation.
- Marketing and sales: a founder or spokesperson persuades when the audience sees that person as one of them and as acting for them. The evidence is contested. Use real affiliation and real proof only. See [[source-credibility]] and [[parasocial-bonds]].
- Trading: a prominent figure who seems to move investors may only be the visible point of a group that already shared a view. See [[finfluencers]] and [[meme-stocks]].

## How it fails or backfires
- Removing a leader need not dissolve a group whose identity and organisation remain. No held study tests this on the group itself. The nearest one, [[thomas-2023-disrupting-hate-deplatforming]], measured the audience. After six removals of core members of hate groups on Facebook, the audience viewed less hate on average and its members engaged less with one another. The users closest to the core first saw and posted more hate, then less. Both authors worked at Meta.
- It casts followers as passive and hides their choices. See [[engaged-followership]].
- It is unfalsifiable. Devotion and revolt are both read as confirming the tie.

## Diagnostic questions
1. Did the group exist, with a shared identity, before this leader appeared?
2. When the leader left or fell, did the group dissolve or carry on?
3. Do followers praise the leader as a person, or as "one of us" who acts for us?
4. Were followers already committed before exposure to the leader?
5. What organisation, pay or routine holds the group together apart from the leader?
