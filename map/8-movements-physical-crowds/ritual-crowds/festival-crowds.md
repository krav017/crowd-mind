---
id: festival-crowds
type: model-card
title: Festival crowds
branch: 8
grade: contested
sources: [durkheim-1912-elementary-forms, neville-2011-experience-collective-participation, yudkin-2022-transformative-mass-gatherings, pizarro-2022-collective-effervescence-meta, paez-2015-perceived-emotional-synchrony, atwood-2022-expectancy-synchrony, drury-2015-averting-disaster-music-event, helbing-2012-love-parade]
related: [collective-effervescence, collective-euphoria, shared-fate, social-identity-model-of-crowds, emotional-contagion-mimicry, collective-resilience, crowd-crush, crowd-density-and-flow, crowd-safety-engineering, panic-myth, sport-crowds, pilgrimage-crowds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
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
- [[neville-2011-experience-collective-participation]]: interviews with football fans and student demonstrators, then a questionnaire at a music festival. Shared identity went with closer relations among strangers and a more intense positive experience. Sample sizes were not read.
- [[yudkin-2022-transformative-mass-gatherings]]: field surveys at secular multi-day gatherings in the United States and United Kingdom over 5 years. Samples were 1,217 during events, 1,866 within four weeks after and 710 at six months. Transformative experiences were common and rose with time on site. Moral regard widened day by day.
- [[pizarro-2022-collective-effervescence-meta]]: meta-analysis of 50 studies with 182,738 participants across many kinds of gathering. Effervescence goes with group identity, positive emotion and well-being. The pooled figures are correlations between self-reports.
- [[paez-2015-perceived-emotional-synchrony]]: four studies of marches and demonstrations. Felt synchrony carried the gains in identity and positive affect.
- [[drury-2015-averting-disaster-music-event]]: a survey of 48 attendees and 20 interviews at one overcrowded music event. Attendees who identified more with the crowd felt safer; part of that link ran through expecting help from others and trusting them.
- The ledger grades [[collective-effervescence-bonds-ritual-crowds]] as contested. This card cannot grade higher.

## Best counter-evidence
- In [[yudkin-2022-transformative-mass-gatherings]] generosity was high at every site but did not rise with time on site. The one behaviour-like measure stayed flat.
- No festival study read here has a stay-at-home comparison group. Attendance is self-selected.
- [[atwood-2022-expectancy-synchrony]] shows that people expect synchrony to bond them without doing any. Most synchrony experiments lack controls for experimenter bias.
- [[helbing-2012-love-parade]] documents a festival where crowd turbulence killed people. Goodwill in the crowd does not protect against density.

## Rival explanations
- Selection, not influence. Open, sociable people buy the ticket. Their warmth on site may be what they brought.
- Independent people responding to the same signal. Everyone hears the same music at the same moment. Matching emotion does not need a shared identity or contagion. Compare [[emotional-contagion-mimicry]].
- Expectancy and demand. People report the transformation that the event's reputation promised.
- Substances and time away from work. Each can lift mood without any crowd process.

## Real example
The Love Parade in Duisburg on 24 July 2010 was a music festival. On the video recordings people trip and fall onto one another in a chain reaction, which the authors trace to crowd turbulence. The analysis of videos and planning documents found a failure of the whole system of crowd management, with no bad intent in the crowd. The ledger grades [[crowd-crushes-come-from-density-not-panic]] as contested. See [[crowd-crush]].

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
