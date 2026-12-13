---
id: hypothesis-oscillation-onset-warning
type: note
title: "Hypothesis: slow collective oscillation appears before injuries and gives usable warning"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Full check run. Every cited note, card and claim opened; grades match. Abstracts re-fetched at OpenAlex for gu-2025 and ma-2013: Gu proposes a protocol that could help anticipate the motion, untested; Ma calls crowd pressure a good indicator, judged after the event."
    - "Fixed in place: the Duisburg timeline was offered as support. In the gerlach-2021 note the wave peak (16:45 to 16:50) and the pile (16:45 to 16:49) overlap, which shows no lead. Now stated as such."
    - "Fixed in place: added that the Pamplona crowd itself oscillated with no incident, which is the false-alarm problem the hypothesis must beat. The file had excluded Pamplona without saying why."
    - "Fixed in place: the file said the ledger claim excludes warning use. It excludes a density threshold and calls the link to deaths inferred; it says nothing on warning use. Reworded."
    - "Fixed in place: 'several minutes' is not a test threshold. The test now requires the minimum useful lead to be fixed before any footage is analysed. Ma-2013 marked as retrospective."
    - "Direct-test search, OpenAlex, 2026-12-13: works citing gu-2025 with the terms early warning, detection, anticipate, real-time monitoring, comment and replication; general searches for crowd crush early warning oscillation video and crowd disaster precursor detection. No prospective or blind test of oscillation onset as a warning was found. Two leads have no note: a 2026 Itaewon simulation that found density and pressure warnings lose value inside the narrow corridor (doi 10.1016/j.dibe.2026.101052, abstract read), and a 2026 CCTV early-warning framework for religious events (doi 10.1016/j.ssci.2026.107438, no abstract could be opened). Now listed in the file."
    - "Falsifiable: the blind detection study can refute it by short leads or equal detection rates. No trading advice, no manipulation recipe, no close wording."
---

Part of [[frontier-crowd-safety-and-dynamics]].

## Hypothesis

In confined standing crowds at venues other than Pamplona, slow collective oscillation detectable on overhead video starts at least several minutes before the first fall or injury report, and it does not appear in crowds of the same venue that stay incident-free at lower density.

## Why it is plausible

- A festival crowd of more than 5,000 people swung in large orbits once dense enough, in four separate years, with no emergency. The same team saw the motion at the onset of the Duisburg disaster and proposes a way to anticipate it ([[gu-2025-collective-oscillations]]).
- An earlier team, on Duisburg footage, judged after the event that a crowd-pressure measure built from velocity and density was a good indicator of disaster ([[ma-2013-crowd-quakes]]).
- In Duisburg, wave motion on the ramp peaked between 16:45 and 16:50, and the pile of fallen people formed between 16:45 and 16:49 ([[gerlach-2021-loveparade-ursachen]]). These windows overlap, so the record shows no lead at the peak. When the waves first began is not in the note.
- Card logic: [[crowd-crush]] (contested) puts involuntary motion before the fall. [[crowd-density-and-flow]] (contested) describes the state changes. [[crowd-safety-engineering]] (contested) asks for live monitoring but cites no tested signal.

## What would count against it

- Oscillation and the first fall start within the same minute. The signal is then real but useless.
- Oscillation shows up often in crowds that end without incident. False alarms would make it unusable.
- Injuries occur in dense crowds with no measurable oscillation beforehand.
- The first known case already cuts against it: the Pamplona crowd oscillated in four years with no incident ([[gu-2025-collective-oscillations]]). Pamplona is excluded from the hypothesis because it is the source of the detector, not because it fits.
- A 2026 simulation of the Itaewon corridor found that density and pressure warnings lose value inside the narrow section, where about three-quarters of corridor cells are already dangerous at incident loading ([[kim-2026-itaewon-early-warning-index]], section Key findings). It is an after-the-fact simulation of one event and did not test oscillation onset. If oscillation behaves the same way, warning must come from the approaches, not the bottleneck.

## Proposed test

- **Design:** preregistered retrospective detection study, with analysts blind to the outcome and to the incident time.
- **Data:** archived overhead or CCTV footage from organised events, obtained from venue operators and public archives. Target 30 recordings: 10 with a logged crush injury or show-stop for crowd distress, 20 dense but incident-free, matched on venue type.
- **Measure:** a fixed, preregistered velocity-spectrum detector applied to every recording. Outcomes: detection or not, time from onset to first logged injury, and estimated density at onset.
- **Confirms:** onset detected in most incident recordings with a median lead at or above the preregistered minimum, and in few of the incident-free recordings.
- **Refutes:** a median lead below that minimum, or detection rates that do not differ between the two sets. The minimum useful lead, in minutes, and the detection-rate gap must be fixed before any footage is analysed. 'Several minutes' is not a threshold.
- **Feasibility:** analysis is cheap once footage is in hand. Access to footage under legal hold is the constraint. One year is realistic for 30 recordings.

## Searched for a direct test

OpenAlex, 2026-12-13: works citing [[gu-2025-collective-oscillations]] with the terms early warning, detection, anticipate, real-time monitoring, comment and replication; general searches for crowd crush early warning from oscillation on video, and for crowd disaster precursor detection. No prospective or blind test of oscillation onset as a warning was found. One 2026 CCTV early-warning framework for religious events exists (doi 10.1016/j.ssci.2026.107438); no abstract could be opened, so whether it tests this signal is unknown.

## Rival explanations

- **Independent people responding to the same signal.** A stage event, a surge of arrivals or a slope makes many people shift at once. The swing is then a shared reaction, not self-organised mechanics.
- **Selection, not influence.** Footage survives and is released mostly for disasters and for famous festivals. A detector tuned on those may fail on ordinary crowds.
- **Density alone.** Oscillation adds nothing once density is known; a head count per square metre would warn as early.

## Current grade

`hypothesis`. The ledger claim [[dense-crowds-move-collectively-without-intent]] is `solid` for the existence of the motion only. It states that no density threshold is part of the claim and that the link from the motion to deaths is inferred, not measured. It does not address warning use. [[crowd-crushes-come-from-density-not-panic]] is `contested`.
