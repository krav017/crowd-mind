---
id: van-der-wal-2021-incident-videos
type: source-note
title: "Evacuation behaviors and emergency communications: An analysis of real-world incident videos"
authors: ["van der Wal, C. Natalie", "Robinson, Mark A.", "Bruine de Bruin, Wändi", "Gwynne, Steven"]
year: 2021
venue: "Safety Science, 136, 105121"
doi_or_url: 10.1016/j.ssci.2020.105121
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.ssci.2020.105121
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched on OpenAlex: title, authors, year, volume and pages match; no retraction flag. 126 videos are in the abstract."
    - "Full text opened on Europe PMC (PMC10620751) for counts and coding."
    - "OpenAlex citing-works search for comment, reply, replication, critique, correction and retraction run on 2026-12-13. Nothing found."
  fixes:
    - "Key findings: added per-behaviour counts, the number of incidents and the coder agreement from the full text. The abstract-only statement is kept and marked as such."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  answers: "work/gate5/sweep-r6-g2.md, finding 3.1 (communication codes, the two delay measures and the appendix results were missing)"
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10620751 (HTTP 200, 109,944 bytes): full text XML of PMC10620751; Method, Results with Tables 1 to 3, Discussion, Strengths and limitations and Appendix Tables 4 to 6 read."
  changes:
    - "Method: sample make-up, the four communication codes with definitions and video counts, the context variable, both delay measures with definitions and denominators, the tests used."
    - "Key findings: Table 2 and Table 3 results for delay on the composite measure, Appendix Tables 5 and 6 for the timed measure, which measure the abstract's staff claim rests on, running and filming results with their regression outcomes."
    - "Key findings: the old bullets on staff guidance, alarms and running are replaced by the table values; the bullet about what the abstract omits is replaced by statements checked in the full text."
    - "Replication and critique: the three author-stated limits and four limits read from the tables."
    - "Thesis and What it changes in the map: the claim that slowness is the main problem seen is replaced by the three frequencies; filming (56%) and running (48%) were both coded in more videos than delay (35%)."
  not_confirmed:
    - "The online repository of videos and the supplementary material were not opened."
    - "Fig. 1 (distribution of response times) is an image and was not read; the note gives no response-time distribution."
  sweep_figures: "All figures the sweep gives for this paper were found at the stated tables."
  wording_check: "No run of 7 or more tokens shared with the full text or its abstract (script check on the body and on this block)."
review_r6sign:
  date: 2026-12-20
  verdict: pass
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10620751&retmode=xml (HTTP 200, 109,944 bytes)"
    - "https://api.openalex.org/works/doi:10.1016/j.ssci.2020.105121 (HTTP 200): Safety Science 136, 105121, four authors, not retracted"
  checked:
    - "Tables 1 to 3 and Appendix Tables 4 to 6 compared cell by cell with the note: all match. 54 plus 72 videos, 107 incidents; 83%, 12% and 5%; 78 of 126 with a timed response, 32 delayed; gamma 0.76; 20% subset double-coded, 91% agreement, kappa 0.81; communication codes and three limitations as stated; the Lovreglio comparison figures 0.68, 0.87, 1.68 and 27.97."
    - "Own words: no 7-word run shared outside the title. The phrase fastest and most effective loosely restates the abstract and is acceptable as a paraphrase. evidence_type primary-study, access open: right."
---
## Thesis
Video of real evacuations shows what people do that raises risk and which kinds of communication go with less of it. The behaviours coded are filming, running and slow response; the paper's advice is to back alarms with staff who direct people.

## Method
Systematic coding of 126 publicly available videos of real evacuations, covering fires, terror attacks, alarms and perceived threats. The sample is 54 videos from a disasters database and 72 from YouTube, showing 107 incidents; 83% were shot by members of the public (visitors, evacuees, bystanders, vloggers), 12% by television journalists and 5% by fixed cameras (Method). Associations only; no manipulation. Public videos are a convenience sample.

Each video was coded for the presence or absence of three risk behaviours, four kinds of communication and one context variable. The four communication codes, with their definitions (Method, Communication categories) and counts out of 126 videos (Table 1):
- Evacuation alarm: an alarm signal is sounding. 41 videos (33%).
- Staff guidance: staff give spoken or gestured instructions on what to do. 40 videos (32%).
- General prerecorded message: a recorded message is audible. 20 videos (16%).
- Live announcement: a staff member is heard live, giving updates or evacuation instructions. 14 videos (11%).
The context variable, perceivable threat, was coded when a cause for alarm could be seen or heard: fire, a shooter, screaming, or staff information about the incident.

Delay was measured two ways (Method, Behavioral categories; Appendix).
- Timed measure. Seconds from the first sign of the incident until more than half of the people in view had begun to leave, split at 30 seconds. The Method and Appendix Table 4 say 30 seconds or more counts as delayed; Table 1 prints "> 30 s". It needs the incident to start on camera, which held for 78 of the 126 videos. Of those 78, 32 were delayed (Appendix Table 4).
- Composite measure, which the paper labels qualitative and quantitative. A video also counts as delayed when most visible people are held up for a reason that can be seen: congestion on the way out, fetching belongings, waiting for another adult, or looking for information. This is the 44 of 126 (35%) in Table 1, and it is the measure used in the main-text tables.
The two measures correlate at gamma 0.76 (Method).

Tests: chi-square for each pairing of communication and behaviour, then one logistic regression per behaviour with all four communications and perceivable threat as predictors.

Full text read on 2026-12-19 from the NCBI copy (efetch, PMC10620751): Method, Results with Tables 1 to 3, Discussion, Strengths and limitations, and the Appendix with Tables 4 to 6. Abstract also read on OpenAlex.

## Key findings
- Three risk behaviours were coded: delayed response, filming the incident, and running. Filming was seen in 70 videos (56%), running in 60 (48%), delayed response on the composite measure in 44 (35%) (Table 1). Filming and running were coded present if at least one person did it.
- Delay, composite measure, share of videos without and with each communication (Table 2). Alarm: 28.2% without, 48.8% with, odds ratio 2.42, significant. Staff guidance: 41.9% without, 20.0% with, odds ratio 0.35, significant. Prerecorded message: 34.9% and 35.0%, odds ratio 1.00. Live announcement: 35.7% and 28.6%, odds ratio 0.72, not significant. Perceivable threat: 47.2% and 26.0%, odds ratio 0.39, significant.
- Delay, composite measure, all predictors together (Table 3, Model 1). Only staff guidance stays significant: odds ratio 0.33, 95% interval 0.12 to 0.90, p = 0.03. Alarm: 1.89 (0.64 to 5.67), p = 0.25. Prerecorded message: 0.43 (0.12 to 1.57), p = 0.20. Live announcement: 1.01 (0.24 to 4.24), p = 0.99. Perceivable threat: 0.39 (0.15 to 1.02), p = 0.06.
- Delay, timed measure, 78 videos (Appendix Table 5). Alarm: 31.4% without, 59.3% with, odds ratio 3.18, significant. Staff guidance: 45% without, 27.8% with, odds ratio 0.47, not significant. Prerecorded message: 41.2% and 40.0%, odds ratio 0.95. Live announcement: 40.8% and 42.9%, odds ratio 1.09. Perceivable threat: 56.7% and 31.3%, odds ratio 0.35, significant.
- Delay, timed measure, all predictors together (Appendix Table 6, Model 2). Nothing is significant. Alarm: 2.50 (0.65 to 9.71), p = 0.19. Prerecorded message: 0.40 (0.07 to 2.21), p = 0.29. Staff guidance: 0.38 (0.09 to 1.53), p = 0.17. Live announcement: 1.24 (0.18 to 8.39), p = 0.83. Perceivable threat: 0.39 (0.11 to 1.40), p = 0.15.
- So the abstract's statement that staff guidance went with the fastest and most effective response rests on the composite measure. On the stopwatch measure alone the staff result points the same way but is not significant. No table reports seconds of delay by communication type; the paper never gives a mean or median response time per type.
- The alarm result is the more stable one in the two-way tests: videos with an alarm were more often delayed on both measures. It does not survive either regression.
- Running, two-way tests (Table 2): less common with every communication type. Alarm 64.7% without, 12.2% with; prerecorded message 54.7% and 10.0%; staff guidance 54.7% and 32.5%; live announcement 50.9% and 21.4%. With a perceivable threat running rose from 15% to 71.0%. In the regression (Table 3, Model 3) only the alarm (odds ratio 0.17) and the threat (6.3) are significant.
- Filming was more common with an alarm (44.7% without, 78.0% with) and with a prerecorded message (50.9% and 80.0%); in the regression only the alarm holds (odds ratio 3.43) (Tables 2 and 3).
- Panic is not a coding category, and helping was not coded.
- Two coders both coded a 20% subset and agreed on 91% of codes (kappa 0.81). One coder did the rest.
- Background figure, not from the videos: the introduction reports the authors' re-analysis of an earlier review of drills and fires (Lovreglio and colleagues 2019, not in this library), with mean response times of 0.68 minutes for a prerecorded voice message, 0.87 for a voice alarm, 1.68 for an alarm sound only and 27.97 with no alarm.

## Replication and critique
No retraction on the record. This is the closest thing found to a multi-event dataset from recordings instead of survivor recall. It still falls short of what the panic question needs. The counts are per video, not per person. Running by one person marks a whole video, so 48% is not a rate of flight and says nothing about loss of control. Panic flight was not a pre-set category, and helping was not among the coded behaviours.

The authors name three limits (Strengths and limitations): the videos are those that existed and that the search found, so they need not represent emergencies in general, and sensitive footage may never have been uploaded; a camera misses people and parts of the timeline; and the design is correlational, so no causal effect of a communication type is shown.

Limits this note adds from the tables. The headline staff result depends on which delay measure is used: significant on the composite measure, not on the timed one, where only 78 videos qualify. The composite measure counts congestion as delay, so a crowded exit and a slow start are scored alike. Communication types often occurred together, and the regressions that separate them leave one significant predictor of delay. The threshold is printed two ways (30 seconds or more; more than 30 seconds).

A second video database, [[bernardini-2021-terrorist-acts-videos]], covers terror attacks in Europe. No independent recoding of the 126 videos was found.

## What it changes in the map
Recorded evidence across 107 incidents on three visible risk behaviours: filming in 56% of videos, running by at least one person in 48%, delay by most people in view in 35%. It shows that under-reaction (filming, slow starts) is common on camera. It does not give a panic rate. For communication it supports one modest statement: in these videos, staff giving instructions went with fewer delayed evacuations on the composite measure, and alarms without more went with more delay. It does not supply a response time in seconds for any communication type, and the timed measure alone does not confirm the staff result.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[collective-fear]]`, `[[panic-myth]]`; claims: `[[mass-panic-in-disasters-is-rare]]`; frontier: `[[frontier-crowd-safety-and-dynamics]]`, `[[hypothesis-staff-guidance-cuts-delay]]`, `[[review]]`; mind: `[[assess-a-claim-of-mass-panic]]`, `[[audit-a-pop-science-claim]]`; methods: `[[fieldwork]]`; exams: `[[exam-evidence-and-dead-claims]]`; other notes: `[[bernardini-2021-terrorist-acts-videos]]`, `[[proulx-1991-underground-evacuation-messages]]`.

Panic myth. Evacuation delay. Emergency communication.
