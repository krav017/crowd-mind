---
id: emotional-contagion-mimicry
type: model-card
title: Emotional contagion by mimicry
branch: 3
grade: contested
sources: [hatfield-1994-emotional-contagion, coles-2022-many-smiles, wagenmakers-2016-facial-feedback-rrr, holland-2021-facial-mimicry-meta, hess-2013-emotional-mimicry-social-regulation, parkinson-2011-interpersonal-emotion-transfer, dezecache-2015-contagion-limits, eisenberg-2013-roommate-mental-health-contagion]
related: [emotional-contagion-appraisal, digital-emotion-contagion, collective-effervescence, mcdougall-group-emotion, le-bon-group-mind, collective-fear, collective-euphoria, ingroup-and-outgroup, self-categorization-theory, sport-crowds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
o3_p8: {date: 2026-12-27, added: [eisenberg-2013-roommate-mental-health-contagion], changed: "Best counter-evidence: the held assigned-roommate test of the chain's outcome (step 5) added, with figures and the limits that mimicry was not measured and the measure is lasting mood; grade paragraph points to it; grade untouched"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read whole. The new counter-evidence bullet against the Eisenberg note and the author manuscript (PMC4381550): happiness -0.020 (SE 0.028), upper 95% bound 0.04 on a 0 to 9 scale, anxiety 0.053 (p = 0.05; 0.15 after correction), no mimicry measure, rooms 79% double (Table I). Impact bullet: cured. Absence lines tried by library grep for mimicry and facial feedback: hold. Grade rule: contested stands; the feeds claim is contested today. wording_check --offline --cross: 0 prose hits; own 7-word run test: 0 hits. Fixed in place: the grade paragraph called the roommate study the one held study that assigns contact between people; the library holds four such notes, three of them on weight, so the line now says the one held study of felt mood.", verdict: minor}
carryback_p8: {date: 2026-12-26, added: [dezecache-2015-contagion-limits], thin_lines_changed: 0}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: dezecache-2015 (opinion article, no data, abstract only), the 2018 camera paper as recorded in wagenmakers-2016, the 2019 meta-analysis of 138 studies as recorded in coles-2022. All match; both second-hand studies are worded as recorded and carry no weight. Absence lines re-tried by library grep for mimicry, facial feedback and emotional contagion (21 notes): none follows mimicry, feedback and convergence through a crowd. carryback.py at min-score 5: only the 2018 camera paper, already carried. cracco-2018 (reaction-time copying of movements, not faces or moods) weighed and left out as a neighbour. Wording check: one hit, a figure string in the Evidence section.", fix: "parkinson-2009-affecting-others stood in sources but is cited nowhere in the body, before and after the sweep; removed from sources. It shares a lab with parkinson-2011, so no unit is lost.", verdict: minor}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Mechanism, the absence line scoped to the library). Search rerun today: library grep for mimicry among notes that mention a crowd, audience or gathering gives 6 notes (coles-2022, holland-2021, cracco-2018, hatfield-1994, parkinson-2011, hess-2013): two meta-analyses, one multi-lab study, a book, a review and a theory paper, all laboratory or conceptual. A wider grep (mimic, facial feedback, synchrony with crowd or ritual terms, 22 notes) adds field studies of synchrony and effervescence; none measures mimicry, feedback and convergence together in a crowd. No note contradicts the line. Grade labels: no mislabelled link. wording_check --offline --cross --paths: one hit, a figure with its unit in the Evidence section (triage class fact-string), not on the changed line.", fix: "The absence line did not end with its search; the search bracket was added in the body from my own rerun. No claim changed.", verdict: minor}
glossary:
  primitive emotional contagion: Catching another person's mood by copying their expression without intending to.
  facial feedback: The idea that the state of one's own face shifts one's own feeling.
  matched motor hypothesis: The view that seeing a specific emotional expression triggers the same muscle pattern in the observer.
  valence: Whether a feeling or expression is pleasant or unpleasant.
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T3: T3-10 (A3396)'
  opened:
  - 'Library grep for mimicry among notes that mention a crowd, audience or gathering, 2026-12-20: six notes (two meta-analyses, one multi-lab study, a book, a review, a theory paper), all laboratory or conceptual; none tests mimicry, feedback and convergence together in a crowd.'
  changes:
  - 'Mechanism: the universal "has not been tested" scoped to the library. Grade unchanged.'
  run_check: 'Wording-only scope change; no sentence taken from a source.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
## Claim
People catch each other's moods because they copy faces, voices and postures, and the copied expression feeds back into their own feeling.

## Mechanism
1. Person A shows an emotion in face, voice or posture.
2. Person B sees or hears it and copies it, without intending to.
3. Feedback from B's own face and body shifts B's feeling toward A's.
4. B now shows the emotion and becomes a source for others.
5. In a dense group the chain repeats, and moods converge.

This is the standard three-step chain: mimicry, feedback, convergence. [[hatfield-1994-emotional-contagion]] No note in the library tests the whole chain in a crowd (searched: skeptic, 2026-12-26, library grep for mimicry among notes that mention a crowd, audience or gathering, 6 notes, all laboratory or conceptual).

## Boundary conditions
- Needs perceptual contact: people must see or hear each other.
- One theory holds that mimicry depends on the relationship between the two people. It predicts more copying inside a group that shares a goal and less across group lines. [[hess-2013-emotional-mimicry-social-regulation]]
- Evidence supports copying of pleasant versus unpleasant tone. Copying of specific emotions, such as fear versus anger, is thinly supported.
- The feedback step is shown for expressions people know they are making. It is not shown for unnoticed ones. [[coles-2022-many-smiles]]

## Evidence
- The founding statement is a book-length review across several fields. It proposes the chain. No effect sizes are verified. [[hatfield-1994-emotional-contagion]]
- Step 3, the failed test. A registered replication in 17 laboratories reran the 1988 pen-in-mouth study. The original difference in funniness ratings was 0.82 units on a 10-point scale. The pooled replication difference was 0.03 units, 95% confidence interval -0.11 to 0.16. [[wagenmakers-2016-facial-feedback-rrr]] The source note records a 2018 paper, with no note of its own, arguing that the replication told participants a camera was recording them, which the original did not, and that feeling observed removes the effect.
- Step 3, the partial rescue. A preregistered adversarial study with 3,878 participants in 19 countries found that copying a pictured smile and forming a smile on instruction both raised reported happiness. The pen task gave less conclusive evidence. No effect size is verified. [[coles-2022-many-smiles]] The note also records a 2019 meta-analysis of 138 studies, with no note of its own, that found a small and variable feedback effect.
- Steps 2 to 3 as a correlation. A meta-analysis of 162 effects from 28 studies found a significant but weak positive link between measured facial mimicry and empathy, and no significant link with emotion recognition. No pooled coefficient is verified. [[holland-2021-facial-mimicry-meta]]

Grade: contested. The strong studies exist, but they test feedback inside one person, not transfer between people, and they point both ways. The one held study of felt mood that assigns the contact is on roommates. It does not measure mimicry, and it finds little convergence (Best counter-evidence). No verified study in the library shows mimicry carrying emotion through a crowd. No ledger claim covers face-to-face mimicry. The nearest, [[emotional-contagion-through-feeds]], is contested.

## Best counter-evidence
- The best-known proof of unnoticed facial feedback did not replicate. [[wagenmakers-2016-facial-feedback-rrr]]
- Where feedback does appear, people know they are smiling. Demand effects stay a live explanation. [[coles-2022-many-smiles]]
- Mimicry is tied to empathy only loosely, and the pooled studies are correlational. A weak link cannot be the main engine of transfer. [[holland-2021-facial-mimicry-meta]]
- A short opinion article says the contagion model has come close to dogma in cognitive science and probes its limits, treating expressions as communication. An argument with no data; only its abstract was read. [[dezecache-2015-contagion-limits]]
- A review of transfer studies concludes that people do copy expressions, but that transfer of feeling does not appear to depend directly on that copying. [[parkinson-2011-interpersonal-emotion-transfer]]
- The end of the chain, moods converging among people in contact (step 5), has one held test with the contact assigned. Among 1,641 first-year students with roommates picked by their universities, a student's happiness about seven months later did not follow the roommate's starting happiness: -0.020 per roommate point (SE 0.028), with the upper end of the 95% interval at 0.04 on a 0 to 9 scale. Anxiety followed weakly: 0.053 (p = 0.05, and 0.15 after the authors' correction for three tests). Mimicry was not measured, and the screens record lasting mood, not emotion in the moment. So the study bears on the outcome of the chain, not on its steps. Two to four people sharing a room (79% in doubles) are also not a dense group. [[eisenberg-2013-roommate-mental-health-contagion]]

## Rival explanations
- Independent people responding to the same signal. A goal, a bang or a price move reaches everyone at once. Faces match because the event matches.
- Selection, not influence. People in one crowd chose to be there. Fans of one team arrive with the same hopes.
- Social appraisal. The other person's emotion is information about the event, and the observer re-judges the event. See [[emotional-contagion-appraisal]].
- Mimicry as a result, not a cause. People who already feel close copy each other more. Affiliation drives both the copying and the shared feeling. See [[self-categorization-theory]].

## Real example
The pen study itself is the documented case. In 1988 a single experiment reported that a forced smile-like mouth shape made cartoons funnier. It became the standard proof of step 3. In 2016, 17 laboratories under one protocol found a difference near zero. In 2022 the original author joined critics in a 19-country test, and the effect survived only for deliberate smiles. The best-known single proof stood for 28 years before a coordinated rerun. [[wagenmakers-2016-facial-feedback-rrr]] [[coles-2022-many-smiles]]

## How to use it
- Sales and service: a genuine warm expression raises the chance of a warm response from someone who already sees you as on their side. Expect a small shift in tone, not a change of mind.
- Marketing: real customers' real reactions carry pleasant or unpleasant tone. Never stage them.
- Trading: on a trading floor or a live video feed, visible alarm may spread tone. No verified evidence shows mimicry driving prices. Visible mood more likely reflects a shared signal. See [[collective-fear]].
- Events: lines of sight between audience members matter if any of this holds. See [[sport-crowds]] and [[collective-effervescence]].

## How it fails or backfires
- Across group lines, a smile can be read as mockery and trigger the opposite expression.
- A performed emotion that observers detect as performed loses its effect and costs trust.
- Analysts who assume automatic contagion revive the "mindless crowd" picture of [[le-bon-group-mind]] and [[mcdougall-group-emotion]], and miss what the crowd is reacting to.

## Diagnostic questions
1. Could people see or hear each other, or only the event?
2. Did the mood reach people who could not perceive the event themselves?
3. Did it cross group lines, or stop at them?
4. Was the shared feature only pleasant or unpleasant tone, or a specific emotion with a specific target?
5. Did expressions change before reported feelings, or after?
