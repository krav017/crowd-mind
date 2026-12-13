---
id: hypothesis-staff-guidance-cuts-delay
type: note
title: "Hypothesis: staff giving directive guidance in person shorten evacuation delay more than the same directive announcement"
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
  rewrite_notes:
    - "2026-12-13 theorist rewrite: re-scoped the hypothesis to staff versus the same directive content by announcement, so the active ingredient is separated from the messenger; made three arms required (alarm only, directive announcement, staff giving the same directive script) with equal script and onset in the two spoken arms; added the Proulx 1991 field test and its limits, and stated its drill-5 result as the main counter-evidence; added Forssberg 2019 baselines and said plainly that its note gives no variance, so the power statement is a formula plus a pilot to estimate between-zone spread; fixed the smallest difference of interest in advance; rewrote confirm and refute as exact complements; added a searched list."
---

Part of [[frontier-crowd-safety-and-dynamics]].

## Hypothesis

In unannounced evacuation drills, occupants who hear a directive script spoken in person by staff on their floor start moving sooner than occupants who hear the same script, at the same moment, over the public-address system, and they clear no more slowly. Both spoken arms are expected to start sooner than an alarm alone, but that contrast is a check, not the claim.

The claim is about the messenger, not the message. A field test already suggests that directive content beats a bare alarm. It leaves open whether a person on the floor adds anything once the content is the same.

## Direct test so far

One field test, five unannounced drills on real passengers in one underground station, one run per condition, no statistical test ([[proulx-1991-underground-evacuation-messages]]). Times from the first bell, minutes:seconds, for the moment half or more of a waiting crowd began to move:

- Bell only: 8:15 on the concourse, 9:00 at the foot of a blocked escalator. The crowds moved only when the fire brigade told them to.
- Bell plus two staff with a local PA: 2:15 and 3:00. Staff knew a drill was coming, which the authors say likely sped them up. Staff also sent platform passengers up to the concourse, the most dangerous area in the scenario.
- Bell plus a short, non-directive PA: 1:15 on the concourse, but 48 people waited 7:40 at the escalator, not knowing where to go.
- Bell plus staff plus a directive PA: 1:15 and 1:30; station clear at 6:45.
- Bell plus a directive PA that named the fire and its place, no staff: 1:30 and 1:00; station clear at 5:45, with two late family groups.

Conditions differed in more than one feature. The control-room PA in two drills began more than a minute after the bell by design, and fire officers on the escalators may have lowered the sense of threat.

## Strongest counter-evidence

- **The directive announcement without staff was as fast as staff plus announcement** ([[proulx-1991-underground-evacuation-messages]]). On this one run each, adding staff bought nothing once the content was directive. Staff without a directive control-room message were slower than either directive run. That points to content, not messenger, as the active ingredient.
- **Staff can be wrong.** The same study's staff directed people toward the danger. A person on the floor is persuasive whether right or wrong. The World Trade Center record makes the same point for announcements ([[averill-2005-wtc-occupant-behavior]]).
- **Voice alone is not enough.** In cinema drills, mean pre-movement time was 44.0 s under a voice alarm (891 people) against 32.5 s under a bell (880) ([[forssberg-2019-pre-movement-time]]). Alarm type was not randomised, so this is a lead. It means the announcement arm must carry directive content, or the contrast with staff is unfair to the announcement.

## Why it is plausible

- In 126 public videos of 107 real evacuations, staff guiding people to exits went with the fastest response, and alarms alone went with more delay than other communication types. Delayed response appeared in 35% of videos ([[van-der-wal-2021-incident-videos]]). These are associations in a convenience sample, and the videos do not separate staff from what staff said.
- In a night club, mean pre-movement time was 46.6 s with active staff (62 people) against 65.4 s with passive staff (84) ([[forssberg-2019-pre-movement-time]]). That is one drill each, and alarm type also differed (voice against siren), so it is a lead, not a test.
- In the same drills, people watched others and sometimes sat back down when no one else moved ([[forssberg-2019-pre-movement-time]]). A staff member who speaks to a group and then walks to the exit gives a moving example that a loudspeaker cannot. This is the proposed mechanism for a staff effect beyond content.
- A position paper argues that slow reaction kills more than over-reaction ([[drury-2020-covid-emergencies]]). It reports no new data.
- Card logic: [[panic-myth]] (contested) says people seek information first and that withheld information delays them. [[bystander-intervention]] (contested) describes waiting while others wait. [[collective-resilience]] (contested) says a shared threat makes strangers coordinate without leaders, and asks for full, fast information. [[source-credibility]] (contested) says a sender judged expert and trustworthy persuades somewhat more. This file guesses that staff in their own building are judged so; the card does not say it.

## What would count against it

- Start times do not differ between the staff arm and the announcement arm.
- Staff start people sooner but clearance is slower, through running, crowding at exits or wrong routes.
- A staff advantage appears only where staff also physically block other routes, which is traffic control, not guidance.

## Proposed test

- **Design:** preregistered cluster-randomised field experiment. The unit is a floor or fire compartment, called a zone. Buildings are blocks: each building contributes at least one zone to each arm.
- **Arms, all three required:**
  - A. Alarm only.
  - B. Alarm plus a recorded directive announcement over the zone's PA. The script names the incident, its place, and the exit route to use.
  - C. Alarm plus trained staff on the floor speaking the same script, with no PA, then walking to the exit.
  - B and C start at the same fixed delay after the alarm, set in the preregistration. This removes the timing difference that confounded the 1991 drills.
- **Sample:** buildings with zone-addressable voice systems, at least 8 offices, campus buildings or venues that already run mandatory drills. Planned at 48 zones, 16 per arm, revised by the power rule below.
- **Primary measure:** time from alarm to the moment half of the occupants present in the zone have begun to move, the start definition used in [[proulx-1991-underground-evacuation-messages]]. Coded from CCTV with sound removed, by coders blind to arm.
- **Secondary measures:** total clearance time; share of occupants running; peak density at the zone exit; every staff instruction logged and scored for route accuracy.
- **Smallest difference of interest, fixed in advance:** a 20% shorter median start time in C than in B. At the office mean of 64.4 s in [[forssberg-2019-pre-movement-time]], that is about 13 s. It is smaller than the gap of about 29% in that study's confounded night-club pair, so the test is sized for an effect below the one that pair hints at.
- **Power statement:** the source note gives means and group sizes by occupancy, and says the distributions are skewed, but gives no standard deviation and no drill-to-drill variance. A cluster design needs the second. With the outcome on a log scale, a 20% difference is 0.223 log units. For a two-sided test at 0.05 with 80% power, zones per arm come to about 315 times σ², where σ is the standard deviation of log zone-median start time between zones within an arm, after blocking on building. Sixteen zones per arm suffice if σ is at most about 0.22.
- **Pilot needed for σ:** alarm-only drills, or coded video from past drills, in at least 8 zones across at least 4 buildings of the kinds in the main study. Use the upper 80% confidence limit of σ from the pilot, not the point estimate, and raise the zone count by the formula if needed. The fitted distribution parameters in the full text of the 2019 study, if the librarian adds them to the note, would give within-zone spread but not between-zone spread.
- **Primary contrast:** C against B, as a ratio of median start times from a mixed model on log start time with building as a random effect.
- **Confirms:** the upper bound of the 95% interval on the C-to-B start-time ratio is below 1, and the point estimate of the C-to-B clearance-time ratio is at or below 1.
- **Refutes:** the upper bound of the 95% interval on the start-time ratio is at or above 1, or the point estimate of the clearance-time ratio is above 1. This is the exact complement of the confirm rule. A refuting result whose interval lies wholly above 0.8 means staff add less than the smallest difference of interest: an informative null.
- **Required check, no verdict:** B against A. If the directive announcement does not start people sooner than the alarm alone, the script failed, and the C-against-B result says nothing about content. Report it either way.
- **Safety:** staff scripts and routes are checked against the drill scenario before each drill. Wrong-route instructions are counted and reported, since the 1991 staff made exactly this error.
- **Feasibility:** drills already happen. The cost is staff training, video coding and the pilot. About one year.

## Rival explanations

- **Independent people responding to the same signal.** In real incidents, staff appear where the threat is visible, and a visible threat by itself makes people move. The video association could be the threat, not the guidance. Drills with no visible threat, and the matched announcement arm, remove this.
- **Selection, not influence.** Buildings with trained staff also have rehearsed occupants and better signage. Randomising zones within buildings removes this.
- **Content, not messenger.** The 1991 drills suggest directive content does the work. Arm B holds content and timing fixed, so any C-against-B gap is due to the person.
- **Spillover.** Occupants of one zone may see another zone move. Choose zones separated by floors or fire compartments, record sightlines between zones, and run a sensitivity analysis that drops zones with shared sightlines.
- **Drill artefact.** People in drills know there may be no danger, so results may not transfer to real threats. In the 1991 bell-only drill, most interviewees thought it was not a real emergency.

## Searched for a direct test

OpenAlex, 2026-12-13, by the skeptic: evacuation drill staff guidance pre-movement time; unannounced evacuation drill randomized communication; voice alarm versus bell pre-movement time; staff instructions start time field experiment; warden pre-evacuation time. Found the 1991 field test (now [[proulx-1991-underground-evacuation-messages]]) and a 2025 virtual-reality study of fire wardens and exit choice (doi 10.1007/s10694-025-01746-6; exit choice only).

OpenAlex, 2026-12-13, by the theorist: evacuation staff instruction versus voice announcement pre-movement; evacuation drill voice alarm staff guidance experiment; evacuation staff guidance response time field experiment; pre-movement time staff action unannounced drill; fire warden instructions occupant response delay; evacuation directive message announcement pre-movement randomized. Abstracts opened on OpenAlex for two further works. Neither has a library note, so neither is cited as support:

- Samochine, Boyce and Shields 2005 (doi 10.3801/iafss.fss.8-519): video of five unannounced evacuations of retail stores. Staff often sought confirmation before acting, but helped customers start moving and directed them to exits. Observational, with no announcement-only comparison.
- Miyano 2026 (doi 10.14311/app.2026.57.0246): guidance media and route choice in a field and a virtual-reality experiment. Route choice, not start time.

No randomised test was found that compares staff with the same directive content by announcement, in any number of buildings.

## Current grade

`hypothesis`. The one direct field test, one run per condition, points the other way on the staff-versus-announcement contrast and supports directive content over a bare alarm. No ledger claim grades it. The neighbouring claim [[mass-panic-in-disasters-is-rare]] is `contested` and concerns conduct under threat, not the effect of communication type.
