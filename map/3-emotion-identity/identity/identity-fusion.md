---
id: identity-fusion
type: model-card
title: Identity fusion
branch: 3
grade: contested
sources: [swann-2009-identity-fusion, varmann-2023-fusion-meta, klein-2024-fusion-outgroup-trust, newson-2018-football-warriors, paez-2015-perceived-emotional-synchrony, wolfowicz-2021-radicalization-risk-factors, pizarro-2022-collective-effervescence-meta]
related: [social-identity-theory, self-categorization-theory, ingroup-and-outgroup, collective-narcissism, shared-fate, significance-quest, collective-effervescence, fandoms, engaged-followership, hoffer-true-believer, need-to-belong]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: the added sentence against the newson-2018 note and two OpenAlex author lists: Swann and Buhrmester wrote 10.1177/0963721414551363, Swann and Whitehouse are both on 10.1080/15298868.2017.1296887, and Swann is first author of swann-2009. The grade paragraph already says the library holds no clearly independent test. Sources verified and cited; carryback.py at score 5 lists no candidate. wording_check --cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f read in full. Both stale lines cured. Compared with the wolfowicz-2021 note (.52, .45 to .57, three samples, 650 people, no behaviour row, most likely one 2018 paper) and with the abstract of that paper opened on OpenAlex (10.1371/journal.pone.0190639): Americans and Norwegians, fusion with Palestinians or Kurds, first author also on varmann-2023. varmann-2023, newson-2018 (abstract re-opened) and klein-2024 lines match. No clearly independent test of the main link: tried by grep, holds. Owner's question answered: Buhrmester, an author of newson-2018, wrote a 2015 paper on fusion with Swann (OpenAlex, 10.1177/0963721414551363), so the fan survey is not cleanly outside the founding line either; the card says nearest, not independent, and stands. Grade contested kept. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [newson-2018-football-warriors], thin_lines_changed: 1, r2_sign34: {date: 2026-12-27, added: [paez-2015-perceived-emotional-synchrony, wolfowicz-2021-radicalization-risk-factors, pizarro-2022-collective-effervescence-meta], thin_lines_changed: 2, changed: "weak, noisy marker did not fit the pooled r of .52 for intentions; the figure was read in Table 6 of the open full text (PMC10121227)"}, r2_sign58: {date: 2026-12-27, added: [], thin_lines_changed: 2, changed: "the pooled r of .52 is no longer called an outside review: by the source note it is most likely one 2018 paper on fusion with out-groups that shares an author with the meta-analysis; grade paragraph says no clearly independent test of the main link is held; grade untouched"}, late_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "fan survey: its authors' ties to the founding line stated; grade untouched"}}
glossary:
  identity fusion: A felt oneness with a group in which the personal self and the group self stay active together.
  social identification: Seeing oneself as a member of a group and valuing that membership.
  extreme pro-group orientation: Stated readiness for costly acts for a group, such as sacrifice, fighting or radical collective action.
  secure base: A bond that makes a person feel safe enough to explore and to trust outsiders.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands. One founding paper, one meta-analysis that is partly in-house, one independent study on a different outcome. No ledger claim exists yet; the skeptic owes one."
    - "Abstracts of Swann 2009 and Varmann 2023 re-fetched on OpenAlex. 90 studies, 55 reports, 106 effects, N = 36,880 and the ordering of outcomes match."
    - "OpenAlex search for preregistered or registered replications of the 2009 experiments found none."
    - "Fix: three unsourced statements in How to use and How it fails were softened and marked as untested."
    - "Red-team re-audit 2026-12-13, verdict minor. Abstracts of Swann 2009, Varmann 2023, Klein 2024 and Klein 2025 re-fetched on OpenAlex; 90, 55, 106 and 36,880 match. Fixed: mechanism step 4 now says the activation result holds for fused people, as the abstract does; 'Fusion is not hostility' was too flat, since hostility is a linked outcome, and now carries its source."
    - "Second red-team re-audit 2026-12-13, verdict minor. Abstracts of Swann 2009, Varmann 2023, Klein 2024 and Klein 2025 re-fetched on OpenAlex; 90, 55, 106, 36,880, five studies, 816 and 1576 match. Fixed: the card used the trust finding without the condition the follow-up put on it, now stated from the Klein 2024 note; one unhedged, unsourced sentence about fans in How to use is now marked untested."
    - "For the theorist: Klein 2025 (DOI 10.1038/s44271-025-00303-9) makes the trust link depend on how the outgroup is seen. Cite it once it has a note."
---
## Claim
Some people feel at one with a group so fully that personal self and group self act together, and these people report more readiness for costly action on the group's behalf, though whether fusion predicts this better than ordinary identification, and whether it predicts real behaviour, is not settled.

## Mechanism
1. A person comes to feel that "I" and "the group" overlap. Taking part in marches and other mass gatherings went with stronger fusion in one set of studies, by self-report. [[paez-2015-perceived-emotional-synchrony]] A meta-analysis by an overlapping team finds that intense shared emotion in gatherings goes strongly with fusion; it pools correlations. [[pizarro-2022-collective-effervescence-meta]]
2. Classic social identity theory expects the group self to push the personal self aside in group settings. See [[social-identity-theory]] and [[self-categorization-theory]]. The fusion account says both stay switched on in fused people. [[swann-2009-identity-fusion]]
3. Personal agency is therefore spent on group goals.
4. In fused people, activating either the personal or the social identity raises stated willingness to act for the group. [[swann-2009-identity-fusion]]
5. Under threat to the group, this energy is expected to turn to defence. With no threat, the bond may work as a secure base and go with trust in outsiders. [[klein-2024-fusion-outgroup-trust]]

Step 5 reconciles two findings. The sources do not show that threat was manipulated to test it. One survey fits the threat half: among football fans, fusion together with perceived chronic threat from rivals went with reported violence. Threat was measured, not manipulated. [[newson-2018-football-warriors]]

## Boundary conditions
- Outcomes are mostly questionnaire answers about what a person would do, not action.
- The link is strongest for extreme collective action, then for willingness to sacrifice, fight or die, and weakest for outgroup hostility. [[varmann-2023-fusion-meta]]
- Results depend on the measure. The verbal fusion scale explains the most variance. [[varmann-2023-fusion-meta]]
- The link varies widely between studies.
- Fusion is not the same as hostility. Outgroup hostility is the weakest of the linked outcomes. [[varmann-2023-fusion-meta]]

## Evidence
- Founding paper: five preliminary studies and three experiments. Fused participants endorsed fighting or dying for the group more than non-fused participants. No sample or effect sizes in the abstract. [[swann-2009-identity-fusion]]
- Meta-analysis: 55 reports holding 90 studies and 106 effects, with 36,880 people in total. A strong positive link between fusion and extreme pro-group orientations, with very high heterogeneity. The link is significantly stronger than the one for social identification. The abstract gives no pooled coefficient. [[varmann-2023-fusion-meta]]
- A pooled figure that is not outside confirmation: a systematic review of risk factors for radicalization reports r = .52 between fusion and radical intentions (95% interval .45 to .57; three samples, 650 people; Table 6). By the source note's reading, the three samples most likely come from one 2018 paper, and one of its authors also worked on the meta-analysis above. That paper asked Americans and Norwegians how far they felt at one with Palestinians or Kurds, so it measured fusion with an out-group and not with one's own group. The review has no estimate for fusion and radical behaviour. [[wolfowicz-2021-radicalization-risk-factors]]
- Independent lab: five correlational studies with groups such as country and football team. Fusion went with general trust, trust in outgroup members and social exploration, more than identification measures did. [[klein-2024-fusion-outgroup-trust]]
- Football fans: a survey of 465 Brazilian fans. Fusion with the fan group, together with perceived chronic threat from rivals, went with self-reported football violence. Social maladjustment did not. Cross-sectional, self-reported, one country; no effect sizes in the abstract. Two of its authors, Buhrmester and Whitehouse, have also published on fusion with Swann, first author of the founding paper, so it is no independent test of fusion. [[newson-2018-football-warriors]]

Grade: contested. Two of the six meta-analysis authors belong to the founding line, so it is not fully independent. Outside that line, one team tests a different outcome. The radicalization review does not count as a second voice: its three samples most likely come from one paper that shares an author with the meta-analysis. So the library holds no clearly independent test of the link between fusion and readiness for extreme action. The nearest is the fan survey, which ties fusion to reported violence, not to sacrifice, and is cross-sectional. No preregistered replication of the 2009 experiments is in the library. No ledger claim exists yet.

## Best counter-evidence
- The advantage of fusion over identification shows up mainly in published studies, not unpublished ones. The meta-analysts raise this publication-bias warning themselves. [[varmann-2023-fusion-meta]]
- Stated willingness to die for a group costs nothing on a questionnaire.
- Fusion also goes with trust in outsiders. Fusion as a road to violence is at best conditional. The trust link is conditional too: a follow-up by the same first author, logged in the note, found it when the outgroup was seen positively (a preregistered study with N = 816 and a four-country study with N = 1576). [[klein-2024-fusion-outgroup-trust]]
- Cause could run from commitment to felt oneness.

## Rival explanations
- Strong identification under a new name. Fusion may be the top end of ordinary identification. The publication gap keeps this open.
- Shared method. Oneness and sacrifice scales are both self-reports of devotion. Part of the link may be one question asked twice.
- Selection, not influence. People already ready for costly action join demanding groups and then report oneness.
- Independent people responding to the same signal. A real threat can raise felt closeness and stated readiness to defend in each member separately.
- Personal ties. Readiness to sacrifice may be for specific friends, not for the group.

## Real example
The library holds no verified field case of fused people carrying out a sacrifice, so the example is a documented study, not an event. An independent team measured fusion with real groups, including a person's country and football team, across five studies. More fused people reported more trust in outsiders and more social exploration, not less. [[klein-2024-fusion-outgroup-trust]]

## How to use it
- Movements and communities: a small core that feels personally responsible for the group may do a large share of the costly work. This is an inference from the theory, with no source here. Do not assume the whole membership is fused.
- Marketing and fandoms: fusion has been measured in football fans, where it went with self-reported violence when rivals were seen as a threat. [[newson-2018-football-warriors]] Whether fused fans defend, recruit and forgive more than other fans is untested here. See [[fandoms]]. They may also take changes to the group personally; no source here tests that. Building fusion to extract sacrifice from followers is out of scope.
- Trading: holders who treat an asset as part of who they are may be slow to sell on bad news. This is an untested extension with no source here. See [[meme-stocks]] and [[crypto-cycles]].
- Risk assessment: across groups of people, a high fusion score goes with stated readiness, by very different amounts in different studies. It is not a prediction about any individual, and no pooled figure for behaviour was found. The radicalization review has none, and only the abstract of the fusion meta-analysis was read.

## How it fails or backfires
- Profiling. Labelling individuals as dangerous from a questionnaire score would produce many false alarms.
- Betrayal. People who feel one with a group may react strongly when its leaders are seen to break faith. No source here tests this.
- Threat framing. If step 5 is right, telling a fused group it is under attack turns a trusting bond into a defensive one.

## Diagnostic questions
1. Do members describe the group's wins and insults as their own, in the first person?
2. Is there costly behaviour on record, or only stated willingness?
3. Is the group under a perceived threat right now?
4. Does the devotion attach to the group as a whole or to particular people in it?
5. Were these people highly committed before they joined?
6. Would a plain identification measure predict the same thing?
