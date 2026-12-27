---
id: mcdougall-group-emotion
type: model-card
title: "McDougall: group emotion"
branch: 1
grade: contested
sources: [mcdougall-1920-group-mind, allport-1924-social-psychology, hatfield-1994-emotional-contagion, dezecache-2015-contagion-limits, kramer-2014-facebook-emotional-contagion, goldenberg-2020-digital-emotion-contagion, quarantelli-1954-panic, johnson-1987-who-concert, wagenmakers-2016-facial-feedback-rrr, coles-2022-many-smiles, holland-2021-facial-mimicry-meta, kross-2019-counting-emotion-words, panger-2015-reassessing-facebook-experiment, rosenbusch-2019-emotion-transfer-youtube, aguirre-2011-station-fire, fahy-2012-panic-fire, haghani-2019-panic-irrationality-herding, elinder-2012-maritime-disasters, frey-2010-titanic-lusitania, parkinson-2009-affecting-others, parkinson-2011-interpersonal-emotion-transfer, hess-2013-emotional-mimicry-social-regulation, konvalinka-2011-synchronized-arousal-firewalking, pizarro-2022-collective-effervescence-meta, verma-2014-expression-of-concern-kramer, dezecache-2021-mass-shooting, drury-2018-emergency-identity, fowler-2008-spread-happiness, eisenberg-2013-roommate-mental-health-contagion]
related: [le-bon-group-mind, tarde-imitation, freud-leader-identification, emotional-contagion-mimicry, emotional-contagion-appraisal, digital-emotion-contagion, collective-effervescence, collective-fear, panic-myth, what-died-and-why]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 read in full. Compared with the notes: parkinson-2009 and 2011, hess-2013, konvalinka-2011, fowler-2008 (25%, interval 1 to 57%), verma-2014, dezecache-2021, drury-2018, elinder-2012 (no link with duration over 18 wrecks), pizarro-2022, holland-2021. The nearest-evidence line on face-to-face transfer was tried by grep over library/ and holds. carryback.py at score 3 read. Wording check: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "grade contested confirmed; matches the contested ledger claims it cites, and the dead parts are labelled dead"
    - "re-fetched abstracts of kramer-2014, johnson-1987 and quarantelli-1954; 689,003 confirmed in the significance statement on PubMed Central"
    - "fix: 'panic flight is rare' attributed to the standard reading, since the Quarantelli abstract gives no frequency"
    - "fix: 'died outside the venue' changed to 'before the concert began', which is what the abstract supports"
    - "fix: removed 'a little' for the Facebook effect; no effect size is in a verified note"
last_checked: 2026-12-27
o3_p8: {date: 2026-12-27, added: [eisenberg-2013-roommate-mental-health-contagion], changed: "Boundary conditions and Evidence: two held tests of transfer between people in contact named and told apart, the diary of emotion at a decision and the assigned-roommate study of mood over about seven months, with the roommate figures, the overall null and the limits; the Framingham happiness sentence now carries the one held assignment test and its authors' caveat; Rival explanations: selection inside an assigned tie; grade untouched"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read whole. Every added sentence against the Eisenberg note and the author manuscript (PMC4381550): 1,641 of 4,971 eligible (33%), happiness -0.020 (SE 0.028) with upper 95% bound 0.04 on a 0 to 9 scale, anxiety 0.053 (p = 0.05; 0.15 in the note to Table II), depression among men 0.088 (p = 0.03) called exploratory, the composite null not rejected, rooms 79% double, 17% triple, 4% quad (Table I), about seven months, not a direct refutation with the three reasons, closeness worded somewhat more likely. The diary and Framingham sentences are unchanged in content. Impact bullets for old L45 and L50: cured, superlative gone; optional selection bullet taken. The two-held-studies line tried by library grep for roommate, dyad, spouse, co-worker, diary, mood convergence, emotion transfer and mood contagion: holds. Sibling claim tells the two studies apart the same way. Grade rule: contested stands; five grade labels equal today's grades. wording_check --offline --cross: 0 prose hits; own 7-word run test: 0 hits.", verdict: pass}
glossary:
  sympathetic induction: "McDougall's term for an emotion being aroused in an observer by the sight of its expression in others."
  organised group: "In McDougall, a lasting group with a shared self-idea, traditions, rivals and division of roles."
carryback_p8: {date: 2026-12-26, added: [wagenmakers-2016-facial-feedback-rrr, coles-2022-many-smiles, holland-2021-facial-mimicry-meta, kross-2019-counting-emotion-words, panger-2015-reassessing-facebook-experiment, rosenbusch-2019-emotion-transfer-youtube, aguirre-2011-station-fire, fahy-2012-panic-fire, haghani-2019-panic-irrationality-herding, elinder-2012-maritime-disasters, frey-2010-titanic-lusitania], thin_lines_changed: 1, twins_14: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "the weakly-tested line is the note-taker's reading and is now marked so"}, r2_sign: {date: 2026-12-27, added: [parkinson-2009-affecting-others, parkinson-2011-interpersonal-emotion-transfer, hess-2013-emotional-mimicry-social-regulation, konvalinka-2011-synchronized-arousal-firewalking, pizarro-2022-collective-effervescence-meta, verma-2014-expression-of-concern-kramer, dezecache-2021-mass-shooting, drury-2018-emergency-identity, fowler-2008-spread-happiness], thin_lines_changed: 1, changed: "held direct test and review of face-to-face transfer added; mimicry limits linked to their own note; nearest-evidence line restated; Lusitania time-pressure reading now carries the 18-wreck non-confirmation; grade untouched"}}
---
## Claim
McDougall claimed in 1920 that a crowd intensifies emotion because each member's expressed feeling directly arouses the same feeling in the others, and that this lowers thinking unless the group is organised; the intensification idea is a live but contested hypothesis, and the panic and group-mind parts are dead.

## Mechanism
The steps are McDougall's propositions in [[mcdougall-1920-group-mind]]. He reported no experiment and no systematic observation.

1. One member expresses an emotion in face, voice or posture.
2. Sympathetic induction: seeing the expression arouses the same emotion in observers.
3. Observers express it in turn. Members excite each other in a loop.
4. The result is what he called the "exaltation or intensification of emotion".
5. Strong emotion hampers observation and reasoning. In danger, fear at full force sweeps away self-restraint. That is his account of panic.
6. Organisation reverses the loss. Five conditions lift a group above the crowd: continuity, a shared idea of the group, rivalry with other groups, traditions, and differentiated roles.

## Boundary conditions
- The claim is about people who can see and hear each other. Online evidence concerns posts in feeds and comments under videos, and is a different setting.
- Induction is not context-free. [[hess-2013-emotional-mimicry-social-regulation]], a review with no new data, argues that mimicry depends on the tie between the two people and tracks pleasant versus unpleasant tone, not specific emotions. One field study fits: at a fire-walking ritual, the heart-rate patterns of walkers matched those of relatives who watched and not those of unrelated spectators ([[konvalinka-2011-synchronized-arousal-firewalking]]; 38 people, one event, arousal and not a named emotion).
- Panic flight, on the standard reading, is rare and needs specific conditions: perceived entrapment, a sense that the group is powerless, and felt isolation ([[quarantelli-1954-panic]]).
- The library holds no meta-analysis of emotion transfer in face-to-face groups (searched 2026-12-27: library notes typed meta-analysis that mention emotion). Two pools touch the edges. [[pizarro-2022-collective-effervescence-meta]] covers felt effervescence at gatherings, as correlations between self-reports. [[holland-2021-facial-mimicry-meta]] covers mimicry and empathy between individuals. Beside the Framingham cohort paper, two held studies test whether a person's own reported feeling follows that of someone in daily contact, and they differ in kind: a diary of emotion at the moment of a decision, and a study of mood between assigned roommates over about seven months. All three are under Evidence (searched 2026-12-27: library/ for roommate, dyad, spouse, co-worker, mood convergence, emotion transfer, emotional contagion and mood contagion).

## Evidence
- [[hatfield-1994-emotional-contagion]]: a book-length review that restates induction as three steps: mimicry, bodily feedback, convergence of feeling. No effect sizes verified. The source note judges the full chain weakly tested; no opened page says so.
- The first two steps have been tested apart from crowds. Feedback: [[wagenmakers-2016-facial-feedback-rrr]] pooled 17 direct replications of the pen-in-mouth study and found a difference of 0.03 rating units, against 0.82 in the original. The adversarial [[coles-2022-many-smiles]], preregistered with 3,878 participants in 19 countries, found that copying or deliberately forming a smile raised reported happiness; the pen task was less conclusive. Neither tests transfer between people. Mimicry: [[holland-2021-facial-mimicry-meta]] pooled 162 effects from 28 studies and found a weak positive link between mimicry and empathy and none with emotion recognition.
- Beside the Framingham cohort paper below, two held studies test whether a person's own reported feeling follows that of someone in daily contact. They differ in kind. The first is [[parkinson-2009-affecting-others]]: 41 people kept a diary for 3 weeks of decisions that involved someone else. Their own anxiety and excitement tracked the other person's, and the link remained after their appraisals were controlled. It measures emotion at the moment of a decision. It is self-report and correlational, and its note records no direct replication. [[parkinson-2011-interpersonal-emotion-transfer]], a narrative review from the same lab, concludes that people do copy expressions but that transfer does not appear to depend directly on that copying; a second route runs through how the observer judges the event. The two count once.
- The second assigns the contact. [[eisenberg-2013-roommate-mental-health-contagion]] followed 1,641 first-year students at two United States universities whose roommates the housing offices had picked, 33% of those eligible. Each filled in self-report screens before arrival and about seven months later. Happiness did not pass: for each extra point on the roommate's starting score, the student's own later score changed by -0.020 (SE 0.028), and the upper end of the 95% interval is 0.04 on a 0 to 9 scale. Anxiety passed weakly: 0.053 (p = 0.05, and 0.15 after the authors' correction for three tests). Depression passed among men only (0.088, p = 0.03), a subgroup result the authors call exploratory. Taken as one question, the null of no mental health contagion is not rejected. Limits for this card: self-report screens at two points, lasting mood and not emotion in the moment, two to four people sharing a room (79% in doubles) and not a crowd. It does not test induction by the sight of an expression.
- At longer range, [[fowler-2008-spread-happiness]] reported that a friend within a mile becoming happy went with a 25% higher chance of being happy (95% CI 1% to 57%). That is observational network data. The one held assignment test of that result is the roommate study above, on a different tie, and it found no spread of happiness. Its authors say it is not a direct refutation: roommates are not old friends or kin, the students are young, and the contact lasted about seven months. The ledger claim [[network-contagion-of-obesity-and-happiness]] is graded contested.
- [[kramer-2014-facebook-emotional-contagion]]: a randomised field experiment on Facebook, with 689,003 users according to its significance statement. Lowering positive posts in the feed led to fewer positive and more negative words in users' own posts, and the reverse. Limits: word counts are not felt emotion, and the journal published an expression of concern about consent ([[verma-2014-expression-of-concern-kramer]]). A feed is not a crowd. [[kross-2019-counting-emotion-words]] tested the measure: in 4 experience-sampling studies of young adults, reported feelings did not predict emotion words in the same people's Facebook posts, while judges' ratings of the posts did. [[panger-2015-reassessing-facebook-experiment]] argues, with no new data, that the design was too weak to support claims about well-being.
- [[rosenbusch-2019-emotion-transfer-youtube]]: a different team, platform and method. Across 2,083 vlogs from 110 creators, the emotion of a single video predicted the emotion in viewer comments, and so did the channel's average, which the authors read as homophily. Correlational, and it scores expression by word lists.
- [[goldenberg-2020-digital-emotion-contagion]]: a review that treats proof of real emotional transfer online as unsettled.
- Ledger: [[emotional-contagion-through-feeds]] is graded contested. [[collective-effervescence-bonds-ritual-crowds]] is graded contested. [[the-group-mind]] is graded dead.

## Best counter-evidence
- [[dezecache-2015-contagion-limits]]: an opinion article arguing that the contagion model has hardened into near dogma and has limits. It treats emotional expressions as signals in communication. Only the short abstract was opened. Its first author later interviewed 32 survivors of the Bataclan attack and found that supportive acts were often reported ([[dezecache-2021-mass-shooting]]); the two count once.
- [[quarantelli-1954-panic]]: field data on disasters. Panic is a narrow behaviour with specific conditions, not the general response to danger. This contradicts McDougall's panic passage. The review [[drury-2018-emergency-identity]] describes mutual support in emergencies and ties it to shared identity. The ledger claim [[mass-panic-in-disasters-is-rare]] is graded contested, since the evidence is case-based. Independent later work fits it: a census of the Station nightclub fire across 179 groups ([[aguirre-2011-station-fire]]) and a fire-safety review that found panic very rare in fire incidents ([[fahy-2012-panic-fire]]). Two limits are held. [[haghani-2019-panic-irrationality-herding]] finds no agreed definition of panic, so its rarity is hard to check. [[elinder-2012-maritime-disasters]], on 18 maritime disasters and more than 15,000 people, found that crew survived at a higher rate than passengers and women at a lower rate than men; [[frey-2010-titanic-lusitania]] read survival on the Lusitania, which sank in 18 minutes, as selfish. The wider Elinder set found no link between how long a sinking took and how strongly the norm held, so it does not confirm the time-pressure reading. Both measure who lived, not what people did.
- [[johnson-1987-who-concert]]: interview transcripts from a fatal crowd crush. People helped each other. They did not trample others in blind fear.
- [[allport-1924-social-psychology]]: the crowd strengthens responses the person already has. No new mind and no transfer are needed.

## Rival explanations
- Independent people responding to the same signal: everyone at a match sees the same goal, and everyone in a fire smells the same smoke.
- Selection, not influence: people who already feel strongly choose to attend the rally or the concert. Selection also works after people are put together: among assigned roommates, those who started with similar mental health were somewhat more likely to grow close ([[eisenberg-2013-roommate-mental-health-contagion]]).
- Appraisal: others' reactions are information about what the event means for me. I become afraid because I conclude there is danger, not because fear was induced. See [[emotional-contagion-appraisal]].
- Shared identity: feeling one with the others produces a sense of emotional union. See [[collective-effervescence]].
- Physical cause: in a crush, pressure kills, not fear. See [[crowd-crush]].

## Real example
The Who concert, Riverfront Coliseum, Cincinnati, late 1979. People died before the concert began, and the press told the story as a stampede of fans. McDougall's model predicts exactly that: induced emotion at full force, then trampling. [[johnson-1987-who-concert]] analysed interview transcripts from patrons and police on duty. People did not run over others to get in. They tried to help those near them. Most of the competition was an effort to get out of the crush. The study is one event with no stated sample, so it sets no base rate. It does show the model failing in a case the press took as a clear illustration.

## How to use it
- Trading: "fear spread through the market" is a McDougall sentence. Check first whether sellers saw the same news or faced the same margin calls. See [[collective-fear]] and [[forced-selling]].
- Marketing and events: a live audience may strengthen feeling, but the cause may be the shared event or shared identity. Compare matched groups first.
- Online: expressed emotion in a feed shifts expressed emotion in one large experiment; the size of the shift is not verified here. The ranking system sits between sender and receiver. See [[digital-emotion-contagion]].
- Safety: plan for cooperative, information-seeking people. See [[panic-myth]] and [[crowd-safety-engineering]].

## How it fails or backfires
- Venue managers who expect panic may withhold information that people need in order to leave.
- Analysts who assume contagion miss the common cause, then overrate how far a mood will travel.
- The crowd-versus-organised-group contrast flatters institutions. Organised groups also err. See [[groupthink]].

## Diagnostic questions
1. Did the people share one stimulus, or did emotion appear in those who had not seen the stimulus?
2. Did emotion follow contact in time, person by person?
3. Were participants already alike in feeling before they gathered?
4. Is the measure felt emotion, or only expression or word use?
5. In an emergency, were exits seen as closing, and did people feel alone?
