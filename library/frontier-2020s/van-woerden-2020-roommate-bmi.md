---
id: van-woerden-2020-roommate-bmi
type: source-note
title: "First-year college students' weight change is influenced by their randomly assigned roommates' BMI"
authors: ["van Woerden, Irene", "Hruschka, Daniel", "Brewis, Alexandra", "Schaefer, David R.", "Bruening, Meg"]
year: 2020
venue: "PLOS ONE, 15(11), e0242681"
doi_or_url: "10.1371/journal.pone.0242681"
verified: true
verified_via: "https://api.crossref.org/works/10.1371/journal.pone.0242681"
verified_on: 2026-12-27
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_o3: {date: 2026-12-27, checked: "Record at Crossref and OpenAlex (authors, PLOS ONE 15(11) e0242681, published 2020-11-24, not retracted). Full text opened at PMC7685435 through the BioC interface: every line of Thesis, Method and Key findings read against Background, Study sample, Measures, Statistical analysis, Results, Table 2, Discussion and Limitations; all counts, coefficients, intervals and P values match. Absence lines checked by search of the full text: no preregistration and no multiple-test correction is mentioned. Later items repeated: Crossref relation and update fields empty, PubMed lists no comment or erratum, 7 citing works on OpenAlex read by title, Yakusheva 2014 abstract read at OpenAlex. Typing as primary-study, not replication, agrees with the text: it repeats a design, not one named result. Author lists of the held notes under Independence opened: no shared author. Deps line equals a fresh grep. wording_check (abstract and full text) and --offline --cross: 0 prose hits; my own 7-word run test: one run of figures only. Fixed in place: the wave counts 93, 96 and 80 do not fall steadily, so fell to became were.", verdict: minor}
---
## Thesis
Friends have more similar body-mass index (BMI) than strangers. That could come from choosing similar friends, from sharing a setting, or from influence. This study uses roommates assigned by a university to shut out the first, and a comparison with floormates to test the second. It reports influence: students placed with a heavier roommate gained more over the year.

## Method
Read in full (CC BY) at PMC7685435, through the PMC BioC interface, on 2026-12-27. The record was read at Crossref and OpenAlex.

- Source: the SPARC cohort of 1,435 first-year students at Arizona State University. Four waves: August and November 2015, January and April 2016 (T1 to T4).
- Assignment (Study sample): students who named no roommate filled in a short survey on habits such as cleanliness and bedtime, and were then assigned a roommate, in principle one with similar answers. The survey did not ask about weight.
- Sample: 150 students in 75 shared rooms met the first five criteria. 32 were dropped because the pair knew each other before college and 14 because they did not stay roommates all year. That left 104 students in 52 double rooms; 81% were women. Numbers measured were 93, 96 and 80 at T2 to T4.
- Measure: staff measured height and weight with scales and stadiometers. No self-reports.
- Model: a linear mixed model of the student's BMI at T2 to T4 on the roommate's BMI at T1 and its interaction with time, adjusting for the student's own T1 BMI, sex, race or ethnicity, Pell Grant status and campus, with repeated measures nested in persons within rooms.
- Shared-setting check: each student was paired at random with a same-sex student from the same hall, on the same floor where possible, and the model was rerun over 100 such pairings.
- No preregistration is mentioned in the text.

## Key findings
- Roommate BMI at T1 changed the student's BMI path from T2 to T4: interaction with time 0.06 (95% CI 0.02 to 0.10, p = 0.007; Table 2).
- In the authors' terms (Discussion): each 5 kg/m2 of extra roommate BMI at the start predicts 0.3 kg/m2 more gain for the student from late autumn 2015 to late spring 2016.
- With roommate weight status in place of BMI, the result held: 0.49 (95% CI 0.12 to 0.85).
- By sex: women 0.06 (95% CI 0.01 to 0.10, n = 84); men 0.05 (95% CI -0.06 to 0.17, n = 20).
- By semester: autumn 0.04 (95% CI 0.00 to 0.08, n = 93, not significant); spring 0.06 (95% CI 0.02 to 0.10, n = 68).
- Floormates: no link with the floormate's BMI (-0.01, 95% CI -0.04 to 0.03). The authors read this as ruling out a shared-floor effect.
- 73% of the 104 students named their roommate as a friend met on campus. So the tie is an assigned one that often became a friendship.

## Replication and critique
Checked 2026-12-27. Crossref lists no correction, retraction or related item. OpenAlex marks the paper as not retracted and lists 7 citing works; none is a comment, reply or replication.

- Opposite sign to [[yakusheva-2011-freshman-15-peer-effects]] and to [[frijters-2019-roommate-health-outcomes]]. The authors say their result agrees, for women, with a 2014 study led by Yakusheva (doi 10.3368/jhr.49.1.234, abstract read at OpenAlex, no note; 751 men and 845 women).
- The authors present the study as a repeat of the earlier roommate design with measured BMI. It was not typed as a replication here, because it does not set out to reproduce one named result.
- It tests the obesity result in [[christakis-2007-spread-obesity]] with an assigned tie. It answers the selection critique in [[shalizi-2011-homophily-contagion]] for roommates only.
- Limits the authors state: 104 students from one cohort at one university; many dropped for missing measures; 81% women. Assignment was not a pure lottery. Roommates were matched on a habits survey, could contact each other before term, and were more alike in race or ethnicity than floormates (P = 0.048). For baseline BMI the same test gave P = 0.060. Some floormate pairs lived on different floors.
- Limit not stated by the authors: several models were run (A to J) and no correction for multiple tests is described.
- Independence: the author list was checked against every held note on network contagion of weight ([[christakis-2007-spread-obesity]], [[christakis-2013-social-contagion-theory]], [[cohen-cole-2008-obesity-contagious]], [[cohen-cole-2008-implausible-network-effects]], [[lyons-2011-evidence-poor-medicine]], [[shalizi-2011-homophily-contagion]], [[vanderweele-2011-sensitivity-contagion]], [[aral-2017-exercise-contagion]]) and against the three other roommate notes written today. No author is shared and the data are the authors' own cohort.

## What it changes in the map
A lead for the owners, not a grade ruling.

- [[network-contagion-of-obesity-and-happiness]], obesity half: an assignment study with measured weight that finds a positive effect. It is the one held roommate study in favour. It is small, and two other held roommate studies find the opposite sign.
- [[homophily]]: it shows similarity arising after assignment, which selection alone cannot produce. The partly matched assignment weakens that reading.
- The floormate null suggests that close daily contact, not a shared building, carried the effect.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[homophily]]`; claims: `[[network-contagion-of-obesity-and-happiness]]`; mind: `[[04-rival-explanations]]`, `[[07-failure-modes]]`; methods: `[[evidence-literacy]]`, `[[networks]]`; exams: `[[exam-evidence-and-dead-claims]]`; other notes: `[[christakis-2007-spread-obesity]]`, `[[christakis-2013-social-contagion-theory]]`, `[[frijters-2019-roommate-health-outcomes]]`, `[[shalizi-2011-homophily-contagion]]`, `[[yakusheva-2011-freshman-15-peer-effects]]`.
