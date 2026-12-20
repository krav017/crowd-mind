---
id: hypothesis-staff-guidance-cuts-delay
type: note
title: "Hypothesis: staff giving directive guidance in person shorten evacuation delay more than the same directive announcement"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  earlier_fail:
    date: 2026-12-13
    reasons:
      - "Proulx and Sime 1991 field test not mentioned."
      - "Core contrast not separated from directive content; third arm optional."
      - "Prior test and Forssberg 2019 needed library notes."
      - "No power statement."
  earlier_fail_fixed:
    - "Reason 1 fixed: section Direct test so far cites proulx-1991-underground-evacuation-messages with all five drills."
    - "Reason 2 fixed: hypothesis re-scoped to staff versus the same directive script by PA; three arms required; equal script and onset in B and C."
    - "Reason 3 fixed: proulx-1991 and forssberg-2019 notes exist with verified: true."
    - "Reason 4 fixed: smallest difference fixed at 20% (about 13 s at the 64.4 s office mean); formula plus pilot for sigma, since the note gives no variance."
  checks:
    - "Proulx 1991 re-fetched: IAFSS abstract (publications.iafss.org/publications/fss/3/843) and open PDF (Table 1 and results text). Every time in the five drill bullets matches: 8:15/9:00; 2:15/3:00; 1:15 and 48 people at 7:40; 1:15/1:30, clear 6:45; 1:30/1:00, clear 5:45. Staff foreknowledge, staff sending people to the concourse, PA onset over 1 min in drills 3 and 5, and fire officers lowering threat all on the page. OpenAlex and Crossref hold no abstract."
    - "Notes opened and matched: forssberg-2019 (44.0 s n 891 v 32.5 s n 880; 46.6 s n 62 v 65.4 s n 84; office 64.4 s), van-der-wal-2021 (126 videos, 107 incidents, 35% delayed), averill-2005, drury-2020."
    - "Arithmetic: 18.8/65.4 is 29%; 0.2 x 64.4 is 12.9 s; ln(0.8) is -0.223; n per arm = 2 x (1.96 + 0.842)^2 x sigma^2 / 0.223^2 = 315 sigma^2; 16 zones need sigma at most 0.225. Correct as stated (normal approximation; a t correction adds about one zone)."
    - "Confirm (upper start bound below 1 and clearance point at or below 1) and refute (upper bound at or above 1 or clearance point above 1) are exact complements by De Morgan. Falsifiable."
    - "Grades beside links match files: panic-myth, bystander-intervention, collective-resilience, source-credibility and mass-panic-in-disasters-is-rare all contested."
    - "Searched lists present. Samochine 2005 and Miyano 2026 re-fetched on OpenAlex; summaries match; not used as support."
  first_review_fixed_in_place:
    - "The WTC bullet was offered as support. The announcement survivors named as an obstacle told people to return to their offices. That shows building messages can delay people when wrong. Now stated as cutting both ways."
    - "source-credibility card logic: the card says nothing about staff. Reworded as the card's general claim plus a stated guess."
    - "collective-resilience card logic: reworded to what the card says (shared threat, coordination without leaders, a call for full and fast information)."
  first_review_checked:
    - "van-der-wal-2021 abstract re-fetched at OpenAlex: staff guidance most effective for faster responses; alarms with more delayed responses than other strategies; 126 videos. Matches. Full-text counts (107 incidents, 35% delayed response) trace to the note. averill-2005 and drury-2020 notes opened; statements match."
    - "Search, OpenAlex, 2026-12-13: evacuation drill staff guidance pre-movement time; unannounced evacuation drill randomized communication; voice alarm versus bell pre-movement time; staff instructions start time field experiment; warden pre-evacuation time. Found the 1991 field test above, a 2025 virtual-reality study of fire wardens and exit choice (doi 10.1007/s10694-025-01746-6, exit choice only, not start time) and no randomised multi-building test."
  rewrite_notes:
    - "2026-12-13 theorist rewrite: re-scoped the hypothesis to staff versus the same directive content by announcement, so the active ingredient is separated from the messenger; made three arms required (alarm only, directive announcement, staff giving the same directive script) with equal script and onset in the two spoken arms; added the Proulx 1991 field test and its limits, and stated its drill-5 result as the main counter-evidence; added Forssberg 2019 baselines and said plainly that its note gives no variance, so the power statement is a formula plus a pilot to estimate between-zone spread; fixed the smallest difference of interest in advance; rewrote confirm and refute as exact complements; added a searched list."
redteam:
  date: 2026-12-13
  verdict: fail
  auditor: skeptic
  defects:
    - "Bar (d): no precondition under which the test counts as not run. The 'Required check, no verdict' on B against A says that if the announcement does not beat the alarm, the C-against-B result 'says nothing about content'. Whether a C-against-B verdict then stands, or the test counts as not run, is left open. Fidelity is not a condition: B and C starting at the preregistered delay, staff speaking the script as written, coder agreement on start times, and a minimum number of zones per arm left after the sightline exclusions."
    - "Bar (c), partly: the decision rule is sound. Confirms and Refutes are exact complements, and the start rule is a one-sided test at alpha 0.025 in effect. But the conditions were not numbered or labelled one-sided (fixed in place), and the place of the B-against-A check in the verdict is undefined (see bar d)."
    - "Bar (a), partly: the Direct test section carried no locators (fixed in place). The Searched record covers OpenAlex only. The skeptic's Crossref and arXiv searches below found no direct test, so the untested status stands. One new near find, abstract read at OpenAlex, no note: Kim and colleagues 2026, doi 10.1016/j.dibe.2026.101104. In an immersive VR experiment, a socially embodied virtual safety manager gave the highest sustained compliance against non-embodied AR navigation and fixed cues. That is a messenger contrast, but in VR, with compliance at decision points, not start time. The file should name it as the nearest test of a person-like messenger."
  reasons:
    - "Theorist: add a precondition that defines a test not run (fidelity of delay and script, coder agreement, zones retained). State whether B failing to beat A voids the C-against-B verdict or is reported only."
    - "Theorist: add Crossref and arXiv searches to the record, and name the 2026 VR safety-manager study as a nearest find, not as support."
  notes:
    - "Phase 5 reopen sweep 2026-12-13, from scratch; the first-pass review block was not trusted. Opened every cited note, card and claim: proulx-1991, forssberg-2019, van-der-wal-2021, averill-2005, drury-2020-covid-emergencies, panic-myth, bystander-intervention, collective-resilience, source-credibility, mass-panic-in-disasters-is-rare, frontier-crowd-safety-and-dynamics. Every Proulx time matches the note's table: 8:15 and 9:00; 2:15 and 3:00; 1:15, with 48 people at 7:40; 1:15 and 1:30, clear 6:45; 1:30 and 1:00, clear 5:45. PA in drills 3 and 5 began more than a minute after the bell. Forssberg 44.0 s (891), 32.5 s (880), 46.6 s (62), 65.4 s (84), office 64.4 s; van der Wal 126 videos, 107 incidents, 35%. Card statements match. Grade labels match: all contested."
    - "Arithmetic re-run: (65.4 - 46.6) / 65.4 = 0.29; 0.2 x 64.4 = 12.9 s; zones per arm = 2 x (1.96 + 0.842)^2 / ln(0.8)^2 = 315.3 sigma^2; 16 zones need sigma at most 0.225. Correct. Hypothesis is genuinely untested. Bar (b): no time window or persistence condition is needed; none is hidden in the rules."
    - "Fixed in place: (1) the Power statement said the note gives no standard deviation; the note now gives per-occupancy SDs from Table 6, so it now says the note gives spread between people but no zone-to-zone variance. (2) The pilot bullet said fitted parameters would be in the note 'if the librarian adds them'; they are there now; reworded. (3) Locators added to the Proulx, Forssberg and van der Wal citations (section Key findings; Method and Replication and critique; Table 6). (4) Confirms numbered (1) and (2), with the start rule labelled as a one-sided test at alpha 0.025; the wording is otherwise unchanged."
    - "Searches 2026-12-13, skeptic, from 2023. OpenAlex: 'evacuation staff instruction versus voice announcement pre-movement time experiment'; 'virtual reality evacuation guide person versus loudspeaker announcement'; 'evacuation drill pre-evacuation time staff guidance randomized'; 'evacuation leader guidance response time experiment'; 'fire warden instruction occupant pre-movement delay'; 'unannounced evacuation drill voice message pre-movement time'. Crossref: 'staff guidance versus public address announcement evacuation pre-movement'; 'evacuation human guide versus voice alarm start time experiment'; 'pre-evacuation delay instruction messenger evacuation drill'. arXiv API: abs:evacuation AND abs:staff AND abs:guidance; abs:evacuation AND abs:'pre-movement'; abs:evacuation AND abs:announcement; abs:evacuation AND abs:leader AND abs:experiment. Abstracts opened at OpenAlex: Kim 2026 VR safety manager (above); Balboa 2023, doi 10.1016/j.firesaf.2023.103954, online experiments, n 1,807, where seeing others leave raised and seeing others stay lowered the choice to evacuate (no staff-against-PA arm); Gold 2024, doi 10.1057/s41599-024-03665-3, a practitioner survey on complacency. No randomised comparison of staff against the same script by PA was found."
    - "Close wording: no 6-word run shared with the Proulx, Forssberg or van der Wal abstracts. No trading advice, no manipulation recipe."
    - "theorist fix 2026-12-13: (d) added a precondition that defines a test not run, checked before the C-against-B contrast is opened: message onset within 10 s of the preregistered delay in at least 90% of B and C drills; a preregistered intelligibility check of the PA passed before every B drill; all three script elements spoken in at least 90% of C drills, scored from a staff audio recorder by a separate coder; blind coders' agreement on log start time with an intraclass correlation of at least 0.8; and, after preregistered exclusions for shared sightlines, failed drills and protocol breaks, at least the zone count the power rule requires in every arm. B against A is now stated as reported only, never voiding the verdict, with the reason (timing and audibility are preconditions; the claim holds content equal). Shared-sightline zones are now excluded from the primary analysis, not only from a sensitivity run. (a) Direct test so far renamed What is already tested; it now also places the van der Wal and Forssberg leads and names Kim 2026 (doi 10.1016/j.dibe.2026.101104, abstract re-read at OpenAlex) as the nearest test of a person-like messenger, not as support, plus two VR alarm studies with a recorded human-voice module (Zeng 2025, doi 10.1007/s10055-025-01141-0; Zeng 2026, doi 10.1007/s10055-026-01498-w; abstracts read), with why none decides the claim; untested status stands. Searched now lists the skeptic's Crossref and arXiv searches and new theorist OpenAlex, Crossref and arXiv queries. (e) Power unchanged and re-run: 2 x (1.96 + 0.8416)^2 / ln(0.8)^2 = 315.3 sigma^2; 16 zones need sigma of at most 0.225; assumptions labelled."
    - "skeptic recheck 2026-12-13: minor, verified. Both red-team reasons fixed. (d) Precondition (a) to (e) present and checked before the C-against-B contrast is opened: onset within 10 s in 90% of B and C drills, a PA intelligibility check before every B drill, all three script elements in 90% of C drills scored by a separate coder, ICC at least 0.8, and the power-rule zone count in every arm after exclusions. B against A is reported only and never voids the verdict, with the reason stated. (a) What is already tested is located (proulx-1991 Method, Replication and critique, Key findings; van-der-wal-2021 Key findings; forssberg-2019 Key findings, Table 6); notes re-opened and every Proulx, Forssberg and van der Wal figure matches. Abstracts re-fetched at OpenAlex: Kim 2026 (CON, AR-NAV, AR-VSM; both AR conditions on a virtual smartphone; AR-VSM highest sustained compliance), Zeng 2025 (n 96, human-voice prompt module, virtual airport), Zeng 2026 (n 171, China and Portugal), Wong 2026 (unannounced school drill, 313 participants, route choice), Balboa 2023 (n 1,807). ssci.2026.107450 has no abstract. Searched covers OpenAlex, Crossref and arXiv. (c) Confirms numbered; (1) one-sided at 0.025; Refutes is the exact complement. (e) Recomputed: 2 x (1.959964 + 0.841621)^2 / ln(0.8)^2 = 315.26 sigma^2; 16 zones need sigma at most 0.2253. Correct. Fixed in place: (1) Kim 2026 compared AR navigation, not 'AR arrows'; reworded. (2) The Zeng bullet said both studies added a human-voice prompt; only the 2025 abstract says so, the 2026 abstract names sound, visual and smell cues; reworded, and the header no longer says 'recorded'. (3) The power statement covered condition (1) only; a sentence now says so, that condition (2) is a point-estimate rule that fails about half the time if the true clearance ratio is exactly 1, and labels as an assumption that staff do not slow movement once begun. Recheck search added to Searched; no direct test found. No 7-word run shared with any re-fetched abstract. No trading advice, no manipulation recipe."
theorist_fix_r6:
  date: 2026-12-20
  agent: theorist
  scope: "Theorist pass T-C (work/gate5/theorist-r6.md): sweep work/gate5/sweep-r6-g2.md findings 3.1 and 3.2; stale lines named in work/gate5/sign-r6-results.md section S2. Written from the notes as signed on 2026-12-20."
  changes:
    - "What is already tested, video bullet (finding 3.1). Old: 'Staff guidance went with the fastest response ... staff and what staff said are not separated.' New: four codes, with staff in person and live announcement coded apart; composite measure, all codes in one model, staff 0.33 (0.12 to 0.90, p = 0.03), live announcement 1.01 (0.24 to 4.24); timed measure, 78 videos, nothing significant, staff 0.38 (0.09 to 1.53, p = 0.17); channel coded, content not; 14 live-announcement videos, no test of one ratio against the other, intervals overlap. Note van-der-wal-2021-incident-videos, Method; Key findings, Table 3 and Appendix Table 6."
    - "What is already tested, drills bullet (finding 3.2). Old: voice against bell and active against passive staff 'one drill each'. New: cinema 14 drills against 10; night club one drill each, alarm type also differed; not randomised. Note forssberg-2019-pre-movement-time, Key findings, Tables 3 and 6."
    - "Why the claim is still open (finding 3.1). Added that the video study's staff result holds on the composite measure but not on the timed one."
    - "Strongest counter-evidence (finding 3.1). New bullet: on the timed measure staff guidance 27.8% against 45% delayed, odds ratio 0.47, not significant; model 0.38 (0.09 to 1.53), p = 0.17, 78 videos; no seconds of delay by communication type. Note van-der-wal-2021, Key findings, Appendix Tables 5 and 6."
    - "Strongest counter-evidence, cinema bullet (finding 3.2). Added the drill counts, 14 and 10, and Table 3 to the locator. Note forssberg-2019, Key findings, Table 3."
    - "Why it is plausible, video bullet (finding 3.1). Old: staff 'went with the fastest response'. New: composite measure, 20.0% against 41.9% delayed, staff the one code significant in the joint model (0.33); alarm 48.8% against 28.2% in the two-way test; live announcement coded apart, no link (1.01), 14 videos. Note van-der-wal-2021, Method; Key findings, Tables 1 to 3."
    - "Why it is plausible, sitting back down (signing report S2, :104). Old: 'In the same drills' (read as the night-club drills). New: some cinema and university drills, p. 2508 as recorded in the note's check block. Note forssberg-2019, Key findings and frontmatter review."
    - "Current grade (finding 3.1). Added what the video split changes: in-person staff only, composite measure only, association; grade unchanged."
  not_used:
    - "The sweep's lead on Lovreglio 2019 and Nasr and Wall 2012: no library notes, scope freeze; not cited. The van der Wal note's background figures from Lovreglio are not used."
  twins_outside_pass:
    - "frontier/review.md about line 588 (section 9 Suspected): 'staff guidance beating alarms' cites van-der-wal-2021 at abstract level; should say composite measure only, timed measure not significant; for T-R."
recheck_r6:
  date: 2026-12-20
  auditor: skeptic
  verdict: minor
  scope: "Skeptic recheck of theorist_fix_r6 (sweep-r6-g2 findings 3.1 and 3.2; sign-r6-results S2 lines :87, :88, :102, :104), work/gate5/recheck-r6.md."
  findings:
    - "3.1 resolved: the video bullet now reports four codes with staff in person and live announcement apart, the composite joint model (staff 0.33, 0.12 to 0.90, p = 0.03; live announcement 1.01, 0.24 to 4.24), the timed measure null (78 videos; staff 0.38, 0.09 to 1.53, p = 0.17) and why it is still not a test; composite result under Why it is plausible, timed null under Strongest counter-evidence, Current grade updated."
    - "3.2 resolved: cinema 14 against 10 drills, night club one drill each with alarm type also differing (Tables 3 and 6)."
    - "S2 :104 resolved: sitting back down placed in some cinema and university drills, p. 2508."
  checked:
    - "Every changed number against van-der-wal-2021 (Method; Key findings, Tables 1, 2, 3; Appendix Tables 5, 6) and forssberg-2019 (Key findings, Tables 3 and 6; review_r6sign p. 2508); both notes verified: true and status verified. 20.0% against 41.9%, 48.8% against 28.2%, 35%, 27.8% against 45%, 0.47, 14 live-announcement videos, 44.0 s (891, 14 drills), 32.5 s (880, 10 drills), 46.6 s (62) and 65.4 s (84): all match."
    - "Full texts re-opened: van der Wal (PMC efetch) Table 3 values 0.33 (0.12-0.90) and 1.01 (0.24-4.24) and the timed definition (more than half of people visible, 78 of 126 videos); Forssberg PDF p. 2508: sitting down again seen in some cinema and university experiments. Page character counts 1 to 23 run; pp. 13 to 15 (298, 295, 514 characters) are figures, as the note records."
    - "Reopen bar holds: located tested section; claim untested (library grep: staff near announcement, public address or loudspeaker; warden, steward or guide near pre-movement, start or response time; messenger, in person or face-to-face near evacuation; hits only proulx-1991 and van-der-wal-2021, both already placed); design bounded to unannounced drills (no time window needed, as ruled 2026-12-13); Confirms (1) and (2) numbered, (1) one-sided at 0.025, Refutes the exact complement; precondition (a) to (e); power inputs unchanged (315.3 sigma squared, 16 zones at sigma 0.225); Searched present; Current grade says what the video split changes; grade hypothesis."
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10620751 (HTTP 200, 109,944 bytes)"
    - "https://link.springer.com/content/pdf/10.1007/s10694-019-00881-1.pdf (HTTP 200 after a cookie redirect, 1,403,585 bytes)"
  fixes:
    - "Video bullet: 'only staff guidance went with fewer delayed videos' read as if no other code pointed that way (prerecorded message 0.43, not significant); now 'was significantly linked to fewer delayed videos'. Same narrowing in Current grade ('is significantly linked to less delay')."
    - "Two touched absence statements given a searched record: 'the note records no test of one ratio against the other' and 'The paper gives no seconds of delay by communication type'."
    - "Why it is plausible: 'In some of the cinema and university drills' shared a 7-word run with the Forssberg text; now 'In some cinema and university drills'."
  twins:
    - "frontier/review.md line 588: 'staff guidance beating alarms' cites van-der-wal-2021 at abstract level, with no composite-only qualifier and no timed null (T-R)."
redteam_r7:
  verdict: pass
  date: '2026-12-20'
  reviewer: skeptic
  opened:
  - 'proulx-1991 (Table 1 times, staff knew of the drill, wrong route), van-der-wal-2021 (odds ratios 0.33, 1.01, 0.38, 0.47; 126 videos, 78 timed, 14 live announcements; 20.0% against 41.9%, 48.8% against 28.2%, 35%), forssberg-2019 (Table 6: 64.4, 44.0 with 891, 32.5 with 880, 46.6 with 62, 65.4 with 84; 14 and 10 drills in Table 3), averill-2005 and drury-2020 notes, at the locations given.'
  - 'Library grep for evacuation with staff, warden, announcement, public address or instruction: 6 notes, none a staff-against-PA test.'
  - 'OpenAlex from 2022: evacuation drill staff face-to-face instruction versus voice announcement pre-movement time; fire warden verbal instruction public address comparison evacuation response time experiment. Only the 2025 VR exit-choice study already listed.'
  checked: 'Power arithmetic re-run: ln(1/0.8) = 0.223; 2 x (1.96 + 0.84)^2 / 0.223^2 = about 315 sigma^2; 16 zones need sigma at most about 0.225. 20% of 64.4 s is about 13 s; the night-club gap is 28.7%. Confirms and Refutes are exact complements; precondition (a) to (e); Searched section; grade hypothesis.'
  fixes: None.
---

Part of [[frontier-crowd-safety-and-dynamics]].

## Hypothesis

In unannounced evacuation drills, occupants who hear a directive script spoken in person by staff on their floor start moving sooner than occupants who hear the same script, at the same moment, over the public-address system, and they clear no more slowly. Both spoken arms are expected to start sooner than an alarm alone, but that contrast is a check, not the claim.

The claim is about the messenger, not the message. A field test already suggests that directive content beats a bare alarm. It leaves open whether a person on the floor adds anything once the content is the same.

## What is already tested

No randomised test was found that compares staff with the same directive script over a PA system (searched: see the Searched section). The nearest evidence is below.

### The one field test of messages

One field test, five unannounced drills on real passengers in one underground station, one run per condition, no statistical test ([[proulx-1991-underground-evacuation-messages]], sections Method and Replication and critique). Times from the first bell, minutes:seconds, for the moment half or more of a waiting crowd began to move ([[proulx-1991-underground-evacuation-messages]], section Key findings, table from the paper's Table 1):

- Bell only: 8:15 on the concourse, 9:00 at the foot of a blocked escalator. The crowds moved only when the fire brigade told them to.
- Bell plus two staff with a local PA: 2:15 and 3:00. Staff knew a drill was coming, which the authors say likely sped them up. Staff also sent platform passengers up to the concourse, the most dangerous area in the scenario.
- Bell plus a short, non-directive PA: 1:15 on the concourse, but 48 people waited 7:40 at the escalator, not knowing where to go.
- Bell plus staff plus a directive PA: 1:15 and 1:30; station clear at 6:45.
- Bell plus a directive PA that named the fire and its place, no staff: 1:30 and 1:00; station clear at 5:45, with two late family groups.

Conditions differed in more than one feature. The control-room PA in two drills began more than a minute after the bell by design, and fire officers on the escalators may have lowered the sense of threat.

### Other near finds

- **Real incidents, coded from public video.** 126 videos of 107 evacuations were each coded for four kinds of communication, present or absent: an alarm, staff guidance in person (spoken or gestured), a prerecorded message, and a live announcement by a staff member ([[van-der-wal-2021-incident-videos]], section Method). Delay was scored two ways. On the composite measure, which also counts visible congestion or fetching belongings as delay, only staff guidance was significantly linked to fewer delayed videos in a model with all four codes: odds ratio 0.33, 95% interval 0.12 to 0.90, p = 0.03. A live announcement showed no link: 1.01, 0.24 to 4.24 (same note, Key findings, Table 3). On the timed measure, seconds until more than half of those in view began to leave, split at 30 s and available for 78 videos, no code was significant; staff guidance was 0.38, 0.09 to 1.53, p = 0.17 (same note, Key findings, Appendix Table 6). So the channel is coded, but not what staff said. Only 14 videos carry a live announcement, the note records no test of one ratio against the other (searched: the van-der-wal-2021 note, Method and Key findings), and the two intervals overlap widely. Association only.
- **Cinema and night-club drills.** In cinemas, voice alarm against bell rests on 14 drills against 10. In night clubs, active against passive staff rests on one drill each, and alarm type differed too. Alarm type was not randomised ([[forssberg-2019-pre-movement-time]], section Key findings, Tables 3 and 6). Leads, set out under Strongest counter-evidence and Why it is plausible.
- **Nearest test of a person-like messenger, no library note, abstract read at OpenAlex on 2026-12-13, so not cited as support.** Kim and colleagues 2026, doi 10.1016/j.dibe.2026.101104: in an immersive VR evacuation with competing cues from simulated bystanders, a socially embodied virtual safety manager, shown on a simulated phone, gave the highest sustained compliance with route guidance, against AR navigation and cues built into the scene. The outcome is compliance at decision points, not the time people start to move; there is no PA arm; the messenger is an avatar, not staff in a real building.
- **VR alarms with added voice and other cues, no notes, abstracts read at OpenAlex.** Zeng and colleagues 2025 (doi 10.1007/s10055-025-01141-0, 96 participants) added a human-voice prompt, then visual and smell cues, to a standard alarm in a virtual airport and found the alarm design changed decisions and evacuation time. Their 2026 study (doi 10.1007/s10055-026-01498-w, 171 participants in China and Portugal) compared three mixes of sound, visual and smell cues in the same setting and found effects that differed by culture. No staff arm, so they bear on content and channel, not on the messenger.

Why the claim is still open: the field test has one run per condition and confounded timing; the video study is an association, and its staff result holds on the composite delay measure but not on the timed one; the VR studies measure route compliance or alarm design in a simulation. None holds the script and its timing fixed while changing only who speaks it, in a real building.

## Strongest counter-evidence

- **The directive announcement without staff was as fast as staff plus announcement** ([[proulx-1991-underground-evacuation-messages]], section Key findings). On this one run each, adding staff bought nothing once the content was directive. Staff without a directive control-room message were slower than either directive run. That points to content, not messenger, as the active ingredient.
- **Staff can be wrong.** The same study's staff directed people toward the danger. A person on the floor is persuasive whether right or wrong. The World Trade Center record makes the same point for announcements ([[averill-2005-wtc-occupant-behavior]]).
- **On the stopwatch, the video study's staff result is not significant.** The timed delay measure uses a start rule close to this file's: more than half of the people in view have begun to leave. On it, 27.8% of videos with staff guidance were delayed against 45% without, odds ratio 0.47, not significant; with all codes in one model, 0.38, 95% interval 0.09 to 1.53, p = 0.17, in 78 videos ([[van-der-wal-2021-incident-videos]], section Key findings, Appendix Tables 5 and 6). The paper gives no seconds of delay by communication type (same section; searched: the note's Key findings, from its full-text read of 2026-12-19).
- **Voice alone is not enough.** In cinema drills, mean pre-movement time was 44.0 s under a voice alarm (891 people, 14 drills) against 32.5 s under a bell (880 people, 10 drills) ([[forssberg-2019-pre-movement-time]], section Key findings, Tables 3 and 6). Alarm type was not randomised, so this is a lead. It means the announcement arm must carry directive content, or the contrast with staff is unfair to the announcement.

## Why it is plausible

- In 126 public videos of 107 real evacuations, on the composite delay measure, 20.0% of videos with staff guidance in person were delayed against 41.9% without, and staff guidance was the one code that stayed significant with all four in one model (odds ratio 0.33). Videos with an alarm were delayed more often in the two-way test, 48.8% against 28.2% ([[van-der-wal-2021-incident-videos]], section Key findings, Tables 2 and 3). Delayed response appeared in 35% of videos on that measure (same section, Table 1). A live announcement by staff, coded apart from staff in person, showed no link (odds ratio 1.01), though only 14 videos carry one (same note, Method and Key findings). These are associations in a convenience sample, and the videos do not separate staff from what staff said.
- In a night club, mean pre-movement time was 46.6 s with active staff (62 people) against 65.4 s with passive staff (84) ([[forssberg-2019-pre-movement-time]], section Key findings, Table 6). That is one drill each, and alarm type also differed (voice against siren), so it is a lead, not a test.
- In some cinema and university drills of the same study, people watched others and sometimes sat back down when no one else moved ([[forssberg-2019-pre-movement-time]], section Key findings, from the paper's discussion, p. 2508 as the note's check block records). A staff member who speaks to a group and then walks to the exit gives a moving example that a loudspeaker cannot. This is the proposed mechanism for a staff effect beyond content.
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
- **Power statement:** assumptions, labelled: log zone-median start time is roughly normal, with the same between-zone spread σ in each arm; the normal approximation is used. The source note gives means, standard deviations and group sizes by occupancy from the paper's Table 6, and says the distributions are skewed ([[forssberg-2019-pre-movement-time]], section Key findings). Those are spreads between people. It gives no drill-to-drill or zone-to-zone variance, and a cluster design needs that. With the outcome on a log scale, a 20% difference is 0.223 log units. For a two-sided test at 0.05 with 80% power, zones per arm come to about 315 times σ², where σ is the standard deviation of log zone-median start time between zones within an arm, after blocking on building. Sixteen zones per arm suffice if σ is at most about 0.225. This covers condition (1) only. Condition (2) is a point-estimate rule. If staff start people sooner and clearance, timed from the alarm, falls with the start, (2) holds with high probability; if the true clearance ratio were exactly 1, (2) would fail about half the time by chance. That staff do not slow movement once it begins is an assumption, not a sourced figure.
- **Pilot needed for σ:** alarm-only drills, or coded video from past drills, in at least 8 zones across at least 4 buildings of the kinds in the main study. Use the upper 80% confidence limit of σ from the pilot, not the point estimate, and raise the zone count by the formula if needed. The fitted distribution parameters now in the note (Table 6 of the 2019 study) give within-drill spread, not between-zone spread.
- **Primary contrast:** C against B, as a ratio of median start times from a mixed model on log start time with building as a random effect.
- **Confirms:** both hold. (1) The upper bound of the 95% interval on the C-to-B start-time ratio is below 1, which is a one-sided test at alpha 0.025. (2) The point estimate of the C-to-B clearance-time ratio is at or below 1.
- **Refutes:** the upper bound of the 95% interval on the start-time ratio is at or above 1, or the point estimate of the clearance-time ratio is above 1. This is the exact complement of the confirm rule. A refuting result whose interval lies wholly above 0.8 means staff add less than the smallest difference of interest: an informative null.
- **Precondition, checked before the C-against-B contrast is opened:** (a) Timing: in at least 90% of B and C drills, the message starts within 10 seconds of the preregistered delay, timed from the alarm on the drill log. (b) Audibility: before every B drill, a preregistered speech-intelligibility check at occupant positions in the zone is passed. (c) Script: in at least 90% of C drills, staff speak all three script elements (incident, place, route), scored from an audio recorder that staff carry, by a coder who does not code start times. (d) Coding: the two blind coders agree on log start time with an intraclass correlation of at least 0.8. (e) Zones: after the preregistered exclusions (zones with a sightline into a zone of another arm, failed drills, protocol breaks), every arm keeps at least the zone count the power rule requires. If any of (a) to (e) fails, no test has been run and the grade stays `hypothesis`.
- **B against A is reported, not decisive, and never voids the verdict.** The claim is about the messenger with content held equal. Timing and audibility are preconditions, so B delivers the script. If B still does not beat A, the script is weak, which weakens B and C alike; the C-against-B verdict stands, and the report says the script did not beat a bare alarm.
- **Safety:** staff scripts and routes are checked against the drill scenario before each drill. Wrong-route instructions are counted and reported, since the 1991 staff made exactly this error.
- **Feasibility:** drills already happen. The cost is staff training, video coding and the pilot. About one year.

## Rival explanations

- **Independent people responding to the same signal.** In real incidents, staff appear where the threat is visible, and a visible threat by itself makes people move. The video association could be the threat, not the guidance. Drills with no visible threat, and the matched announcement arm, remove this.
- **Selection, not influence.** Buildings with trained staff also have rehearsed occupants and better signage. Randomising zones within buildings removes this.
- **Content, not messenger.** The 1991 drills suggest directive content does the work. Arm B holds content and timing fixed, so any C-against-B gap is due to the person.
- **Spillover.** Occupants of one zone may see another zone move. Choose zones separated by floors or fire compartments and record sightlines between zones. Zones with a sightline into a zone of another arm are excluded from the primary analysis, as preregistered; a sensitivity analysis puts them back.
- **Drill artefact.** People in drills know there may be no danger, so results may not transfer to real threats. In the 1991 bell-only drill, most interviewees thought it was not a real emergency.

## Searched for a direct test

OpenAlex, 2026-12-13, by the skeptic: evacuation drill staff guidance pre-movement time; unannounced evacuation drill randomized communication; voice alarm versus bell pre-movement time; staff instructions start time field experiment; warden pre-evacuation time. Found the 1991 field test (now [[proulx-1991-underground-evacuation-messages]]) and a 2025 virtual-reality study of fire wardens and exit choice (doi 10.1007/s10694-025-01746-6; exit choice only).

OpenAlex, 2026-12-13, by the theorist: evacuation staff instruction versus voice announcement pre-movement; evacuation drill voice alarm staff guidance experiment; evacuation staff guidance response time field experiment; pre-movement time staff action unannounced drill; fire warden instructions occupant response delay; evacuation directive message announcement pre-movement randomized. Abstracts opened on OpenAlex for two further works. Neither has a library note, so neither is cited as support:

- Samochine, Boyce and Shields 2005 (doi 10.3801/iafss.fss.8-519): video of five unannounced evacuations of retail stores. Staff often sought confirmation before acting, but helped customers start moving and directed them to exits. Observational, with no announcement-only comparison.
- Miyano 2026 (doi 10.14311/app.2026.57.0246): guidance media and route choice in a field and a virtual-reality experiment. Route choice, not start time.

Skeptic red-team, 2026-12-13, from 2023. OpenAlex: evacuation staff instruction versus voice announcement pre-movement time experiment; virtual reality evacuation guide person versus loudspeaker announcement; evacuation drill pre-evacuation time staff guidance randomized; evacuation leader guidance response time experiment; fire warden instruction occupant pre-movement delay; unannounced evacuation drill voice message pre-movement time. Crossref: staff guidance versus public address announcement evacuation pre-movement; evacuation human guide versus voice alarm start time experiment; pre-evacuation delay instruction messenger evacuation drill. arXiv API: evacuation, staff and guidance; evacuation and pre-movement; evacuation and announcement; evacuation, leader and experiment. Abstracts opened: Kim 2026 (above); Balboa and colleagues 2023 (doi 10.1016/j.firesaf.2023.103954), online experiments with 1,807 people in which seeing others leave or stay moved the choice to evacuate, with no staff-against-PA arm; Gold 2024 (doi 10.1057/s41599-024-03665-3), a practitioner survey.

Theorist, 2026-12-13, from 2023, first 10 results by title. OpenAlex and Crossref: 'staff versus public address evacuation pre-movement time randomized drill'; 'human guide versus loudspeaker evacuation start time virtual reality'. arXiv API, by date: evacuation, guide and virtual reality; evacuation and pre-evacuation. Abstracts opened at OpenAlex: the two Zeng VR alarm studies (above); Wong and colleagues 2026 (doi 10.1016/j.iintel.2026.100249), an unannounced school drill with 313 participants testing dynamic exit signs, route choice only. A 2026 Safety Science VR study of fire and social factors on pre-evacuation time (doi 10.1016/j.ssci.2026.107450) has no abstract on OpenAlex, so whether it has a messenger arm is unknown.

Skeptic recheck, 2026-12-13, from 2023. OpenAlex: 'evacuation staff guidance versus public address pre-movement'; 'human guide evacuation start time experiment' (timed out three times, not run). Crossref: 'evacuation staff instruction versus loudspeaker announcement response time'. arXiv API, by date: evacuation, guide and experiment. Hits read: Kim 2026 again; a 2023 arXiv robot-guide study (arXiv 2306.17824, abstract read) with 14 people following a robot, modelling paths, with no start-time contrast and no PA arm. Nothing else bore on the claim.

No randomised test was found that compares staff with the same directive content by announcement, in any number of buildings.

## Current grade

`hypothesis`. The one direct field test, one run per condition, points the other way on the staff-versus-announcement contrast and supports directive content over a bare alarm. The video study codes staff in person and live announcements apart; only the in-person code is significantly linked to less delay, and only on the composite measure. It is an association, not a test, so it does not move the grade. No ledger claim grades it. The neighbouring claim [[mass-panic-in-disasters-is-rare]] is `contested` and concerns conduct under threat, not the effect of communication type.
