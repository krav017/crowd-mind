---
id: hypothesis-staff-guidance-cuts-delay
type: note
title: "Hypothesis: live staff guidance shortens evacuation delay compared with an alarm alone"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
review:
  verdict: fail
  date: 2026-12-13
  reasons:
    - "A direct test already exists and the file does not mention it. Proulx and Sime 1991 (doi 10.3801/iafss.fss.3-843; abstract read on the IAFSS page, publications.iafss.org/publications/fss/3/843, 2026-12-13) ran five evacuations of one metro station with different messages: alarm only; alarm with two staff; alarm with minimal non-directive announcements; alarm with two staff and directive announcements; alarm with improved directive announcements. It measured time to start moving and time to clear. The abstract reports that the two runs with directive announcements were fast and safe. It does not report the alarm-plus-staff run among them."
    - "That result bears on the core contrast. The active ingredient may be directive information, not staff on the floor. The file treats 'any human voice' as an optional third arm. Re-scope the hypothesis so that staff guidance is compared with a directive announcement as well as with an alarm alone, or state why staff should add to directive announcements, and make the third arm required."
    - "The prior test cannot be cited until the librarian adds a source note. Request filed. The forty unannounced experiments in Forssberg and colleagues 2019 (doi 10.1007/s10694-019-00881-1, abstract read on OpenAlex) give pre-movement times under different alarm systems and may supply baseline values for the power calculation; also needs a note."
    - "The test needs a power statement: 40 clusters across 8 buildings, with the smallest start-time difference of interest fixed in advance, so that a null is informative."
  fixed_in_place:
    - "The WTC bullet was offered as support. The announcement survivors named as an obstacle told people to return to their offices. That shows building messages can delay people when wrong. Now stated as cutting both ways."
    - "source-credibility card logic: the card says nothing about staff. Reworded as the card's general claim plus a stated guess."
    - "collective-resilience card logic: reworded to what the card says (shared threat, coordination without leaders, a call for full and fast information)."
  checked:
    - "van-der-wal-2021 abstract re-fetched at OpenAlex: staff guidance most effective for faster responses; alarms with more delayed responses than other strategies; 126 videos. Matches. Full-text counts (107 incidents, 35% delayed response) trace to the note. averill-2005 and drury-2020 notes opened; statements match."
    - "Search, OpenAlex, 2026-12-13: evacuation drill staff guidance pre-movement time; unannounced evacuation drill randomized communication; voice alarm versus bell pre-movement time; staff instructions start time field experiment; warden pre-evacuation time. Found the 1991 field test above, a 2025 virtual-reality study of fire wardens and exit choice (doi 10.1007/s10694-025-01746-6, exit choice only, not start time) and no randomised multi-building test."
---

Part of [[frontier-crowd-safety-and-dynamics]].

## Hypothesis

In unannounced evacuation drills, occupants who get an alarm plus spoken guidance from staff start moving sooner than occupants of the same building who get the alarm alone.

## Why it is plausible

- In 126 public videos of 107 real evacuations, staff guiding people to exits went with the fastest response, and alarms alone went with more delay than other communication types. Delayed response appeared in 35% of videos ([[van-der-wal-2021-incident-videos]]). These are associations in a convenience sample.
- In the World Trade Center, delay was predicted by floor, by cues and by information seeking. Many survivors of the second tower named a building announcement as an obstacle; the main one told people to return to their offices ([[averill-2005-wtc-occupant-behavior]]). That cuts both ways: a message from the building can also delay people when it is wrong.
- A position paper argues that slow reaction kills more than over-reaction ([[drury-2020-covid-emergencies]]). It reports no new data.
- Card logic: [[panic-myth]] (contested) says people seek information first and that withheld information delays them. [[collective-resilience]] (contested) says a shared threat makes strangers coordinate without leaders, and asks for full, fast information. [[bystander-intervention]] (contested) describes waiting while others wait. [[source-credibility]] (contested) says a sender judged expert and trustworthy persuades somewhat more. This file guesses that staff are judged so in their own building; the card does not say it.

## What would count against it

- Start times do not differ between the two conditions.
- Guidance shortens delay only where staff are also physically blocking other options, which is direction of traffic, not information.
- Guidance raises running or crowding at exits enough to slow total clearance.

## Proposed test

- **Design:** preregistered cluster-randomised field experiment. The building floor or zone is the unit.
- **Sample:** 40 floors or zones across at least 8 office, campus or venue buildings that already run mandatory drills. Each is randomised to alarm only or alarm plus trained staff giving a short scripted instruction.
- **Data:** existing CCTV or door sensors, with drill consent handled by the building operator.
- **Measures:** time from alarm to first movement of the median occupant (primary); total clearance time; share of occupants running; density at exits.
- **Confirms:** a shorter median start time under staff guidance, with no rise in exit crowding.
- **Refutes:** no difference in start time, or a faster start offset by slower clearance.
- **Feasibility:** drills already happen. The cost is staff training and video coding. One year covers 40 units.

## Rival explanations

- **Independent people responding to the same signal.** In real incidents, staff appear where the threat is visible, and a visible threat by itself makes people move. The video association could be the threat, not the guidance.
- **Selection, not influence.** Buildings with trained staff also have rehearsed occupants and better signage. Randomising within buildings removes this.
- **Any human voice.** A live announcement over speakers may do as well as staff on the floor. A third arm would separate the two.
- **Drill artefact.** People in drills know there is no danger, so results may not transfer to real threats.

## Current grade

`hypothesis`. No ledger claim grades it. The neighbouring claim [[mass-panic-in-disasters-is-rare]] is `contested` and concerns conduct under threat, not the effect of communication type.
