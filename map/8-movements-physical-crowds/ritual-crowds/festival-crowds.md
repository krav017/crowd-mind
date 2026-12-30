---
id: festival-crowds
type: model-card
title: Festival crowds
branch: 8
grade: contested
sources: [durkheim-1912-elementary-forms, neville-2011-experience-collective-participation, yudkin-2022-transformative-mass-gatherings, pizarro-2022-collective-effervescence-meta, paez-2015-perceived-emotional-synchrony, atwood-2022-expectancy-synchrony, drury-2015-averting-disaster-music-event, helbing-2012-love-parade, liebst-2019-sources-effervescence, rennung-2016-synchrony-prosociality-meta, hopkins-2015-explaining-effervescence, novelli-2013-crowdedness-identification, tewari-2012-mass-gatherings-wellbeing, sieben-2023-love-parade-eyewitnesses, ma-2013-crowd-quakes, gu-2025-collective-oscillations]
related: [collective-effervescence, collective-euphoria, shared-fate, social-identity-model-of-crowds, emotional-contagion-mimicry, collective-resilience, crowd-crush, crowd-density-and-flow, crowd-safety-engineering, panic-myth, sport-crowds, pilgrimage-crowds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence, interview and questionnaire study: sample sizes added, and the festival link of shared identity to the experience limited to the path through closeness, with total effects not significant; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "evidence bullet against the Neville note, Method and Key findings: 23; 9 and 14 with one overlap; 98; indirect paths only, total effects not significant: match. Card claim is worded as report, not cause, and stands", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f read in full. Stale line cured. Compared with the rennung-2016 note (verified): attitudes g = 0.31 blinded against 0.60 unblinded, behaviour 0.07 (-0.19 to 0.33, nine experiments) against 0.63; the card now agrees with collective-effervescence. The flat generosity result matches the yudkin-2022 note. Grade contested kept, capped by collective-effervescence-bonds-ritual-crowds. wording_check --offline --cross: 0 prose hits. Advisory: 4 of the 15 blinded experiments come from two authors of atwood-2022, said on collective-effervescence and not here.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [liebst-2019-sources-effervescence, rennung-2016-synchrony-prosociality-meta, hopkins-2015-explaining-effervescence, novelli-2013-crowdedness-identification, tewari-2012-mass-gatherings-wellbeing, sieben-2023-love-parade-eyewitnesses, ma-2013-crowd-quakes, gu-2025-collective-oscillations], thin_lines_changed: 1, r2_sign58: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "the synchrony meta-analysis now carries its blinded results: attitudes smaller but above zero, behaviour not distinguishable from zero; the same limit set beside the flat generosity result; now agrees with collective-effervescence; grade untouched"}}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: two body sentences changed. (1) Evidence, Drury bullet; listed in work/fix-theorist-4-handoffs.md as a departure from the triage text: compared with the Method and Key findings of the drury-2015-averting-disaster-music-event note (verified): survey of 48, 20 interviews, people who identified with the crowd felt safer, both directly and through two expectations (help from others, trust in others). The card says part of the link ran through those expectations, which keeps the direct path the triage wording dropped. (2) Real example, the video sentence: compared with the Key findings of the helbing-2012-love-parade note (verified true): one fall causing the next until people lay on top of each other, traced by the authors to crowd turbulence. Counts and attribution unchanged. Ledger label matches (crowd-crushes-come-from-density-not-panic, contested). wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  transformative experience: A self-reported sense of having been deeply changed by an event.
  moral regard: The range of people a person feels moral concern for.
  perceived emotional synchrony: The felt sense of sharing one emotion with everyone present.
  expectancy effect: A result produced by what participants or experimenters expect, not by the treatment.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; all are verified: true and the three new ones passed review today. Re-fetched the abstracts of Yudkin 2022, Neville and Reicher 2011, Drury 2015, Pizarro 2022 and Helbing 2012: 1,217, 1,866 and 710; 5 years; N = 48 and 20 interviews; 50 studies and 182,738 participants; 24 July 2010 and the domino effect all match."
    - "Grade contested stands. The festival-specific evidence is correlational, self-selected and self-reported, the one behaviour-like measure was flat, and the ledger claim collective-effervescence-bonds-ritual-crowds is contested. Durkheim is framed as history."
    - "No retraction flags on OpenAlex. Counter-evidence fair. Four rival explanations, ten sections, usable diagnostic questions. Marketing guidance requires real testimonials. No text close to source wording."
  fixes:
    - "Real example: removed 'free electronic', the tunnel and ramp, and 'density rose'; none is in the Helbing note or abstract. Replaced with the video finding the abstract states."
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): festival-crowds, 2 rows (reword)'
  opened:
  - 'Notes drury-2015-averting-disaster-music-event (Method; Key findings: the link ran directly and through two expectations) and helbing-2012-love-parade (Method; Key findings; verified true, note status draft) read.'
  changes:
  - 'Evidence, Drury bullet: the result sentence reworded in my own words. Real example: the video sentence reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
## Claim
People at music and arts festivals who sense a shared identity with the crowd report closeness to strangers, intense positive emotion and a wider circle of concern, but cause, duration and behavioural change are not established.

## Mechanism
1. People choose to attend an event built around music or art. They arrive expecting a good time.
2. On site they see others who share the taste and the purpose. A shared identity becomes visible.
3. That perception changes how strangers treat each other: more ease, more help, less guardedness.
4. Shared attention, music and movement produce a felt unison of emotion. See [[collective-effervescence]].
5. The experience intensifies over the days on site.
6. Some people leave feeling changed and report wider moral concern.
7. The same identification makes density feel safe. Felt safety and physical safety can part. See [[crowd-density-and-flow]].

## Boundary conditions
- Requires identification with the crowd. Outsiders can find the same noise and density unpleasant.
- Stronger at multi-day events with long time on site.
- Shown for self-reported feelings and attitudes, not for giving.
- Stops applying when density in a confined space passes safe limits. Physics takes over.
- Online co-viewing is not covered. See [[parasocial-crowds-synchronize-like-physical-ones]], graded hypothesis.

## Evidence
- [[durkheim-1912-elementary-forms]] is the origin of the idea that assembly creates emotional energy. It is history, not evidence.
- [[neville-2011-experience-collective-participation]]: interviews with 23 football fans on match days and with student demonstrators (9 on site, 14 in later groups, one person in both), then 98 questionnaires at a music festival. In the interviews, shared identity went with closer relations among strangers and a more intense positive experience. In the festival questionnaire it was linked to positive feeling and to intensity only through that closeness; the total effects were not significant. Related authors later found the same path in a survey at a Hindu pilgrimage [[hopkins-2015-explaining-effervescence]].
- [[liebst-2019-sources-effervescence]]: visitors to one large music festival, by a sociologist outside both the identity group and the effervescence group. Reported effervescence was clustered by place on the site, and its clearest correlate was simply being among a crowd. That points to the crowd's physical presence as a source, beside or instead of shared identity. The abstract does not set the two against each other. Excited people may also seek out the dense spots.
- [[yudkin-2022-transformative-mass-gatherings]]: field surveys at secular multi-day gatherings in the United States and United Kingdom over 5 years. Samples were 1,217 during events, 1,866 within four weeks after and 710 at six months. Transformative experiences were common and rose with time on site. Moral regard widened day by day.
- [[pizarro-2022-collective-effervescence-meta]]: meta-analysis of 50 studies with 182,738 participants across many kinds of gathering. Effervescence goes with group identity, positive emotion and well-being. The pooled figures are correlations between self-reports.
- [[paez-2015-perceived-emotional-synchrony]]: four studies of marches and demonstrations. Felt synchrony carried the gains in identity and positive affect. Its authors also wrote much of the 2022 meta-analysis, so the two are not independent.
- [[rennung-2016-synchrony-prosociality-meta]]: 60 experiments, nearly all in laboratories with pairs or small groups. People who moved in time reported warmer feelings toward each other. With blinded experimenters that gain halved but stayed above zero (g = 0.31, against 0.60 unblinded). The gain in helpful behaviour did not hold: g = 0.07 in nine blinded experiments, 95% interval -0.19 to 0.33, against 0.63 unblinded. This is the nearest causal evidence for step 4. It covers feeling closer, not acting more kindly, and it is not about festivals.
- [[drury-2015-averting-disaster-music-event]]: a survey of 48 attendees and 20 interviews at one overcrowded music event. Attendees who identified more with the crowd felt safer; part of that link ran through expecting help from others and trusting them. In another paper from this team, 48 people recalled a free beach music event more than eight years later. Stronger identification went with feeling less crowded, and through that with more positive emotion [[novelli-2013-crowdedness-identification]]. It is not confirmed whether the two groups of 48 are the same people. The papers count once.
- The ledger grades [[collective-effervescence-bonds-ritual-crowds]] as contested. This card cannot grade higher.

## Best counter-evidence
- In [[yudkin-2022-transformative-mass-gatherings]] generosity was high at every site but did not rise with time on site. The one behaviour-like measure stayed flat. The laboratory record points the same way: with blinded experimenters, moving in time raised warm feelings, while no gain in helpful acts could be shown [[rennung-2016-synchrony-prosociality-meta]].
- No study of a music or arts festival in the library has a stay-at-home comparison group (searched: library notes for festival, concert and music event, 2026-12-27). The nearest is religious. At a month-long Hindu festival, well-being rose among 416 pilgrims relative to 127 people who did not go [[tewari-2012-mass-gatherings-wellbeing]]. Attendance was self-selected there too.
- [[atwood-2022-expectancy-synchrony]] shows that people expect synchrony to bond them without doing any. Most synchrony experiments lack controls for experimenter bias, and several repeats that added such controls did not find the effect.
- [[helbing-2012-love-parade]] documents a festival where crowd turbulence killed people. Goodwill in the crowd does not protect against density: in 136 police witness statements from that day, helping was the behaviour named most often, and 21 people died [[sieben-2023-love-parade-eyewitnesses]].

## Rival explanations
- Selection, not influence. Open, sociable people buy the ticket. Their warmth on site may be what they brought.
- Independent people responding to the same signal. Everyone hears the same music at the same moment. Matching emotion does not need a shared identity or contagion. Compare [[emotional-contagion-mimicry]].
- Expectancy and demand. People report the transformation that the event's reputation promised.
- Substances and time away from work. Each can lift mood without any crowd process.

## Real example
The Love Parade in Duisburg on 24 July 2010 was a music festival. On the video recordings people trip and fall onto one another in a chain reaction, which the authors trace to crowd turbulence. A second team measured the same footage and also found turbulent features [[ma-2013-crowd-quakes]]. A third calls the motion periodic, not turbulent, and saw the same kind of motion at the San Fermín festival with no disaster [[gu-2025-collective-oscillations]]. The dispute is about the label. All three describe a packed crowd that moves without anyone meaning it to. The analysis of videos and planning documents found a failure of the whole system of crowd management, with no bad intent in the crowd. The ledger grades [[crowd-crushes-come-from-density-not-panic]] as contested. See [[crowd-crush]].

## How to use it
- Marketing: the documented product is felt connection among people who share an identity. Design for a common theme and shared moments. Promise only what attendees report.
- Sales: testimonials must be real and typical.
- Safety: treat the crowd as a partner. Members expect to help each other. See [[collective-resilience]]. Still set limits by people per square metre, not by mood. See [[crowd-safety-engineering]].

## How it fails or backfires
- High identification makes dangerous density feel safe. Warnings from the crowd come late.
- An event sold as life-changing invites disappointment.
- After a disaster, organisers may blame crowd behaviour. See [[panic-myth]].

## Diagnostic questions
- Do attendees describe the crowd as "us", and what defines the "us"?
- Is the reported change a feeling, an attitude or a recorded behaviour?
- Who is the comparison group, and did people choose to attend?
- What did attendees expect before they arrived?
- What is the density at the tightest point, and who is measuring it?
