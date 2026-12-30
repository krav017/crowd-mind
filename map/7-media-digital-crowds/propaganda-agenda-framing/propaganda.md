---
id: propaganda
type: model-card
title: Propaganda
branch: 7
grade: contested
sources: [bernays-1928-propaganda, ellul-1965-propaganda, adena-2015-radio-nazis, peisakhin-2018-russian-television-ukraine, yanagizawa-drott-2014-propaganda-rwanda, straus-2007-hate-radio, kalla-2018-minimal-persuasive-effects, mercier-2017-how-gullible, selb-2018-hitler-speeches, cantoni-2017-curriculum-ideology, voigtlander-2015-nazi-indoctrination, huang-2018-hard-propaganda, eady-2023-ira-exposure-2016, bail-2020-ira-twitter-attitudes, coppock-2020-political-advertising, shen-2025-forced-selective-propaganda, goldstein-2024-ai-generated-propaganda, dechene-2010-truth-effect-meta, dellavigna-2007-fox-news, shapiro-2021-tv-advertising, ruck-2019-ira-twitter-polls, dutta-2021-ira-contact-behavior]
related: [bernays-engineering-consent, ellul-total-propaganda, lippmann-pseudo-environment, agenda-setting, framing-effects, epistemic-vigilance, preference-falsification, affective-polarization]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: the repetition bullet against the dechene-2010 note, signed today, and the 2026 full text (PMC13066098): d = 0.39 to 0.50, g = 0.37 and g = 0.17 for headlines match; a text search of that paper finds no split by partisan or ideological leaning, so the last sentence stands. Grade unchanged; sources verified and cited; carryback.py at score 5 read. wording_check --cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Boundary conditions, Evidence and grade bullet: the German exposure given as school, youth organisation and state media together, so neither long-exposure study isolates broadcasts (Voigtlander and Cantoni abstracts opened); troll bullet: the aggregate poll series and the before-and-after posting study added with their limits (both abstracts opened); grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "four changed places against the abstracts of Voigtlander 2015, Cantoni 2017, Ruck 2019 and Dutta 2021 (OpenAlex, opened today) and the notes: schools, Hitler Youth, radio, print and film; one-week lead of retweets over one candidate's polls; contact in all three ways, more posts and candidate tags, no attitude or vote measure, no calendar control; all four troll studies observational: match; the grade bullet still counts right and contested stands; wording_check --offline --cross: 0 prose hits", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: every changed or added sentence compared with its note, the 12 added sources included; the known line on captive audiences (claim now says when they can look away) agrees with the shen-2025 and goldstein-2024 notes. carryback.py at score 3 and the critique sections of all cited notes read for missing items. Two slips fixed: the grade bullet called kalla-2018 the one meta-analysis although dechene-2010 is now cited, so it reads the one meta-analysis of field persuasion; the repetition bullet said the effect does not depend on leaning, which the dechene-2010 note does not record, so it now says the statements were trivia. Grade labels equal the linked grades. wording_check --offline --cross: 0 prose hits.", verdict: minor}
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
carryback_p8: {date: 2026-12-27, added: [selb-2018-hitler-speeches, cantoni-2017-curriculum-ideology, voigtlander-2015-nazi-indoctrination, huang-2018-hard-propaganda, eady-2023-ira-exposure-2016, bail-2020-ira-twitter-attitudes, coppock-2020-political-advertising, shen-2025-forced-selective-propaganda, goldstein-2024-ai-generated-propaganda, dechene-2010-truth-effect-meta, dellavigna-2007-fox-news, shapiro-2021-tv-advertising], thin_lines_changed: 1, r2_handon: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "Claim narrowed to audiences who can look away, from the shen-2025 and goldstein-2024 notes; boundary bullet added; grade untouched"}, late_twins: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "repetition line: the 2010 sizes as the 2026 meta-analysis reports them, its pooled size and its smaller size for news headlines replace 'size not verified'; grade untouched"}}
---
## Claim
Propaganda amplifies and coordinates people who already lean its way, and it rarely converts those who lean against it when they can look away.

## Mechanism
1. A sponsor gains control of a channel: a state broadcaster, a party press, a paid campaign.
2. The channel repeats one-sided content and keeps rival voices off the air where it can.
3. Each receiver checks the message against prior beliefs and against trust in the source. See [[epistemic-vigilance]].
4. Receivers who already lean that way accept it. They grow more confident and more willing to act.
5. Receivers who lean the other way discount it, and some move further away.
6. The broadcast is public. Listeners learn that others heard it too, so it also tells them what is permitted and what the neighbours are likely to do.
7. Local organisation turns that signal into action: party cells, militias, officials. The sources here do not test a broadcast without such organisation.

## Boundary conditions
- Effects are larger where prior leanings fit the message. A near monopoly on the channel is a proposed second condition. No source here isolates it, but the cases that come close point that way. Years of state schooling in China, and of school, youth organisation and state media in Nazi Germany, went with shifted attitudes (see Evidence). Hitler's speeches had a negligible effect on the Nazi vote, except in the short, intense, one-sided runoff campaign of 1932 ([[selb-2018-hitler-speeches]]). Backing from the state or local enforcers is proposed and not tested.
- The claim is for audiences who can look away. Pupils in a state school and people made to read an article are outside it, and both have moved. See Evidence and Best counter-evidence.
- Effects are near zero on choices with strong prior cues, such as candidate choice in United States general elections.
- Mixed audiences polarize: one side moves toward the message, the other away.
- Outward conformity is not proof of belief. See [[preference-falsification]].

## Evidence
- History of the idea. Bernays described the organised shaping of opinion by specialists and called them an "invisible government" ([[bernays-1928-propaganda]]). Ellul argued that propaganda is a permanent feature of mass society and aims at action, not belief ([[ellul-1965-propaganda]]). Neither book measures effects. See [[bernays-engineering-consent]] and [[ellul-total-propaganda]].
- Germany, 1920s and 1930s. An observational study related local radio access to Nazi support. Pro-government radio under Weimar slowed Nazi growth. Nazi-controlled radio later helped the party. It moved people most where anti-Semitism had a long local record and pushed the other way where it did not ([[adena-2015-radio-nazis]]). Effect sizes: not verified.
- Ukraine, 2014. A natural experiment used variation in Russian television reception. Reception raised support for pro-Russian parties. The effect was largest among voters with pro-Russian priors and partly reversed among pro-Western voters ([[peisakhin-2018-russian-television-ukraine]]). Effect sizes: not verified.
- Rwanda, 1994. A village-level study attributes about 51,000 perpetrators, roughly 10% of the violence, to one radio station, with more of the militia effect in spillovers between villages than in direct reception ([[yanagizawa-drott-2014-propaganda-rwanda]]).
- Long exposure under a state monopoly. China brought in a new school curriculum province by province between 2004 and 2010. Students taught from it viewed the country's governance more positively; evidence on behaviour was mixed ([[cantoni-2017-curriculum-ideology]]). Germans who were children under the Nazi regime were later much more anti-Semitic than earlier or later cohorts, most of all in districts that had backed anti-Semitic parties before 1914 ([[voigtlander-2015-nazi-indoctrination]]). The Chinese exposure was years of schooling. The German one mixed school, the Hitler Youth, and radio, print and film, and those cohorts also differ in war and loss. Neither isolates broadcasts.
- Crude propaganda as a show of strength. In a survey experiment in China with 598 volunteers, hard propaganda lowered opinion of the regime and also lowered stated willingness to protest, by 0.069 on a 0 to 1 scale ([[huang-2018-hard-propaganda]]). That fits step 6: the message told people about power without winning them. An outside team reports a similar pattern in Venezuela (Lutscher and Donnay 2024, recorded in that note; no source note of its own).
- Foreign troll accounts. In 2016, 70% of exposure to Russian troll posts on Twitter fell on 1% of users, mostly strong Republicans, with no meaningful link to change in attitudes or vote ([[eady-2023-ira-exposure-2016]]). A second team found no substantial change among users who interacted with such accounts in late 2017 ([[bail-2020-ira-twitter-attitudes]]). One time-series study points the other way: weekly retweets of troll posts moved about a week ahead of one candidate's polls ([[ruck-2019-ira-twitter-polls]]). Its data are aggregate, and campaign events could drive both series. Posting is a separate outcome. Users whom troll accounts had retweeted, replied to and mentioned posted more, and tagged the two 2016 candidates more, after first contact. That study has no attitude or vote measure and no control for the election calendar ([[dutta-2021-ira-contact-behavior]]). All four are observational.
- Size of ordinary persuasion. A meta-analysis of 40 field experiments plus 9 new ones found an average effect of campaign contact on candidate choice of zero in United States general elections ([[kalla-2018-minimal-persuasive-effects]]). Fifty-nine survey experiments on presidential advertisements, by another team, found small effects for every kind of sender and audience tested ([[coppock-2020-political-advertising]]). A narrative review agrees ([[mercier-2017-how-gullible]]).
- Grade. The ledger grades [[mass-persuasion-is-easy]] as dead. The conditional claim here rests on three field studies of broadcasts by different first authors, and one of the two long-exposure studies shows the same dependence on prior leaning. None is a replication, and the one meta-analysis of field persuasion measures campaign contact, not state propaganda. So the card is contested.

## Best counter-evidence
- Against "propaganda matters". Straus compared reception, timing, content and perpetrator interviews in Rwanda and rejected radio as a primary cause of the genocide ([[straus-2007-hate-radio]]). Even at face value, the 10% estimate leaves about nine tenths of the violence to other causes.
- Against "rarely converts". Six survey experiments in China, 5,165 people pooled, found the reverse pattern when reading was forced. Being made to read a state-media article raised pro-regime attitudes. The gain came from people who would not have picked it, and those who chose it did not move. Where people had a choice, offering the article moved the group by about nothing (the note's own arithmetic, no standard error) ([[shen-2025-forced-selective-propaganda]]). One author ran all six, the outcome was taken in the same session, and the forced groups also faced a warning and a summary task. In another experiment, agreement with propaganda theses was 24.4% with no article and 47.4% right after reading the original propaganda ([[goldstein-2024-ai-generated-propaganda]]). So the claim is limited to audiences who can look away. A captive reader may be moved, at least for a while. Neither note records whether the people who moved had leaned against the message before.
- Repetition has a pull of its own. A meta-analysis of 51 studies found that repeating a statement raises how true it seems, by d = 0.39 to 0.50 as a 2026 meta-analysis reports it. That later pool, recorded in the same note, puts the effect at g = 0.37 overall and at only g = 0.17 for news headlines ([[dechene-2010-truth-effect-meta]]). The 2010 statements were trivia, and the note records no split by political leaning, so this says nothing about messages people lean against.
- Against the measurement. All three broadcast studies use signal availability, not actual listening or viewing. A 2018 critique makes this point with Rwanda as its example (Danning, recorded in the yanagizawa-drott-2014 note; no source note of its own).
- Against "propaganda is weak". The minimal-effects evidence comes from competitive elections. It does not test a channel monopoly sustained for years. Long exposure can move votes a little: United States towns that got Fox News between 1996 and 2000 shifted 0.4 to 0.7 percentage points toward the Republicans ([[dellavigna-2007-fox-news]]).

## Rival explanations
- Selection, not influence. People who already hold the view seek out the channel, and places with reception may differ from places without it before any broadcast.
- Independent people responding to the same signal. War, economic collapse or a coup moves everyone at once.
- Coordination, not persuasion. Beliefs stay the same. The broadcast tells the willing when and where to act and that they will not be punished.
- Coercion. Local authorities order participation.

## Real example
In Rwanda in 1994 the station RTLM urged violence against the Tutsi minority. The two best studies disagree on emphasis. One rejects radio as a primary cause and finds conditional effects. The other attributes roughly 10% of the violence to the station. Read together, they bound radio as a secondary, conditional factor inside state-sponsored violence ([[straus-2007-hate-radio]], [[yanagizawa-drott-2014-propaganda-rwanda]]).

## How to use it
- Analysis: when a regime floods a channel, forecast reinforcement of its base and polarization of mixed audiences. Not conversion of opponents, unless the audience is captive, as in a school.
- Marketing and sales: messages work on prospects who already lean toward them. Budget for small average effects: for more than 80% of 288 consumer brands, extra television advertising cost more than it returned ([[shapiro-2021-tv-advertising]]). Use real proof and a named sponsor only.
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
