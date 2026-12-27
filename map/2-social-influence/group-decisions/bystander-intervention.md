---
id: bystander-intervention
type: model-card
title: Bystander intervention
branch: 2
grade: contested
sources: [darley-1968-bystander-intervention, latane-1981-group-size-helping, fischer-2011-bystander-meta-analysis, liebst-2019-cctv-bystander, philpot-2020-cctv-intervention, levine-2008-responsive-bystander, manning-2007-kitty-genovese, kassin-2017-killing-kitty-genovese, drury-2009-london-bombings, dezecache-2021-mass-shooting, choi-2025-itaewon-bystander-cpr]
related: [pluralistic-ignorance, informational-conformity, descriptive-and-injunctive-norms, social-identity-theory, self-categorization-theory, shared-fate, collective-resilience, panic-myth, what-died-and-why, social-proof]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD: the added bullet against the drury-2009, dezecache-2021 and choi-2025 notes and their abstracts opened at OpenAlex: help more common than selfish acts; supportive acts often reported; 19 of 22 resuscitations by bystanders among 119 registered victims: match. The limit is right: none of the three relates help to the number of bystanders. In step with the ledger claim bystander-apathy. Grade contested unchanged. All 11 sources verified and cited, 9 units. carryback.py at score 3 read. wording_check offline cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
glossary:
  bystander effect: Each individual is less likely, or slower, to help when other observers are present.
  diffusion of responsibility: Felt personal duty to act is divided among everyone believed to know about the emergency.
  individual-level helping: The probability that one given bystander acts.
  aggregate helping: The probability that at least one person in the group acts.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; all verified: true. Re-fetched abstracts of Fischer 2011, Liebst 2019, Philpot 2020, Levine 2008, Darley 1968, Manning 2007 and Kassin 2017 on OpenAlex: 105 effect sizes, over 7,700 participants, g = -0.35 fixed effects, 764 bystanders, 81 incidents, N = 219, 9 of 10 and p < .01 all match; no retraction flags."
    - "Grade contested stands: the card may not out-grade the ledger claim bystander-apathy. The narrow individual-level statement has a meta-analysis plus an independent field study and would meet the solid rule if the ledger carried it as its own claim."
    - "The Genovese story is framed as a dead anecdote. Counter-evidence is fair and its shared-researcher limit is stated. Four rival explanations, ten sections, usable diagnostics. Marketing use is flagged as untested extrapolation."
  fixes:
    - "Mechanism step 2: added that the look-at-others step is not tested in the cited notes and that Darley 1968 used unseen bystanders."
    - "Counter-evidence: 'the first studies measure intention' was an inference; replaced with the study descriptions in the Levine abstract."
carryback_p8: {date: 2026-12-27, added: [drury-2009-london-bombings, dezecache-2021-mass-shooting, choi-2025-itaewon-bystander-cpr], thin_lines_changed: 0, changed: "Best counter-evidence: three records of help in dangerous emergencies added, as in the ledger claim bystander-apathy; grade untouched"}
---
## Claim
Each added stranger lowers each person's chance of helping in an ambiguous, low-danger emergency, yet the chance that someone helps usually stays high and rises with numbers, and shared identity can reverse the individual effect.

## Mechanism
1. A person notices an event and must decide whether it is an emergency.
2. The event is ambiguous. The person looks at others, who look calm because they are also unsure. See [[pluralistic-ignorance]]. This step is the standard account; no source note here tests it directly, and the founding experiment used unseen bystanders.
3. The person believes others also know. Felt responsibility is divided among them.
4. Reporting or acting is delayed or does not happen. The original authors named shared responsibility as the cause and rejected apathy. [[darley-1968-bystander-intervention]]
5. Counter-force: clear danger removes the ambiguity and raises arousal, and other bystanders become physical support. [[fischer-2011-bystander-meta-analysis]]
6. Counter-force: when bystanders know each other, or share a category with the victim, numbers encourage helping. [[levine-2008-responsive-bystander]]
7. At group level, more people means more chances that one of them acts, even while each person's own chance falls.

## Boundary conditions
- Strongest among strangers, in ambiguous situations, with low danger.
- Weaker when the situation is dangerous, a perpetrator is present, or the cost of helping is physical. [[fischer-2011-bystander-meta-analysis]]
- Weaker when bystanders are not strangers, and reversed among friends in scenario studies. [[levine-2008-responsive-bystander]]
- In real street violence a social tie to someone in the conflict predicted stepping in more strongly than bystander numbers did. [[liebst-2019-cctv-bystander]]
- The field video covers public conflicts on urban cameras, not medical emergencies.

## Evidence
- Founding experiment: participants overheard a staged seizure. Those who believed one or four unseen others also heard it felt less responsible and reported more slowly (p < .01). Personality measures did not predict helping. [[darley-1968-bystander-intervention]]
- Ten-year review: inhibition of helping appeared consistently across settings and techniques. It shares an author with the founding study. [[latane-1981-group-size-helping]]
- Meta-analysis: 105 independent effect sizes, more than 7,700 participants, overall g = -0.35 in a fixed-effects model. [[fischer-2011-bystander-meta-analysis]]
- Field video, Copenhagen: 764 bystanders in 81 violent incidents. Each person was less likely to intervene as more bystanders were present. The authors had expected the reverse. [[liebst-2019-cctv-bystander]]

Grade: contested, held to the ledger claim [[bystander-apathy]], which is graded contested because the popular form says groups do not help. The ledger notes that the narrow individual-level statement would meet the rule for solid on the meta-analysis plus the independent field study. The founding anecdote, [[the-38-genovese-witnesses]], is graded dead.

## Best counter-evidence
- Field video from the United Kingdom, the Netherlands and South Africa, N = 219 public conflicts: at least one bystander intervened in 9 of 10. More bystanders went with a greater likelihood that someone intervened. [[philpot-2020-cctv-intervention]]
- Four experiments: group size encouraged helping among friends and among people who shared a category with the victim. The authors conclude the effect is not a generic result of group size. Study 1 used a scenario; Study 4 measured real helping. [[levine-2008-responsive-bystander]]
- The pooled number assumes one true effect. With moderators this strong, hold it loosely.
- Limits of the counter-evidence: the opposing studies share one researcher, and the camera study has no independent replication.
- Outside those studies, records of three dangerous emergencies also show help: mutual help was more common than selfish acts after the 2005 London bombings ([[drury-2009-london-bombings]]), survivors of the Bataclan attack often reported supportive acts ([[dezecache-2021-mass-shooting]]), and in the Itaewon crush bystanders gave 19 of the 22 resuscitations begun before ambulance crews took over, among 119 registered victims ([[choi-2025-itaewon-bystander-cpr]]); none of the three relates help to the number of bystanders.

## Rival explanations
- Independent people responding to the same signal. Each bystander judges alone that the event is ambiguous or not serious. Inaction is common because the signal is weak, not because others are present.
- Selection, not influence. People in a large crowd of strangers differ from a person alone or with friends: they are in transit, far from home, less tied to the place. Camera footage also covers only recorded events.
- Audience inhibition. People hold back from fear of looking foolish in front of others. See [[normative-conformity]].
- Identity, not numbers. What matters is who the others are. See [[self-categorization-theory]] and [[shared-fate]].

## Real example
The murder of Kitty Genovese launched the field. The story said 38 witnesses watched and did nothing. Archival work found no evidence that 38 were present, that witnesses watched the murder, or that they stayed inactive. [[manning-2007-kitty-genovese]] A second archival study reports that police started the silent-bystander story and that two bystanders later caused the killer's capture. [[kassin-2017-killing-kitty-genovese]] The laboratory effect stands on experiments, not on this case.

## How to use it
- Safety and events: make the emergency unambiguous, and give one named person the task. Build on shared identity in the crowd. See [[collective-resilience]].
- Marketing and sales: a request sent to a whole list divides responsibility in the same way. A request to one named person with one clear action avoids that. This is an extrapolation from emergencies and is untested here.
- Trading: no direct use. Do not stretch it to markets.

## How it fails or backfires
- Teaching that groups never help is false and may itself lower helping by setting a passive norm.
- Predicting no help in a real public conflict will be wrong about 9 times in 10 on the camera data.
- Predicting a reversal in every dangerous event is also wrong: the Copenhagen footage shows the individual effect in real violence.

## Diagnostic questions
1. Is the question whether each person helps, or whether anyone helps?
2. Are the bystanders strangers, friends, or members of one group with the victim?
3. How ambiguous is the event, and how dangerous?
4. Has anyone been made personally responsible?
5. Can bystanders see and talk to each other?
6. Does the account rest on measured behaviour or on a retold story?
