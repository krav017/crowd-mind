---
id: collective-effervescence
type: model-card
title: Collective effervescence
branch: 3
grade: contested
sources: [durkheim-1912-elementary-forms, pizarro-2022-collective-effervescence-meta, paez-2015-perceived-emotional-synchrony, tewari-2012-mass-gatherings-wellbeing, rennung-2016-synchrony-prosociality-meta, atwood-2022-expectancy-synchrony, konvalinka-2011-synchronized-arousal-firewalking, liebst-2019-sources-effervescence, khan-2016-collective-participation-identity, mogan-2017-synchrony-meta, yudkin-2022-transformative-mass-gatherings, clingingsmith-2009-impact-hajj, wolf-2025-online-experience-sharing, xygalatas-2013-extreme-rituals, neville-2011-experience-collective-participation, hopkins-2015-explaining-effervescence, novelli-2013-crowdedness-identification]
related: [collective-euphoria, emotional-contagion-mimicry, emotional-contagion-appraisal, social-identity-model-of-crowds, identity-fusion, shared-fate, pilgrimage-crowds, festival-crowds, sport-crowds, parasocial-bonds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 read in full. Compared with the notes: yudkin-2022 (six months, 710 people, no stay-at-home comparison, flat generosity) and clingingsmith-2009 (visa lottery), which cure the two failed points; rennung-2016 (0.48; behaviour 0.07 blinded against 0.63; attitudes 0.31 against 0.60; 4 of 15 blinded experiments from two authors of the critique), atwood-2022, wolf-2025 (144 people), xygalatas-2013 and mogan-2017 (results unread, not counted), neville-2011, hopkins-2015, novelli-2013, pizarro-2022, paez-2015, tewari-2012, khan-2016, konvalinka-2011, liebst-2019. The duration line was tried by grep over library/: no held study follows a gathering for longer than six months. Grade equals the ledger claim. carryback.py at score 3 read. Wording check: 0 prose hits.", verdict: pass}
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Grade paragraph: the expectancy critique described as disputed, with the published 2023 reply named from its abstract and given no weight; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "grade paragraph against the OpenAlex abstract of 10.1162/opmi_a_00103, opened today: authors, both lines of reply, no weight given; agrees with the ledger claim: match. Fixed in place: Rival explanations, the limit of the festival survey added from the Neville note (98 people; link through closeness only; total effects not significant)", verdict: minor}
carryback_p8: {date: 2026-12-26, added: [khan-2016-collective-participation-identity, mogan-2017-synchrony-meta], thin_lines_changed: 0, r2_sign: {date: 2026-12-27, added: [yudkin-2022-transformative-mass-gatherings, clingingsmith-2009-impact-hajj, wolf-2025-online-experience-sharing, xygalatas-2013-extreme-rituals, neville-2011-experience-collective-participation, hopkins-2015-explaining-effervescence, novelli-2013-crowdedness-identification], thin_lines_changed: 2, changed: "no-source-beyond-one-month line replaced by the six-month follow-up; visa lottery added and the Claim narrowed from the gathering to the shared high; pooled synchrony size and the blinded results taken from the updated Rennung note; identity surveys added to the shared-identity rival; grade untouched"}}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands and matches ledger claim collective-effervescence-bonds-ritual-crowds. Durkheim is framed as history."
    - "Abstracts of Pizarro 2022, Rennung 2016, Konvalinka 2011, Atwood 2022 and Liebst 2019 re-fetched on OpenAlex; numbers match."
    - "Fix: the direction of the experimenter-effect moderator is not in the Rennung abstract; sentence softened."
    - "Fix: the abstract does not say the spectators sat; changed to watched."
glossary:
  collective effervescence: Intense shared emotion and felt unison among people gathered for a common purpose.
  perceived emotional synchrony: A participant's own report of feeling the same emotion, at the same time, as the others present.
  expectancy effect: A result produced by what experimenters or participants expect, not by the treatment.
---
## Claim
People who gather and act together in a ritual often report a shared emotional high that goes with stronger bonds to the group, but whether the shared high causes the bond is not shown.

## Mechanism
1. People assemble in one place with a common focus: a rite, a march, a concert, a match.
2. They act in time: chanting, singing, walking, watching the same thing.
3. Each person senses that the others feel what they feel. This is perceived emotional synchrony.
4. Arousal rises and is read as coming from the group, not from the self.
5. The person leaves with stronger identification, more confidence in the group and better mood.
6. Durkheim's original version adds a step: the group takes this energy for a sacred force and renews itself. That step is history, not a tested finding. [[durkheim-1912-elementary-forms]]

## Boundary conditions
- A tie to the performers or the group seems necessary. At a fire-walking ritual, spectators related to the walkers matched their heart-rate patterns. Unrelated spectators did not. [[konvalinka-2011-synchronized-arousal-firewalking]]
- Physical density goes with the feeling. At one music festival, reported effervescence clustered by location and was highest inside the crowd. [[liebst-2019-sources-effervescence]]
- Evidence covers co-present gatherings. The online version is ledger claim [[parasocial-crowds-synchronize-like-physical-ones]], graded hypothesis. In one preregistered experiment with 144 people, watching a video with pre-recorded partners bonded people no more than watching it alone. [[wolf-2025-online-experience-sharing]]
- It fails for outsiders. A person who does not share the crowd's identity can find the same density unpleasant. See [[social-identity-model-of-crowds]].

## Evidence
- Meta-analysis of gatherings: 50 studies, 182,738 participants. In demonstrations, effervescence correlated with group identity at r = 0.52 and with collective efficacy at r = 0.37. All figures are correlations between self-reports. [[pizarro-2022-collective-effervescence-meta]]
- Four studies of marches and demonstrations, one of them experimental: participation went with stronger identity and positive affect, and felt synchrony statistically carried the effect. Sample sizes not verified. [[paez-2015-perceived-emotional-synchrony]]
- Field study with a comparison group: 416 pilgrims and 127 non-attending controls, measured one month before and one month after a month-long Hindu festival. Pilgrims' well-being rose relative to controls. Effect size not verified. [[tewari-2012-mass-gatherings-wellbeing]] A second paper from the same project found that pilgrims, and not the comparison group, identified more strongly as Hindu one month after the festival. It is the same project and counts as the same evidence; its sample size was not read. [[khan-2016-collective-participation-identity]]
- Natural experiment: Pakistan allocated Hajj visas by lottery, which removes self-selection. Compared with losers, winners believed more in equality and harmony across ethnic groups and Islamic sects. The outcomes are self-reports from one country and one cohort, the effect sizes were not read, and the authors credit mixing with pilgrims from other countries. So it shows that a gathering can change attitudes, not that the shared high does it. [[clingingsmith-2009-impact-hajj]]
- Surveys at secular multi-day gatherings in the United States and United Kingdom: moral regard widened with each day on site, while generosity stayed flat across days. [[yudkin-2022-transformative-mass-gatherings]]
- Meta-analysis of 60 experiments, nearly all in laboratories: acting in synchrony raised prosocial attitudes and behaviour by g = 0.48 (95% CI 0.39 to 0.56), before the blinding problem described below. [[rennung-2016-synchrony-prosociality-meta]]

Grade: contested, the same as ledger claim [[collective-effervescence-bonds-ritual-crowds]]. There are independent teams and two meta-analyses. A third meta-analysis, of synchrony, is held as [[mogan-2017-synchrony-meta]]; its results were not read, so it is not counted. The same holds for a field study of extreme rituals by the fire-walking team. [[xygalatas-2013-extreme-rituals]] The one lottery study does not measure effervescence. The field meta-analysis is correlational, the experimental one covers pairs and small groups and loses its gain in behaviour under blinding, and the expectancy critique below is disputed, not settled. A published reply by other synchrony researchers (Tunçgenç and colleagues 2023, doi 10.1162/opmi_a_00103; abstract only, no source note) argues that expectancy cannot account for the whole effect. It points to positive results in studies free of experimenter expectancy, and to work on children's development. It carries no weight in this grade.

## Best counter-evidence
- A review found that most synchrony experiments lack controls for experimenter bias, and that several independent replications with such controls did not recover the effect. A preregistered study showed that people who never moved in synchrony still predicted the published pattern. Expectation alone could produce the literature. [[atwood-2022-expectancy-synchrony]]
- The synchrony meta-analysis found the same weakness. With blinded experimenters the gain in behaviour was g = 0.07 (95% CI -0.19 to 0.33, nine experiments), against 0.63 with unblinded ones. The gain in attitudes shrank from 0.60 to 0.31 and stayed above zero. Its authors call the behavioural result preliminary. It is not fully separate from the review above: 4 of its 15 blinded experiments came from two of that review's three authors. [[rennung-2016-synchrony-prosociality-meta]]
- Limit of the counter-evidence: it shows the designs cannot rule out expectancy. It does not show that gatherings fail to bond.

## Rival explanations
- Selection, not influence. Pilgrims, marchers and fans choose to attend. People who already identify strongly go, enjoy it and report high scores. At the festival, excited people may also have walked to the dense spots. [[liebst-2019-sources-effervescence]]
- Independent people responding to the same signal. Everyone at a concert hears the same music. Each can be moved by it alone, with no transfer between persons. Matching heart rates or moods do not prove a group process.
- Shared identity, not synchrony or density. The social identity account says the joy comes from seeing the crowd as "us". Interviews and surveys with football fans, demonstrators, festival visitors and pilgrims fit that reading; all are self-reports from connected authors. The festival survey (98 people) fits it only in part: shared identity was tied to the good feeling only through closeness with strangers, and the total effects were not significant. [[neville-2011-experience-collective-participation]] [[hopkins-2015-explaining-effervescence]] At one march, people who identified more stood nearer the dense centre and felt better there. [[novelli-2013-crowdedness-identification]] See [[collective-euphoria]] and [[identity-fusion]].
- Expectancy and demand. People know a ritual is supposed to bond them and answer the questionnaire that way.

## Real example
A fire-walking ritual in a Spanish village. Researchers recorded heart rate from 38 people during the 30-minute rite. Fire-walkers and their relatives in the audience showed matching heart-rate dynamics, though one group walked on coals and the other watched. Unrelated spectators showed no match. The case shows shared arousal, not a named emotion, at one event with no control ritual. [[konvalinka-2011-synchronized-arousal-firewalking]]

## How to use it
- Marketing and events: a live gathering with a common focus and joint action is a reasonable bet for raising attachment among people who already belong. Do not expect it to convert outsiders.
- Sales and community: launch days, user conferences and fan meet-ups can deepen loyalty in existing customers. Measure repeat behaviour, not exit surveys.
- Design rule: build in something people do together, and make membership visible. Use real participation only. Staged or paid crowds are out of scope.

## How it fails or backfires
- How long the high lasts is not known. One held study followed up at six months, with 710 people from secular multi-day gatherings in the United States and United Kingdom. Those who reported a transformative experience were still more generous, but there was no stay-at-home comparison group, and generosity had not risen with days on site. [[yudkin-2022-transformative-mass-gatherings]]
- Density that feels joyful to members becomes a safety risk as it rises. See [[crowd-density-and-flow]] and [[crowd-crush]].
- Stronger in-group bonds may sharpen hostility to out-groups. See [[ingroup-and-outgroup]]. The Hajj lottery study found no such cost in self-reported attitudes. [[clingingsmith-2009-impact-hajj]]

## Diagnostic questions
1. Did the people already identify with the group before they came?
2. Was there joint action with a shared focus, or only co-presence?
3. Is the evidence of bonding a behaviour, or a self-report taken in the same sitting?
4. Did attendees without a tie to the group show the same response?
5. Is the effect still visible a month later, and against whom is it compared?
6. Could each person have reacted to the stimulus alone?
