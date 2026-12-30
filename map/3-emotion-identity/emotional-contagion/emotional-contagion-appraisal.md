---
id: emotional-contagion-appraisal
type: model-card
title: Emotional contagion by social appraisal
branch: 3
grade: contested
sources: [coles-2022-many-smiles, parkinson-2011-interpersonal-emotion-transfer, parkinson-2009-affecting-others, hess-2013-emotional-mimicry-social-regulation, holland-2021-facial-mimicry-meta, hatfield-1994-emotional-contagion, garcia-2019-collective-emotions-paris, dezecache-2015-contagion-limits, wagenmakers-2016-facial-feedback-rrr, eisenberg-2013-roommate-mental-health-contagion]
related: [emotional-contagion-mimicry, digital-emotion-contagion, informational-conformity, collective-fear, moral-outrage, ingroup-and-outgroup, self-categorization-theory, source-credibility, affect-heuristic, panic-myth, shared-fate]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence and Best counter-evidence, diary study: the check on 49 decisions with the other person's own private ratings added, with its correlations, its two nulls and what it means for the appraisal route; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "both diary bullets against the Parkinson 2009 note: 49 decisions, 19 participants, four correlations, null for anxiety at the second time point, null for appraisals: match. Grade sentence (one lab, contested) still true", verdict: pass}
o3_p8: {date: 2026-12-27, added: [eisenberg-2013-roommate-mental-health-contagion], changed: "Best counter-evidence: the held assigned-roommate study added, with the anxiety and happiness figures, the overall null and its limits for this route; Rival explanations: held evidence of selection inside an assigned tie; grade paragraph and grade untouched"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read whole. The new counter-evidence bullet and the selection line against the Eisenberg note and the author manuscript (PMC4381550): 1,641 first-year students, anxiety 0.053 (p = 0.05; 0.15 after correction for three tests), happiness -0.020 (SE 0.028), composite null not rejected, no appraisal measure in the study, closeness worded somewhat more likely. Impact bullets: cured; limits stated (transfer and not the route, months and not a decision moment). Grade paragraph left as ruled; library grep for appraisal: only the two Parkinson notes and the Hess theory paper bear on the route, so the one-group line and the no-replication line hold. Grade rule: contested stands. Sources all cited and verified. wording_check --offline --cross: 0 prose hits; own 7-word run test: 0 hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [dezecache-2015-contagion-limits, wagenmakers-2016-facial-feedback-rrr], thin_lines_changed: 0}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the two added notes: dezecache-2015 (opinion article, no data, abstract only) and wagenmakers-2016 (17 laboratories, pooled difference near zero). Both match. Absence lines tried by library grep for appraisal: only the two Parkinson notes and the Hess theory paper bear on this route, so no replication, meta-analysis or large preregistered test is held, and the one-group line stands. No ledger claim covers it. carryback.py at min-score 5: nothing missing that bears on the claim. Sources all verified and cited; labels match; wording check clean.", verdict: pass}
glossary:
  social appraisal: Using another person's emotion as evidence about how to judge an event.
  appraisal: A person's judgment of what an event means for them, such as how risky or important it is.
  emotion transfer: One person's emotion producing a similar emotion in another, by any route.
---
## Claim
People come to share an emotion because they read each other's emotions as information about an event and re-judge that event, not because they copy faces.

## Mechanism
1. An event or choice is in front of two or more people.
2. Person A reacts with visible emotion: fear, excitement, anger.
3. Person B notices the reaction and what it is aimed at. Cues such as where A is looking can do this without B being aware.
4. B treats the reaction as evidence. "She is afraid of this, so it may be dangerous."
5. B's judgment of the event shifts: more risky, more important, more unfair.
6. B's own emotion follows the new judgment.
7. B's reaction becomes evidence for the next person.

The emotion is about something. [[emotional-contagion-mimicry]] needs no object. This route is [[informational-conformity]] applied to feeling.

## Boundary conditions
- Needs a shared object. The crowd catches fear of something.
- Works best when the event is ambiguous and B has little evidence of their own.
- Depends on the source. B must think A's reaction is a valid guide: same situation, same interests, some competence. See [[source-credibility]] and [[ingroup-and-outgroup]].
- Should fail, or reverse, when B judges the event differently from A. A rival's joy at a goal is bad news.

## Evidence
- A narrative review sets out the two routes and what each predicts. It concludes that people do copy expressions automatically, but that transfer of feeling does not appear to depend directly on that copying. Transfer can follow changes in how the observer interprets the event. No new data. [[parkinson-2011-interpersonal-emotion-transfer]]
- A diary study: 41 participants recorded decisions that involved other people over 3 weeks. Their own anxiety and excitement tracked the emotion they perceived in the other person. Appraisals of risk and importance partly mediated the transfer of anxiety. The abstract gives no coefficients; those the library holds are from a smaller check in the accepted manuscript, given under Best counter-evidence. [[parkinson-2009-affecting-others]]
- An independent theory paper argues that people copy what an expression means in its setting, not muscle movements as such, and that copying varies with the relationship. So even mimicry depends on interpretation. No new data. [[hess-2013-emotional-mimicry-social-regulation]]
- A short opinion article from another team says the contagion model has come close to dogma and probes where it stops working, treating emotional expressions as communication. An argument with no data; only its abstract was read. [[dezecache-2015-contagion-limits]]
- Indirect support: a meta-analysis of 162 effects from 28 studies found facial mimicry only weakly related to empathy and unrelated to emotion recognition. That leaves room for a second route. It does not test appraisal. [[holland-2021-facial-mimicry-meta]]

Grade: contested. The direct evidence is one small correlational diary study and one review from the same lab: one group. The library holds no replication, meta-analysis or large preregistered test of this route. No ledger claim exists yet.

## Best counter-evidence
- In the diary study the other person's emotion still predicted the participant's emotion after appraisals were controlled. Something more direct, or unmeasured, remained. [[parkinson-2009-affecting-others]]
- Most of the study's analyses rest on one person's ratings of both people. One check does not: for 49 decisions, from 19 participants, the other person rated their own anxiety and excitement in private. Those ratings went with the participant's own emotion (r = .42 for anxiety at the first time point; .57, .44 and .44 for excitement), but not for anxiety at the second time point. None of them went with the participant's appraisals, so the check supports the link and not the appraisal route. Both people still report on themselves. [[parkinson-2009-affecting-others]] Mediation in correlational data cannot prove causal order. Feeling anxious may make a choice look riskier, not the reverse.
- With partner choice removed, transfer is weak at most. The library holds one study of felt mood between people in daily contact that assigns the contact: 1,641 first-year students with roommates picked by their universities, screened before arrival and about seven months later. For each extra point on the roommate's starting anxiety score, the student's own later score rose by 0.053 points (p = 0.05, and 0.15 after the authors' correction for three tests). Happiness showed no transfer (-0.020, SE 0.028). Taken as one question, the null of no mental health contagion is not rejected. Limits for this card: no appraisals were measured, so the study tests transfer and not this route, and it measures mood on self-report screens months apart, not feeling at the moment of a decision. [[eisenberg-2013-roommate-mental-health-contagion]]
- The rival account has a tested step: deliberately copied smiles did raise reported happiness in a preregistered study of 3,878 people. [[coles-2022-many-smiles]] The earlier rerun of the pen-in-mouth form of that step, pooled over 17 laboratories, found a difference near zero. [[wagenmakers-2016-facial-feedback-rrr]] The rival's standard statement is [[hatfield-1994-emotional-contagion]].

## Rival explanations
- Independent people responding to the same signal. Two people facing the same risky choice both feel anxious with no transfer. This is the main threat to the diary evidence.
- Selection, not influence. People choose partners, friends and crowds that already judge the world as they do. One held study shows selection even inside an assigned tie: roommates who started with similar mental health were somewhat more likely to grow close. That is sorting on mood, not on judgments of an event. [[eisenberg-2013-roommate-mental-health-contagion]]
- Mimicry and feedback. Feeling passes through copied expression, with no judgment in between. See [[emotional-contagion-mimicry]].
- Reverse causation. Mood colours judgment. See [[affect-heuristic]].

## Real example
After the Paris attacks of November 2015, a study of 62,114 Twitter users found a shared negative emotional response in tweets right away, then a rise in solidarity words that lasted months. Most of these users were not at the scene and saw no faces. Their shared emotion had a clear object. That fits the appraisal route better than mimicry. It does not prove it: everyone also saw the same news, the design is correlational, and the measure is word use, not felt emotion. [[garcia-2019-collective-emotions-paris]]

## How to use it
- Marketing and sales: a real customer's real reaction tells an uncertain buyer how to judge a product. Show who reacted and to what. Use real reactions only.
- Trading: in hard-to-value situations, visible alarm or excitement among informed-looking participants raises the probability that others re-rate the risk. This describes a mechanism. It is not a signal.
- Crisis communication: if this route holds, calm from a trusted, visibly informed source should lower risk appraisals, and calm that contradicts what people can see should raise them. Neither is tested in the sources here. See [[panic-myth]] and [[collective-fear]].
- Movements: anger spreads when people accept the judgment that an act was unfair. See [[moral-outrage]].

## How it fails or backfires
- Out-group or distrusted sources produce no shift, or the opposite emotion.
- A confident wrong reaction spreads a wrong judgment. Shared fear then feels like confirmation.
- Staged reactions exploit this route. Detect them; never build them. See [[synthetic-consensus]].

## Diagnostic questions
1. What is the emotion about? Can people name the object?
2. Did people's judgment of the event change, or only their mood?
3. Did the emotion spread to people who could not see faces, such as readers of text?
4. Whose reactions moved people: anyone nearby, or sources seen as informed and on their side?
5. Did opponents show the opposite emotion to the same event?
