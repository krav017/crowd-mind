---
id: forssberg-2019-pre-movement-time
type: source-note
title: "The Variation of Pre-movement Time in Building Evacuation"
authors: ["Forssberg, Martin", "Kjellström, Jesper", "Frantzich, Håkan", "Mossberg, Axel", "Nilsson, Daniel"]
year: 2019
venue: "Fire Technology, 55(6), 2491-2513"
doi_or_url: 10.1007/s10694-019-00881-1
verified: true
verified_via: https://api.openalex.org/works/doi:10.1007/s10694-019-00881-1
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: dataset
independence_group:
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-13
---
## Thesis
The delay before people start to leave a building after an alarm is often the largest part of evacuation time. It is not one number: it follows a skewed distribution, with most people reacting within a short window and a long tail of people who linger.

## Method
Re-analysis of video from forty earlier unannounced evacuation drills in six kinds of premises: offices, cinemas, restaurants, department stores, night clubs and a university (Table 3 of the full text lists the source drills). For each visible person the authors coded recognition time (alarm to first sign of understanding), response time (preparing to leave) and total pre-movement time, then fitted statistical distributions. Alarm types were bells, sirens and voice alarms; in two drills night-club staff either assisted or did not. Record and abstract read on OpenAlex; Crossref record at https://api.crossref.org/works/10.1007/s10694-019-00881-1 has no abstract. Full text read in the open PDF at https://link.springer.com/content/pdf/10.1007/s10694-019-00881-1.pdf.

## Key findings
From the abstract: 2,486 pre-movement times in total; cinema data are the most reliable (1,954 data points from 30 drills); most occupancies fit a lognormal or loglogistic curve with a fast rise and a slow tail.

From Table 6 of the full text (mean total pre-movement time, seconds):
- Cinema: voice alarm 44.0 (891 people), bell 32.5 (880), siren 30.0 (89).
- Department store 35.9 (229); restaurant or café 52.5 (27); office 64.4 (45); school 74.9 (72).
- Night club with active staff 46.6 (62) versus passive staff 65.4 (84). These are one drill each, and alarm type also differed (voice versus siren).

From the discussion: people watched others and sometimes sat back down when no one else moved; restaurant guests were slow to leave food they had paid for.

## Replication and critique
- No retraction flag on OpenAlex. An OpenAlex search of citing works for comment, reply, replication, critique and failed (2026-12-13) found none.
- Limits stated by the authors: data points are not independent (people move in groups), some people left the camera view, outliers were kept, and coding the boundary between recognition and response was a judgement.
- Voice alarms were not faster than bells in the cinema data, which cuts against a simple "voice beats bell" reading. Alarm type was not randomised across drills.
- Complements [[proulx-1991-underground-evacuation-messages]] and [[kuligowski-2011-wtc-pre-evacuation]].

## What it changes in the map
Supplies base rates for evacuation delay by occupancy, as distributions with a long tail. The staff contrast is a single pair of drills and is confounded with alarm type, so it is a lead, not a test.

## Cards that depend on it
Evacuation and pre-movement delay. Panic myth. Social influence in emergencies. Frontier file hypothesis-staff-guidance-cuts-delay.
