---
id: collective-fear
type: model-card
title: Collective fear
branch: 3
grade: contested
sources: [slovic-1987-perception-of-risk, tannenbaum-2015-fear-appeals-meta, gigerenzer-2004-dread-risk, quarantelli-1954-panic, mawson-2005-mass-panic, drury-2018-emergency-identity, haghani-2019-panic-irrationality-herding, garcia-2019-collective-emotions-paris, dezecache-2021-mass-shooting, johnson-1987-who-concert, aguirre-2011-station-fire, fahy-2012-panic-fire, sheppard-2006-panic-prone-public, elinder-2012-maritime-disasters, frey-2010-titanic-lusitania, sjoberg-2006-meaning-of-affect, fletcher-2024-understanding-mass-panic, grimm-2013-european-disasters, van-der-wal-2021-incident-videos, bartolucci-2021-costa-concordia, efendic-2022-affect-heuristic-replication, dezecache-2015-contagion-limits, oconnell-2021-pandemic-panic-buying-uk, proulx-1991-underground-evacuation-messages, averill-2005-wtc-occupant-behavior]
related: [panic-myth, collective-resilience, shared-fate, affect-heuristic, emotional-contagion-appraisal, digital-emotion-contagion, crowd-crush, forced-selling, liquidity-cascades, inoculation-theory]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence and Best counter-evidence, fear appeals: the pooled effect on behaviour alone added with its interval and spread, and set against the critique; the underground drills: what the paper says about forewarning stated; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "fear-appeal lines against the Tannenbaum note: d = 0.29 composite, behaviour 0.27 (0.13 to 0.42), I-squared 92%, self-reports included, the Kok critique on design; drill lines against the Proulx note: match", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 against the notes: proulx-1991 (over eight minutes with the bell; 60 to 90 seconds with a directed announcement), averill-2005, grimm-2013, van-der-wal-2021 (48% and 35% of 126 videos), bartolucci-2021, efendic-2022, dezecache-2015, oconnell-2021. The untrue line on withheld information is cured. Replication and critique sections, carryback at score 3 and the four linked ledger claims read; grades beside links hold. Fixed in place: the time and closing-exit line in Boundary conditions was flat while step 6 and the maritime bullet show split evidence; now hedged. wording_check --offline --cross: 0 prose hits.", verdict: minor}
carryback_p8: {date: 2026-12-26, added: [johnson-1987-who-concert, aguirre-2011-station-fire, fahy-2012-panic-fire, sheppard-2006-panic-prone-public, elinder-2012-maritime-disasters, frey-2010-titanic-lusitania, sjoberg-2006-meaning-of-affect, fletcher-2024-understanding-mass-panic], thin_lines_changed: 1, r2_sign34: {date: 2026-12-27, added: [grimm-2013-european-disasters, van-der-wal-2021-incident-videos, bartolucci-2021-costa-concordia, efendic-2022-affect-heuristic-replication, dezecache-2015-contagion-limits, oconnell-2021-pandemic-panic-buying-uk, proulx-1991-underground-evacuation-messages, averill-2005-wtc-occupant-behavior], thin_lines_changed: 1, changed: "the line that no source measures the delay from withheld information was untrue; the drill study does"}}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one sentence added to Mechanism step 6 and one source added. Compared with the Method and Key findings of the dezecache-2021-mass-shooting note (verified) and with the abstract re-fetched at OpenAlex (doi 10.1371/journal.pone.0260392, 200, not retracted): interviews with 32 survivors of one attack; supportive acts reported more where people could not get out and had minimal protection. The abstract lists a third factor, felt closeness to others, which the card leaves to the identity account beside it; the sentence says the constraints share the explanation, not that they replace it. Grade contested unchanged. Grade labels: no mislabelled link. wording_check --offline --cross --paths: one hit, a sample size with its event name in the Evidence section (triage class fact-string), not on the changed line.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands; the related ledger claims are contested or dead and the one meta-analysis covers single messages to individuals."
    - "Abstracts of Tannenbaum 2015, Slovic 1987, Gigerenzer 2004, Su 2009, Gaissmaier 2012 and Garcia 2019 re-fetched on OpenAlex; numbers match."
    - "Fix: the Slovic abstract does not mention dread or rare catastrophic hazards; that sentence now cites the Gigerenzer abstract and is softened."
    - "Fix: added the Kok et al. 2018 critique of fear appeals to the counter-evidence, as recorded in the Tannenbaum note."
    - "Fix: the day of the Paris attacks is not in the source abstract; removed. Two uncited sentences softened."
glossary:
  dread risk: A rare hazard with very large consequences that people fear beyond its statistical toll.
  fear appeal: A message that tries to change behaviour by raising fear of a threat.
  efficacy statement: The part of a warning that tells people what they can do and that it will work.
  panic flight: Fearful flight with loss of self-control that ignores other people.
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T1: X0123 (optional)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1371/journal.pone.0260392 (200): Dezecache abstract.'
  changes:
  - 'Mechanism step 6: one sentence added. Physical constraints share the explanation with shared identity (32 survivor interviews, one attack).'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - dezecache-2021-mass-shooting
---
## Claim
When many people fear the same threat, the usual results are avoidance, protective action and seeking out familiar others, not wild flight, and the size of the fear follows how the hazard is perceived, not its death toll.

## Mechanism
1. A threat becomes known to many people at once, by direct experience or by media.
2. Each person sizes it up by its qualities, not by expert counts of deaths. [[slovic-1987-perception-of-risk]] Rare hazards with very large consequences, called dread risks, are said to draw strong fear. [[gigerenzer-2004-dread-risk]]
3. Fear pushes toward action. If a doable protective step is on offer, people tend to take it. [[tannenbaum-2015-fear-appeals-meta]]
4. If no step is offered, people avoid the feared thing. The substitute can carry its own risk. [[gigerenzer-2004-dread-risk]]
5. In immediate danger, people move toward familiar persons and places and often help each other. [[mawson-2005-mass-panic]]
6. A threat that hits everyone can create a sense of common fate and a shared identity among strangers. [[drury-2018-emergency-identity]] Physical constraints share the explanation: in interviews with 32 survivors of one attack, supportive acts were reported more often where people could not get out and had little protection. [[dezecache-2021-mass-shooting]]
7. Panic flight needs three things together: a belief that escape routes are closing, a sense that the group is powerless, and a feeling of being alone. [[quarantelli-1954-panic]]

## Boundary conditions
- The fear-appeal evidence is about single messages shown to individuals in short experiments. It does not test fear passing between people or lasting for months.
- Cooperation is the reported norm in disasters, but very short time and closing exits may raise competitive behaviour. The evidence on both is split; see Best counter-evidence and [[panic-myth]].
- The word panic has no agreed definition, so any claim about its frequency is hard to test. [[haghani-2019-panic-irrationality-herding]]

## Evidence
- Meta-analysis of fear appeals: 127 articles, 248 independent samples, 27,372 participants. Average effect on a composite of attitudes, intentions and behaviour: d = 0.29. Behaviour alone: d = 0.27 (95% CI 0.13 to 0.42), with large differences between studies (I-squared 92%); behaviour here includes self-reports. Effects were larger with an efficacy statement, with high stated severity and susceptibility, and for one-time behaviours. The authors found no condition where fear appeals backfired. [[tannenbaum-2015-fear-appeals-meta]]
- Risk perception: a review of psychometric studies argues that public fear follows lay judgments of a hazard's character. No numbers verified. [[slovic-1987-perception-of-risk]]
- Disaster behaviour: field data on panic cases and two narrative reviews agree that mutual aid is common and flight is the exception. None gives a frequency. [[quarantelli-1954-panic]] [[mawson-2005-mass-panic]] [[drury-2018-emergency-identity]] Later work from other fields fits it. Interviews after the crush at a Who concert found people helping those near them, with most competition aimed at getting out of the press. [[johnson-1987-who-concert]] A census of everyone present at the Station nightclub fire supports the view that people stay social under mortal threat, at a cost: the number of intimate ties in a group helped predict its casualties. [[aguirre-2011-station-fire]] A fire-safety review of incident data calls panic very rare in fires. [[fahy-2012-panic-fire]] A review of five terrorist incidents reads the public response as skipped journeys and protective steps, not panic; it is a viewpoint with hand-picked cases. [[sheppard-2006-panic-prone-public]] Interviews with survivors of five kinds of disaster in seven countries found adaptive, unselfish responses most often. [[grimm-2013-european-disasters]] Coded video of 107 real evacuations is less tidy: someone ran in 48% of the 126 videos, and most people in view were slow to leave in 35%. These are counts per video, not rates of flight. [[van-der-wal-2021-incident-videos]]
- Online, after the Paris attacks of November 2015: posts by 62,114 Twitter users showed a shared negative response, and solidarity words stayed higher for months. [[garcia-2019-collective-emotions-paris]]

Grade: contested. The one meta-analysis covers individual exposure to messages, not fear shared in a crowd. The disaster sources are case studies, interviews, coded video, one small field experiment and narrative reviews. Related ledger claims: [[mass-panic-in-disasters-is-rare]] (contested), [[crowd-crushes-come-from-density-not-panic]] (contested), [[emotional-contagion-through-feeds]] (contested) and [[war-of-the-worlds-mass-panic]] (dead).

## Best counter-evidence
- The best-known case of fear causing mass harm is disputed. One analysis of United States road data suggested that deaths rose in the 3 months after 11 September 2001 as people drove instead of flying. The source note records a later re-analysis that found no significant national rise, and a reply from the original author. The size and cause remain open. [[gigerenzer-2004-dread-risk]]
- The fear-appeal result is disputed. A published critique, recorded in the source note, argues that threat helps only when people feel able to act, that people low in efficacy react defensively, and that sound tests with behaviour as the outcome do not support fear appeals. That contradicts the no-backfire conclusion. The pooled figure for behaviour alone does not settle it, because the critique is about how the pooled studies were designed. [[tannenbaum-2015-fear-appeals-meta]]
- A systematic review found that panic, irrationality and herding are used without agreed definitions. That weakens the panic assumption in crowd models. It equally weakens the statement that panic is rare. [[haghani-2019-panic-irrationality-herding]]
- Large maritime datasets limit the cooperation story. Across 18 disasters and more than 15,000 people, crew survived at a higher rate than passengers and women at a lower rate than men. [[elinder-2012-maritime-disasters]] On the Lusitania, which sank in 18 minutes, survival fitted selfish behaviour; on the Titanic, which took 2 hours 40 minutes, it followed social norms and class. [[frey-2010-titanic-lusitania]] Both count survivors; neither observed conduct on deck. On a modern wreck, the Costa Concordia, 49 passenger statements describe mutual help, with competition only close to the lifeboats. [[bartolucci-2021-costa-concordia]] The 18-ship study found no link between how long a sinking took and how well the norm held, so the two-ship time-pressure reading is not confirmed on the wider sample.
- The emotion reading of step 2 is disputed. A critical essay argues that the judged severity of consequences, not felt emotion, drives perceived risk, and that the dread factor should not be read as pure emotion. One author's position, no new data. [[sjoberg-2006-meaning-of-affect]] An independent team later repeated the main affect experiment in two studies. The link between judged risk and judged benefit held, apart from one cell, and could depend on mood. Emotion was not measured directly, so the objection stands. [[efendic-2022-affect-heuristic-replication]]
- An opposing model holds that panics over pathogens, bank failures and supplies start when individuals cross a threshold and then spread by imitation. It is built from cases chosen because they were called panics, with no case count and no test. [[fletcher-2024-understanding-mass-panic]] Its contagion premise is itself disputed, in an opinion paper without new data. [[dezecache-2015-contagion-limits]] On supplies, purchases scanned at home by 17,093 British households show that the March 2020 surge came mainly from more households buying, not from a few buying huge amounts; the study does not test what set it off. [[oconnell-2021-pandemic-panic-buying-uk]]

## Rival explanations
- Independent people responding to the same signal. After an attack, each person hears the same news and adjusts alone. A joint fall in air travel or a joint spike in fearful posts needs no transfer of fear between people.
- Selection, not influence. People who post after a shock differ from those who stay silent. Survivors who give interviews differ from those who do not.
- Attachment against identity. Cooperation may come from prior bonds, or from a new bond among strangers. Both predict helping. See [[collective-resilience]] and [[shared-fate]].

## Real example
The Paris attacks of November 2015. A study followed 62,114 Twitter users before and after. A shared negative emotional response appeared at once. Words linked to solidarity then rose and stayed raised for months, most among users who had joined the first wave strongly. The public record is one of shared distress followed by cohesion, not disorder. The measure is words, not feelings. [[garcia-2019-collective-emotions-paris]]

## How to use it
- Public messaging: state the threat plainly and pair it with one action people can take now. The pooled evidence says efficacy statements raise the effect.
- Marketing and sales: a real risk plus a real remedy is legitimate. Invented threats and false scarcity are out of scope.
- Trading: fear shows up as avoidance and a move toward the familiar, which may map onto flight to cash and to well-known assets; no source here tests that mapping. Forced mechanics often explain a sell-off better than mood. See [[forced-selling]] and [[liquidity-cascades]]. This is a description, not a signal.

## How it fails or backfires
- Fear without a doable action leaves avoidance as the only response.
- Withholding information to "prevent panic" delays protective action. In drills at one underground station, waiting crowds stood for more than eight minutes when only a bell rang. When an announcement named the fire and said what to do, they moved within 60 to 90 seconds, with no rush. One station, one run per condition, no statistical test, and the paper does not say whether station users were warned beforehand. [[proulx-1991-underground-evacuation-messages]] In the second tower of the World Trade Center, an announcement sending people back to their offices slowed some of them. [[averill-2005-wtc-occupant-behavior]]

## Diagnostic questions
1. What qualities of the hazard are driving the reaction: rarity, scale, novelty?
2. Do people have a clear, doable protective step?
3. Is the behaviour avoidance, helping, delay or flight? Name it without the word panic.
4. Are exits or options seen as closing, and are people alone or with familiar others?
5. Did everyone receive the same news at the same time?
6. Is there a mechanical cause, such as rules or margin calls, that needs no fear?
