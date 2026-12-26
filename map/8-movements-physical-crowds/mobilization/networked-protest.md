---
id: networked-protest
type: model-card
title: Networked protest
branch: 8
grade: contested
sources: [bennett-2012-connective-action, tufekci-2017-twitter-tear-gas, boulianne-2020-twenty-years-digital-media, boulianne-2015-social-media-participation, enikolopov-2020-social-media-protest, larson-2019-networks-protest, gonzalez-bailon-2011-protest-recruitment, hassanpour-2014-media-disruption, manacorda-2020-liberation-technology]
related: [resource-mobilization, political-opportunity, collective-action-framing, threshold-models, critical-mass, simple-versus-complex-contagion, clustering-and-weak-ties, homophily, informational-cascades, structural-virality, riot-escalation, meme-stocks]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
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
- It is strongest at the start of a protest. A revolt under way can continue without connectivity.
- States use the networks too.

## Evidence

- [[bennett-2012-connective-action]]: the founding typology. Collective action rests on organizations and shared identity. Connective action rests on personalized sharing. Built from a few cases, not tested.
- [[enikolopov-2020-social-media-protest]]: instrumental variable study of Russian cities in 2011. Per the published abstract, where VK penetration was 10% higher, a protest was 4.6% more likely and turnout at protests was 19% higher. Cities split between two platforms had fewer protests. One country, one wave. The authors corrected the paper in 2023: the coordinates of 58 of the 625 cities were wrong, so two distance controls were miscomputed. With the corrected spherical distances both in the model, the first stage collapses (effective F about 0.7; corrigendum, Section 1; see Best counter-evidence). The authors' preferred fix uses road distances (effective F 14.41). There the protest-incidence coefficient moves from 0.466 to 0.430 and the 2012 Putin-vote coefficient from 0.152 to 0.100, both still significant but smaller (Section 2; Tables VIII and IX). Treat 4.6% as the original figure, not the corrected one. The corrected figure for the number of protesters was not read as a percentage.
- [[gonzalez-bailon-2011-protest-recruitment]]: Twitter traces from Spain, May 2011. Recruitment shows the pattern of complex contagion. The outcome is posting, not attending.
- [[larson-2019-networks-protest]]: the Charlie Hebdo march, Paris, January 2015. People who attended were more tied to each other than similar people who stayed home.
- [[boulianne-2020-twenty-years-digital-media]]: meta-analysis of survey research across 20 years and 50 countries, with more than 300,000 respondents. Digital media use goes with more participation, and the association grew over time. Survey correlations. The outcome is broad participation, not street protest.

The ledger claim [[social-media-lowers-protest-coordination-costs]] is graded contested. This card may not out-grade it. The two meta-analyses share one author, cover general participation, and do not test turnout. The fragility half of the claim rests on one qualitative book. The grade is contested.

## Best counter-evidence

- [[boulianne-2015-social-media-participation]]: 36 studies. More than 80% of coefficients were positive, but only half were significant. Panel studies were less likely to show positive significant results than cross-sectional surveys. The designs best able to rule out self-selection show the weakest link.
- [[hassanpour-2014-media-disruption]]: Egypt cut internet and mobile service during the 2011 uprising. Protest became more dispersed across Cairo. One shutdown, mid-uprising. The measure is dispersion, not total turnout.
- [[enikolopov-2020-social-media-protest]]: the same network also raised support for the government.
- The 2023 corrigendum to the same study (DOI 10.3982/ecta20824, open access, text read) shows the instrument is fragile. With the corrected straight-line distances in the original specification, the first stage is no longer significant: the effective F-statistic falls from 10.97 to about 0.7. The authors blame near-collinearity of the two distance controls (correlation 0.98). Keeping one distance, or adding enough noise to one, lifts the effective F to about 8 to 12, and their preferred road-distance fix gives estimates close to the original (corrigendum, Sections 1-2). The only causal estimate on this card depends on that choice of controls, and no outside team has re-run it.
- [[tufekci-2017-twitter-tear-gas]]: the fragility argument comes from cases the author chose, several of which she attended. No note in the library tests it on a systematic sample.
- No study in the library tests the collective-versus-connective distinction itself.

## Rival explanations

1. **Independent people responding to the same signal.** A fraud report or a killing reaches everyone by television and word of mouth. People turn out for that reason. The platform records the wave and does not cause it.
2. **Selection, not influence.** Politically active people use social media more. Friends who march together were alike before. See [[homophily]]. The panel result and the Paris comparison both leave this open.
3. **Organizations in the background.** Established groups did the work and the platform was their loudspeaker. See [[resource-mobilization]].
4. **Political opening.** The regime looked weak at that moment. Any channel would have carried the news. See [[political-opportunity]].

## Real example

Russia, 2011. A wave of protests crossed Russian cities. By the study's estimate, cities with more VK users were more likely to see a protest and saw larger ones. The estimate was corrected in 2023 and rests on one instrument. The identified channel was cheaper coordination, not exposure to criticism of the government. The same cities showed more support for the government. The network served both sides.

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
