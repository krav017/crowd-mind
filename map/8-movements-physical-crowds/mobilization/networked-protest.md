---
id: networked-protest
type: model-card
title: Networked protest
branch: 8
grade: contested
sources: [bennett-2012-connective-action, tufekci-2017-twitter-tear-gas, boulianne-2020-twenty-years-digital-media, boulianne-2015-social-media-participation, enikolopov-2020-social-media-protest, larson-2019-networks-protest, gonzalez-bailon-2011-protest-recruitment, hassanpour-2014-media-disruption, manacorda-2020-liberation-technology, qin-2024-social-media-china, kadivar-2024-online-calls-iran, clarke-2018-launching-revolution, tufekci-2012-tahrir-participation, lorenz-spreen-2022-digital-media-democracy, conover-2013-digital-evolution-occupy, gitlin-2013-occupys-predicament, demirel-pegg-2018-gezi-escalation, grechanaya-2026-belarus-telegram-leaders, cheng-2022-total-mobilization-from-below, urman-2021-telegram-hong-kong, shalizi-2011-homophily-contagion, mateo-2022-belarus-pre-existing-networks, allcott-2024-deactivation-2020-election, st-onge-2023-nonlinear-bias]
related: [resource-mobilization, political-opportunity, collective-action-framing, threshold-models, critical-mass, simple-versus-complex-contagion, clustering-and-weak-ties, homophily, informational-cascades, structural-virality, riot-escalation, meme-stocks]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD: the added bullet against the allcott-2024 note and the full text at PMC11126999: use over 15 minutes a day, six weeks against one, a preregistered index of six self-reported acts with protest or rally as one, a drop that came mostly from online acts: match. The limit, no test of street turnout, is right. Grade contested unchanged. All 23 sources verified and cited, 21 units. carryback.py at score 3 read. wording_check offline cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Real example and the China bullet of Evidence: the coordination channel in Russia given as a suggestion from further results (Enikolopov abstract opened); Evidence, Spanish recruitment bullet: the model showing that simple spread can look like reinforcement added (St-Onge abstract opened); grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "three changed places against the abstracts of Enikolopov 2020 and St-Onge 2023 (OpenAlex, opened today) and the gonzalez-bailon-2011 and qin-2024 notes: the channel comes from additional results and is given as suggested in both places; the model shows simple spread read as complex when transmission differs by setting, with no protest data; the likeness confound is in the card's rivals; grade contested equals the linked claim; wording_check --offline --cross: 0 prose hits", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: every changed or added sentence compared with its note, the 13 added sources included; the corrigendum figures of enikolopov-2020, the 31 extra protesters of kadivar-2024, the 25,000 users of conover-2013 and the 1,416 events of demirel-pegg-2018 match. Both absence lines tried by grep over library/ (fragility, connective): chenoweth-2020-future is an essay and the others are theory or cases, so they hold. carryback.py at score 3, the critique sections of all cited notes and the ledger claim lists read for missing items. Grade label equals the linked grade. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [qin-2024-social-media-china, kadivar-2024-online-calls-iran, clarke-2018-launching-revolution, tufekci-2012-tahrir-participation, lorenz-spreen-2022-digital-media-democracy, conover-2013-digital-evolution-occupy, gitlin-2013-occupys-predicament, demirel-pegg-2018-gezi-escalation, grechanaya-2026-belarus-telegram-leaders, cheng-2022-total-mobilization-from-below, urman-2021-telegram-hong-kong, shalizi-2011-homophily-contagion, mateo-2022-belarus-pre-existing-networks], thin_lines_changed: 1, r3_twins: {date: 2026-12-27, added: [allcott-2024-deactivation-2020-election], thin_lines_changed: 0, changed: "Evidence: the randomised deactivation trial added; the six items of its participation index read today in the full text (PMC11126999), since the note does not list them"}, r7_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "Tahrir organisers added to the third rival, the two Tahrir papers counted as one source, and the Hong Kong bullet extended from the full-text reading of cheng-2022; grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Changed bullets against the clarke-2018 full text (pp. 1031 to 1033, 1036), cheng-2022 (pp. 639, 644) and the urman-2021 note; one survey behind two papers is said. Units 21 to 20; contested stands. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Best counter-evidence, Tufekci bullet): the universal about no systematic test is scoped to the library. Search rerun today: library grep for fragile and fragility among notes on protest, movements and resistance gives the Tufekci book note, the connective-action theory note and one policing note; none tests the fragility argument on a systematic sample. The line holds and no note contradicts it. Grade labels beside links equal the linked grades (validate.py: no label warning). wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  connective action: Protest organized by people sharing personalized content across media networks, with little formal organization.
  tactical freeze: The inability of a leaderless movement to change tactics or negotiate once the state adapts.
  capacity signal: What a protest's size tells opponents about the organizing strength behind it.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; each is verified: true and status verified after this batch. Re-fetched the abstracts of Bennett and Segerberg 2012, both Boulianne syntheses and Enikolopov et al. 2020. Numbers match: 10% VK penetration, 4.6% and 19%; 20 years, 50 countries, more than 300,000 respondents; 36 studies, more than 80% positive, half significant."
    - "Grade contested stands and equals the ledger claim social-media-lowers-protest-coordination-costs. The causal evidence is one instrument in one country; the meta-analyses share an author and measure survey-reported participation; the fragility half rests on one qualitative book whose detailed points the source note marks as not traced."
    - "The 2023 corrigendum to Enikolopov et al. (DOI 10.3982/ecta20824) was re-checked on Crossref and OpenAlex: no abstract, text not read. The card says so. No retraction flags. Four rival explanations, ten sections, usable diagnostic questions. No text close to source wording. No price view."
    - "Ledger follow-up, not done in this pass: the claim's sentence that no meta-analysis exists should be narrowed to no meta-analysis of protest turnout, now that the Boulianne notes are verified."
  fixes:
    - "Red-team re-audit 2026-12-13: abstracts of Enikolopov 2020, both Boulianne syntheses, Bennett 2012, Hassanpour 2014, Larson 2019 and Gonzalez-Bailon 2011 re-fetched on OpenAlex; all numbers match. Fixes: the grievance boundary condition had no source on the card; it now cites the verified Manacorda 2020 note, added to sources. The one-platform condition said needs on the strength of one study; softened."
    - "Red-team re-audit 2026-12-13, verdict fail, fixed in place: the card cited 4.6% and 19% while saying the 2023 corrigendum was not read. The corrigendum is open access; its text was opened at https://www.econometricsociety.org/publications/econometrica/2023/05/01/Online-Corrigendum-to-Social-Media-and-Protest-Participation-Evidence-From-Russia/file/ecta200553.pdf. It reports wrong coordinates for 58 of 625 cities, a first stage that loses significance under the corrected original specification (effective F about 0.7, was 10.97), and a preferred fix with driving distances (incidence coefficient 0.430, was 0.466). Evidence and Best counter-evidence now state this. The check above that says the text was not read is superseded. Grade stays contested."
    - "How it fails: 'use them to identify participants' is not in the Tufekci note; replaced with what the note records and flagged as untraced."
critscan_fix:
  - date: 2026-12-14
    agent: theorist
    where: "Evidence, enikolopov-2020 bullet"
    changed: "Added that corrected spherical distances collapse the first stage (effective F about 0.7) and that the authors' preferred road-distance fix (F 14.41) keeps protest (0.466 to 0.430) and Putin vote (0.152 to 0.100) significant at reduced size, with corrigendum locators."
    why: "enikolopov-2020-social-media-protest corrigendum read in the critique scan."
    resolved: "2026-12-14, skeptic, verdict minor. enikolopov-2020 note re-read; the corrigendum figures in the Evidence bullet match it (58 of 625 cities; effective F about 0.7 from 10.97, Section 1; road-distance F 14.41; protest 0.466 to 0.430 and Putin vote 0.152 to 0.100, both still significant, Section 2, Tables VIII and IX). Grade contested equals the ledger claim social-media-lowers-protest-coordination-costs. Frontmatter parses. Fixed in place: (1) the 4.6% and 19% sentence shared a run of more than 7 words with the 2020 abstract; reworded. (2) Best counter-evidence said the results return with one distance only; the note says keeping one distance or adding noise lifts the effective F to about 8 to 12 and that the road-distance fix gives estimates close to the original; restated with that. (3) the boulianne-2020 sentence shared a 7-word run with the lorenz-spreen-2022 abstract; reworded."
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T3: T3-10 (A3617)'
  opened:
  - 'Library grep for fragile and fragility among protest and movement notes, 2026-12-20: four notes, none a test on a systematic sample. Note chenoweth-2020-future-nonviolent-resistance read: an interpretive essay on falling success rates, not a test of the fragility argument.'
  changes:
  - 'Best counter-evidence, Tufekci bullet: the universal "has not been tested" scoped to the library. Grade unchanged.'
  run_check: 'Wording-only scope change; no sentence taken from a source.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
## Claim

Digital networks let protest gather quickly without formal organizations, and the same speed leaves movements with little capacity to decide, adapt or negotiate.

## Mechanism

1. Platforms cut the cost of learning that an event is planned and that others will go.
2. People share personal versions of a message. The sharing does the organizing. No membership is needed.
3. A person joins after several contacts have joined. See [[simple-versus-complex-contagion]] and [[threshold-models]].
4. Dense clusters of mutual ties turn online exposure into attendance.
5. Turnout grows in days, without the months of preparation that large marches once required.
6. The movement arrives at its peak with no leaders, no decision procedure and few trained people.
7. When the state adapts, the movement cannot change tactics. It stalls or fades.

## Boundary conditions

- The effect seems to need an existing grievance. In [[manacorda-2020-liberation-technology]], mobile phone coverage in Africa helped protest only in economic downturns. That study covers phones, not social media.
- It works better when users are concentrated on one platform. This rests on the one Russian study.
- It is strongest at the start of a protest. In Egypt in 2011, one case study ties the platforms to the opening day, through recruiting, planning and live updates, and claims no more than that [[clarke-2018-launching-revolution]]. A revolt under way can continue without connectivity.
- States use the networks too.

## Evidence

- [[bennett-2012-connective-action]]: the founding typology. Collective action rests on organizations and shared identity. Connective action rests on personalized sharing. Built from a few cases, not tested.
- [[enikolopov-2020-social-media-protest]]: instrumental variable study of Russian cities in 2011. Per the published abstract, where VK penetration was 10% higher, a protest was 4.6% more likely and turnout at protests was 19% higher. Cities split between two platforms had fewer protests. One country, one wave. The authors corrected the paper in 2023: the coordinates of 58 of the 625 cities were wrong, so two distance controls were miscomputed. With the corrected spherical distances both in the model, the first stage collapses (effective F about 0.7; corrigendum, Section 1; see Best counter-evidence). The authors' preferred fix uses road distances (effective F 14.41). There the protest-incidence coefficient moves from 0.466 to 0.430 and the 2012 Putin-vote coefficient from 0.152 to 0.100, both still significant but smaller (Section 2; Tables VIII and IX). Treat 4.6% as the original figure, not the corrected one. The corrected figure for the number of protesters was not read as a percentage.
- [[qin-2024-social-media-china]]: a different team, country and design. It uses 13.2 billion microblog posts and the platform's fast growth, China, 2009 to 2017. Messages between cities helped protests and strikes travel from one to the next, by a sizeable margin, although the platform carried very little open organizing. So the two causal studies agree on direction and differ on the channel they point to: news of events elsewhere in China, cheaper coordination in Russia. The Russian channel is a suggestion from further results, not a separate estimate. The abstract of the China study gives no effect size. These were local protests and strikes, not challenges to the regime.
- [[kadivar-2024-online-calls-iran]]: Iran, December 2017 to January 2018, 96 districts. An Instagram call naming a district and a day went with larger protest there that day, about 31 extra people. This fits step 1. Calls were not random: organizers may name places that were about to protest anyway.
- [[gonzalez-bailon-2011-protest-recruitment]]: Twitter traces from Spain, May 2011. Recruitment shows the pattern of complex contagion. The outcome is posting, not attending. The reading has a second confound beside the likeness of friends: in a model, simple spread looks like reinforcement when settings differ in how easily things pass on ([[st-onge-2023-nonlinear-bias]]; no protest data).
- [[larson-2019-networks-protest]]: the Charlie Hebdo march, Paris, January 2015. People who attended were more tied to each other than similar people who stayed home. In a survey at Tahrir Square, social media users had much higher odds of being there on the first day [[tufekci-2012-tahrir-participation]]. It asked participants only, and the Egyptian case study cited above reuses it, so the two papers count as one source.
- [[boulianne-2020-twenty-years-digital-media]]: meta-analysis of survey research across 20 years and 50 countries, with more than 300,000 respondents. Digital media use goes with more participation, and the association grew over time. Survey correlations. The outcome is broad participation, not street protest. A separate team's review of 496 articles points the same way, most often in autocracies and emerging democracies; it mixes causal and correlational studies and pools no effect [[lorenz-spreen-2022-digital-media-democracy]].
- [[allcott-2024-deactivation-2020-election]]: in a randomised trial run with Meta before the 2020 United States election, people who used Facebook or Instagram over 15 minutes a day and were assigned to leave it for six weeks scored lower on a preregistered participation index than those who left for one week; going to a protest or rally is one of its six self-reported acts, and the drop came mostly from online acts, so this is not a test of street turnout.

The ledger claim [[social-media-lowers-protest-coordination-costs]] is graded contested. This card may not out-grade it. The two meta-analyses share one author, cover general participation, and do not test turnout. The fragility half of the claim rests on one qualitative book and on material from one movement. In a sample of 25,000 Twitter users who took part in the talk about Occupy, voices were loud in the first months and interest then seems to have gone [[conover-2013-digital-evolution-occupy]]. An essay on the same movement blames its distrust of formal groups [[gitlin-2013-occupys-predicament]]. A third paper argues that Occupy left a lasting trace in the ties among existing groups (Reich 2017, recorded in the Gitlin note; no source note). None is a systematic test. The grade is contested.

## Best counter-evidence

- [[boulianne-2015-social-media-participation]]: 36 studies. More than 80% of coefficients were positive, but only half were significant. Panel studies were less likely to show positive significant results than cross-sectional surveys. The designs best able to rule out self-selection show the weakest link.
- [[hassanpour-2014-media-disruption]]: Egypt cut internet and mobile service during the 2011 uprising. Protest became more dispersed across Cairo. One shutdown, mid-uprising. The measure is dispersion, not total turnout.
- [[enikolopov-2020-social-media-protest]]: the same network also raised support for the government.
- The 2023 corrigendum to the same study (DOI 10.3982/ecta20824, open access, text read) shows the instrument is fragile. With the corrected straight-line distances in the original specification, the first stage is no longer significant: the effective F-statistic falls from 10.97 to about 0.7. The authors blame near-collinearity of the two distance controls (correlation 0.98). Keeping one distance, or adding enough noise to one, lifts the effective F to about 8 to 12, and their preferred road-distance fix gives estimates close to the original (corrigendum, Sections 1-2). The Russian estimate depends on that choice of controls, and no outside team has re-run it. The China study and the African phone study [[manacorda-2020-liberation-technology]] use other designs and do not share this weakness, but neither measures the same thing.
- [[tufekci-2017-twitter-tear-gas]]: the fragility argument comes from cases the author chose, several of which she attended. No note in the library tests it on a systematic sample. A critical review of the book and the author's reply exist (Kübler 2019, recorded in the book's note; no source note, texts not read).
- [[demirel-pegg-2018-gezi-escalation]]: Gezi, 2013, a case the fragility argument uses. In 1,416 coded events, protest fell and did not recover once the state added raids and targeted arrests to street policing. The author credits those arrests as well as weak organization. Timing alone cannot separate the two.
- [[grechanaya-2026-belarus-telegram-leaders]]: Belarus, 2020. Posts by a few big opposition channels led rises in protest. Chat among ordinary users was weaker and mostly followed. That cuts against step 2, in which peer sharing does the organizing. Abstract only.
- [[cheng-2022-total-mobilization-from-below]] and [[urman-2021-telegram-hong-kong]]: Hong Kong, 2019. No single leader showed in the Telegram data, and activity there cooled after a new security law took effect in July 2020. The survey team calls the movement leaderless but does not test that. It points to civil society networks that had gone quiet after the 2014 protests and were woken by a threat, and it dates a party's sit-in and two rallies by a rights front before the June marches (p. 639). From mid-August the protests grew more numerous and smaller (p. 644). So the form still changed, which on this card's reading sits badly with step 7. A movement without visible leaders was not a movement without prior capacity.
- No study in the library tests the collective-versus-connective distinction itself (searched: library notes for connective, 2026-12-27).

## Rival explanations

1. **Independent people responding to the same signal.** A fraud report or a killing reaches everyone by television and word of mouth. People turn out for that reason. The platform records the wave and does not cause it.
2. **Selection, not influence.** Politically active people use social media more. Friends who march together were alike before. See [[homophily]]. The panel result and the Paris comparison both leave this open. In observational network data, likeness and influence cannot be told apart without strong assumptions [[shalizi-2011-homophily-contagion]].
3. **Organizations in the background.** Established groups did the work and the platform was their loudspeaker. In Belarus, towns that rose in the first week already had active local networks [[mateo-2022-belarus-pre-existing-networks]]. In Egypt the first protest looked leaderless, but activist groups, party youth wings and the managers of a Facebook page had called it, and a committee of thirty planned it ([[clarke-2018-launching-revolution]], pp. 1032 to 1033 and 1036). See [[resource-mobilization]].
4. **Political opening.** The regime looked weak at that moment. Any channel would have carried the news. See [[political-opportunity]].

## Real example

Russia, 2011. A wave of protests crossed Russian cities. By the study's estimate, cities with more VK users were more likely to see a protest and saw larger ones. The estimate was corrected in 2023 and rests on one instrument. The authors' further results suggest that the channel was cheaper coordination, not the spread of criticism of the government. That is not a separately identified estimate. The same cities showed more support for the government. The network served both sides.

## How to use it

- Forecasting: read fast online growth as evidence of reach, not of staying power. Ask what decision structure exists for the second month.
- Marketing: a launch that spreads by personal sharing can scale with no budget for organization. Retention then needs hosts, rules and a place to meet. Use real customer stories only.
- Sales: a referral wave produces leads quickly. Without a process to follow up, the wave passes.
- Markets: retail crowds that form on one platform can coordinate attention quickly and disperse as quickly. See [[meme-stocks]]. This describes speed and fragility. It gives no direction for prices.

## How it fails or backfires

- Crowd size is misread as strength, by the movement and by observers.
- Tactical freeze: no one can negotiate or change course.
- Authorities flood channels with noise or harass activists until they censor themselves. This is argued in [[tufekci-2017-twitter-tear-gas]] and was not traced to an opened page.
- A shutdown meant to stop protest can scatter it into many local gatherings.

## Diagnostic questions

1. How many days passed between the first call and the peak turnout?
2. Who can decide a change of tactics, and how?
3. Were participants clustered in mutual ties, or strangers?
4. Is the audience on one platform or split across several?
5. Was there a grievance shock that would explain turnout without the platform?
6. Did formal organizations exist before the event?
