---
id: propaganda
type: model-card
title: Propaganda
branch: 7
grade: contested
sources: [bernays-1928-propaganda, ellul-1965-propaganda, adena-2015-radio-nazis, peisakhin-2018-russian-television-ukraine, yanagizawa-drott-2014-propaganda-rwanda, straus-2007-hate-radio, kalla-2018-minimal-persuasive-effects, mercier-2017-how-gullible]
related: [bernays-engineering-consent, ellul-total-propaganda, lippmann-pseudo-environment, agenda-setting, framing-effects, epistemic-vigilance, preference-falsification, affective-polarization]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
glossary:
  propaganda: organised, one-sided mass communication by a state, party or sponsor that aims at action or conformity
  hypodermic model: the old picture in which a message enters a passive audience and takes effect directly
  signal availability: whether a broadcast could be received in a place, used by field studies as a stand-in for actual listening
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands. Three field studies by different first authors, none a replication; the one meta-analysis tests campaign contact, not state propaganda. The card does not out-grade the ledger: mass-persuasion-is-easy is dead and the card argues the conditional, bounded claim."
    - "Abstracts of Adena 2015, Yanagizawa-Drott 2014, Peisakhin 2018 and Kalla 2018 re-fetched on OpenAlex. 51,000 perpetrators, about 10%, spillovers larger than direct effects, 40 plus 9 experiments and a zero average all match."
    - "Bernays and Ellul are framed as history with no measured effects. Straus 2007 and the signal-availability weakness are stated fairly. Four rival explanations."
    - "No fix needed. No buy or sell instruction; the marketing line requires real proof and a named sponsor."
    - "Red-team re-audit 2026-12-13, verdict minor. Abstracts of Adena 2015, Yanagizawa-Drott 2014, Peisakhin 2018, Kalla 2018 and Straus 2007 re-fetched on OpenAlex; numbers and directions match. Fixed: the boundary line stated channel monopoly and enforcer backing as measured moderators; no cited source compares them, so they are now marked as proposed. Open point for the librarian: the Ellul note summarises the book from a Wikipedia article, not from the text."
    - "Second red-team re-audit 2026-12-13, verdict minor. Abstracts of Adena 2015, Peisakhin 2018, Yanagizawa-Drott 2014, Straus 2007, Kalla 2018 and Mercier 2017 re-fetched on OpenAlex; 51,000, 10%, 40 plus 9 and the directions match. Fixed: mechanism step 7 asserted an untested counterfactual, now marked untested; the Real example said both Rwanda studies agree radio was secondary, which only Straus states, so it is now the card's reading of the two; 'local authorities and militias' as campaign runners was not in either abstract and was cut to 'state-sponsored violence'."
---
## Claim
Propaganda amplifies and coordinates people who already lean its way, and it rarely converts those who lean against it.

## Mechanism
1. A sponsor gains control of a channel: a state broadcaster, a party press, a paid campaign.
2. The channel repeats one-sided content and keeps rival voices off the air where it can.
3. Each receiver checks the message against prior beliefs and against trust in the source. See [[epistemic-vigilance]].
4. Receivers who already lean that way accept it. They grow more confident and more willing to act.
5. Receivers who lean the other way discount it, and some move further away.
6. The broadcast is public. Listeners learn that others heard it too, so it also tells them what is permitted and what the neighbours are likely to do.
7. Local organisation turns that signal into action: party cells, militias, officials. The sources here do not test a broadcast without such organisation.

## Boundary conditions
- Effects are larger where prior leanings fit the message. Two further conditions are proposed and not tested in these sources: a near monopoly on the channel, and backing from the state or local enforcers.
- Effects are near zero on choices with strong prior cues, such as candidate choice in United States general elections.
- Mixed audiences polarize: one side moves toward the message, the other away.
- Outward conformity is not proof of belief. See [[preference-falsification]].

## Evidence
- History of the idea. Bernays described the organised shaping of opinion by specialists and called them an "invisible government" ([[bernays-1928-propaganda]]). Ellul argued that propaganda is a permanent feature of mass society and aims at action, not belief ([[ellul-1965-propaganda]]). Neither book measures effects. See [[bernays-engineering-consent]] and [[ellul-total-propaganda]].
- Germany, 1920s and 1930s. An observational study related local radio access to Nazi support. Pro-government radio under Weimar slowed Nazi growth. Nazi-controlled radio later helped the party. It moved people most where anti-Semitism had a long local record and pushed the other way where it did not ([[adena-2015-radio-nazis]]). Effect sizes: not verified.
- Ukraine, 2014. A natural experiment used variation in Russian television reception. Reception raised support for pro-Russian parties. The effect was largest among voters with pro-Russian priors and partly reversed among pro-Western voters ([[peisakhin-2018-russian-television-ukraine]]). Effect sizes: not verified.
- Rwanda, 1994. A village-level study attributes about 51,000 perpetrators, roughly 10% of the violence, to one radio station, with more of the militia effect in spillovers between villages than in direct reception ([[yanagizawa-drott-2014-propaganda-rwanda]]).
- Size of ordinary persuasion. A meta-analysis of 40 field experiments plus 9 new ones found an average effect of campaign contact on candidate choice of zero in United States general elections ([[kalla-2018-minimal-persuasive-effects]]). A narrative review agrees ([[mercier-2017-how-gullible]]).
- Grade. The ledger grades [[mass-persuasion-is-easy]] as dead. The conditional claim here rests on three field studies by different first authors. None is a replication, and the one meta-analysis measures campaign contact, not state propaganda. So the card is contested.

## Best counter-evidence
- Against "propaganda matters". Straus compared reception, timing, content and perpetrator interviews in Rwanda and rejected radio as a primary cause of the genocide ([[straus-2007-hate-radio]]). Even at face value, the 10% estimate leaves about nine tenths of the violence to other causes.
- Against the measurement. All three field studies use signal availability, not actual listening or viewing.
- Against "propaganda is weak". The minimal-effects evidence comes from competitive elections. It does not test a channel monopoly sustained for years.

## Rival explanations
- Selection, not influence. People who already hold the view seek out the channel, and places with reception may differ from places without it before any broadcast.
- Independent people responding to the same signal. War, economic collapse or a coup moves everyone at once.
- Coordination, not persuasion. Beliefs stay the same. The broadcast tells the willing when and where to act and that they will not be punished.
- Coercion. Local authorities order participation.

## Real example
In Rwanda in 1994 the station RTLM urged violence against the Tutsi minority. The two best studies disagree on emphasis. One rejects radio as a primary cause and finds conditional effects. The other attributes roughly 10% of the violence to the station. Read together, they bound radio as a secondary, conditional factor inside state-sponsored violence ([[straus-2007-hate-radio]], [[yanagizawa-drott-2014-propaganda-rwanda]]).

## How to use it
- Analysis: when a regime floods a channel, forecast reinforcement of its base and polarization of mixed audiences. Not conversion of opponents.
- Marketing and sales: messages work on prospects who already lean toward them. Budget for small average effects. Use real proof and a named sponsor only.
- Trading: promoter messaging shows what the sponsor wants believed, not what holders believe. This describes a mechanism, not a signal to act on.
- Defence: name the sponsor, restore rival sources, and watch the local organisers.

## How it fails or backfires
- It repels audiences without the prior leaning, as in low anti-Semitism areas of Germany and among pro-Western Ukrainians.
- It deepens division in a split society.
- Analysts credit propaganda for outcomes caused by coercion, organisation or events.

## Diagnostic questions
1. What did the audience believe before the campaign, and did only the already inclined move?
2. Does the sponsor hold a monopoly on the channel, or do rival messages reach the same people?
3. Is exposure measured, or only signal availability?
4. Who organised the action on the ground?
5. Did belief change, or only public behaviour under pressure?
6. Did any part of the audience move in the opposite direction?
