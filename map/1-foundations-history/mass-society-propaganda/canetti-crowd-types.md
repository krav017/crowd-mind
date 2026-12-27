---
id: canetti-crowd-types
type: model-card
title: "Canetti: crowd types"
branch: 1
grade: hypothesis
sources: [canetti-1960-crowds-power, novelli-2013-crowdedness-identification, brighenti-2010-crowds-packs, reicher-2001-crowd-dynamics, mcphail-1991-madding-crowd, drury-2018-emergency-identity, helbing-2007-crowd-disasters, alnabulsi-2014-hajj-density-safety, ma-2013-crowd-quakes, sieben-2023-love-parade-eyewitnesses, gu-2025-collective-oscillations]
related: [le-bon-group-mind, tarde-imitation, freud-leader-identification, arendt-mass-atomization, hoffer-true-believer, mcphail-critique, social-identity-model-of-crowds, elaborated-social-identity-model, collective-effervescence, shared-fate, crowd-density-and-flow, crowd-crush, panic-myth, festival-crowds, pilgrimage-crowds, what-died-and-why]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Evidence, Novelli bullet, result sentence). Compared with the Method and Key findings of the novelli-2013-crowdedness-identification note (verified, re-signed 2026-12-20): 48 and 112 respondents unchanged; stronger identification goes with feeling less crowded, a place in the densest part and more positive emotion. The reworded sentence states an association, as the old one did; the limits sentence and the link are unchanged. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
glossary:
  open crowd: "Canetti's term for a crowd with no boundary that seeks to keep growing."
  closed crowd: "Canetti's term for a crowd that accepts a boundary and a limit on its size."
  discharge: "Canetti's term for the moment when crowd members drop distinctions of rank and feel equal."
  pack: "Canetti's term for the small, bounded band he treats as the ancestor of the crowd."
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; all verified: true. Re-fetched the abstracts of Novelli 2013 and Brighenti 2010 (OpenAlex) and the Borch record with its chapter list (Crossref): n = 48, n = 112, both indirect effects and the rise in positive emotion match. Helbing (Mina, 12 January 2006, laminar to stop-and-go to turbulent) and Drury 2018 match their verified notes."
    - "Grade hypothesis stands. No study tests the typology; the one examined piece rests on a single small study from the reicher-crowd-identity group with no independent replication. A concrete test is stated (blind coding, inter-coder agreement, prediction against density plus identification). The grade is the lowest that still asks for a test and does not out-grade the-group-mind (dead), which the card cites against Canetti's single-subject language."
    - "Canetti framed as literary vocabulary. Four rivals, ten sections, six diagnostic questions. Safety use warns against reading enjoyment as safe density. The trading bullet is labelled metaphor, not evidence."
  fixes:
    - "red-team re-audit 2026-12-13, verdict minor: seven notes cited in the body opened; abstracts of Novelli 2013, Helbing 2007, Drury 2018 and Brighenti 2010 re-fetched at OpenAlex; Novelli full text opened at Europe PMC. Fixes: the claim and boundary said the reversal holds only for identifiers, but the moderation was significant at the music event and not on the march; the Brighenti sentence now states what the abstract says (multiplicity, not a single subject) and the counter-evidence bullet records that it disputes the single-subject reading; borch-2012-politics-of-crowds removed from sources because the body never cites it"
    - "second red-team pass 2026-12-13: two phrases stood in quotation marks as if taken from the book, which was not opened; both are now plain paraphrase"
    - "Mechanism step 5: the five type names could not be traced (Open Library has no description, the Wikipedia article does not list them, OpenAlex abstracts searched); flagged in place as unconfirmed."
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): canetti-crowd-types, 1 row (reword)'
  opened:
  - 'Note novelli-2013-crowdedness-identification read (Method; Key findings).'
  changes:
  - 'Evidence, Novelli bullet: the result sentence reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-26, added: [alnabulsi-2014-hajj-density-safety, ma-2013-crowd-quakes, sieben-2023-love-parade-eyewitnesses], thin_lines_changed: 2}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: novelli-2013 (48 and 112 respondents, delay, setting, fee), alnabulsi-2014 (1,194 pilgrims, safety not comfort, same lab), ma-2013, sieben-2023 (136 statements). All match, and the Novelli twin line is cured. The line that no independent replication is held: library grep repeated, none found. carryback.py at min-score 5: no lead left that tests the typology or the touch reversal. Grade hypothesis unchanged, test stated. Fix in place: the periodic-motion paper was given second-hand through the ma-2013 note although it has a verified note of its own; the sentence now links gu-2025-collective-oscillations, added to sources. wording_check: 0 prose hits.", verdict: minor}
---
## Claim
Canetti proposed in 1960 that crowds form because density cancels the ordinary fear of being touched, and that they fall into types by shape and ruling emotion; this is a literary vocabulary with no direct test, and in the surveys from one lab that examined a piece of it, comfort in density went with identifying with the crowd.

## Mechanism
The steps follow [[canetti-1960-crowds-power]]. The book was not opened. The type names below follow standard descriptions of the book and should be checked against the text before quoting.

1. In daily life people keep their distance and fear the touch of strangers.
2. In a dense crowd that fear reverses. The closer the bodies, the greater the relief.
3. At the moment of discharge, differences of rank fall away and members feel equal.
4. By shape, a crowd is open, with no boundary and a drive to grow, or closed, with a boundary and a limit.
5. By ruling emotion, he sorts crowds into named types. Standard descriptions list baiting, flight, prohibition, reversal and feast crowds. These five names were not confirmed on any page opened for this card or its source note.
6. The crowd descends from the pack, a small bounded band. Symbols such as fire, sea and forest stand for the crowd in thought.

Canetti built his own terms and set aside the psychology of his day. [[brighenti-2010-crowds-packs]] reads his crowds and packs as multiplicities: neither a sum of individuals nor a single subject. That essay defends the terms as theory and tests nothing. Treat them as a lens.

## Boundary conditions
- The touch reversal is tied to identifying with the crowd. In the one paper on felt crowding, at the music event (n = 48, answers given from memory years later), weak identifiers felt worse as they felt more crowded and strong identifiers did not. On the march (n = 112) that moderation was not significant. The moderation detail is from the open full text, opened at Europe PMC (PMC3827307).
- Felt comfort has a hard physical ceiling. Past a certain density, flow turns turbulent and people are crushed whatever they feel.
- The types have no agreed measure. Two observers can sort the same event into different types.

## Evidence
- [[novelli-2013-crowdedness-identification]]: two surveys, read in the open full text on the PLOS site on 2026-12-26. Study 1 was an online questionnaire in March 2011, completed for a small fee by 48 people who had attended a free beach music event in Brighton on 13 July 2002. They answered from memory more than eight years later, and the authors name that delay as the study's first limit. Study 2 surveyed 112 people in the field at a trade-union march and rally in London on 3 November 2007. People who identified more strongly with the crowd reported feeling less crowded (study 1), more often stood in the densest part (study 2), and reported more positive emotion. Small self-selected samples, self-report, one research group.
- [[alnabulsi-2014-hajj-density-safety]]: a survey of 1,194 pilgrims at the 2012 Hajj. Low identifiers reported feeling less safe at higher density and high identifiers more safe. The outcome is reported safety, not comfort with touch, and the design is cross-sectional. It comes from the same lab, so it extends the result and is not an independent replication. None is held.
- [[drury-2018-emergency-identity]]: narrative review. A threat that hits everyone produces a sense of common fate and then mutual help. This resembles Canetti's felt equality but does not test him. See [[shared-fate]].

No study tests the typology. The grade is `hypothesis`: plausible, untested, and in need of a stated test.

Proposed test. Write a coding manual for the types from observable features: boundary, growth, target, direction of movement. Have trained coders classify filmed gatherings blind. Check that coders agree. Then check whether type predicts duration, growth or injuries better than density plus identification with the crowd. If coders cannot agree, or type adds no prediction, the typology is vocabulary only.

## Best counter-evidence
- [[mcphail-1991-madding-crowd]]: the classic theories explained crowds before anyone had recorded what people in them do. Observed gatherings show varied, purposive action, not one ruling emotion per crowd. See [[mcphail-critique]].
- [[reicher-2001-crowd-dynamics]]: the standard review contrasting classic models with models of crowd sociality. A pointer to the shared-identity literature, not separate evidence. See [[social-identity-model-of-crowds]].
- [[helbing-2007-crowd-disasters]]: video of the Mina disaster on 12 January 2006. Flow passed from smooth to stop-and-go to turbulent, and turbulence killed. A second team found the same signature in video taken just before the 2010 Love Parade disaster and reports that crowd pressure worked as a warning indicator ([[ma-2013-crowd-quakes]]); a later paper from another lab calls the Duisburg motion periodic, not turbulent ([[gu-2025-collective-oscillations]]). From a third lab, 136 police witness statements from that event describe falls, piling and wedging; helping was the behaviour named most often and witnesses rejected the idea of mass panic ([[sieben-2023-love-parade-eyewitnesses]]). The ledger grades [[crowd-crushes-come-from-density-not-panic]] `contested`.
- The ledger grades [[the-group-mind]] `dead`. A crowd said to want growth reads as a single subject. This paraphrases standard descriptions; the book was not opened. [[brighenti-2010-crowds-packs]] disputes that reading of Canetti.

## Rival explanations
- Shared identity. People enjoy closeness with those they see as "us". This fits the Novelli result better than a universal reversal. The ledger grades [[crowds-follow-shared-identity-and-norms]] `contested`.
- Selection, not influence. People who like dense crowds choose to attend and move to the centre. The crowd did not change them.
- Independent people responding to the same signal. A goal, a police charge or a stage cue makes thousands act alike at once. No crowd emotion is needed.
- Ritual synchrony. Bonding comes from moving and feeling in time together. The ledger grades [[collective-effervescence-bonds-ritual-crowds]] `contested`.

## Real example
A demonstration march surveyed in [[novelli-2013-crowdedness-identification]]. Among 112 marchers, those who identified more strongly with the crowd placed themselves in its central, densest part and reported more positive emotion. Positive emotion rose over the course of the march. This looks like Canetti's reversal of the fear of touch, but it went with identification and was not shown to be a property of density alone.

## How to use it
- Marketing and events: Canetti's words are useful prompts for design. Density pleases an audience that feels like one group, so build the shared identity first. See [[festival-crowds]].
- Safety: never use felt enjoyment as a measure of safe density. Monitor flow. See [[crowd-density-and-flow]] and [[crowd-crush]].
- Trading: the idea that an open crowd must keep growing or collapse is a metaphor for a market that needs new buyers. It is not evidence about any market. For mechanisms see [[feedback-loops]] and [[critical-mass]].
- Sales: no tested use.

## How it fails or backfires
- A type label feels like an explanation and stops the search for a mechanism.
- "Baiting crowd" or "flight crowd" assigns one motive to thousands of people and can justify heavy policing.
- Assuming density brings relief leads planners to tolerate dangerous crowding.

## Diagnostic questions
1. Do the people here see each other as one group, or only share a space?
2. Is closeness reported as pleasant by everyone, or only by those who identify?
3. Is the gathering bounded, and by what?
4. What observable feature, not what mood, would place this event in a type?
5. What is the density and the state of flow, measured apart from how people feel?
6. Would two observers assign the same type?
