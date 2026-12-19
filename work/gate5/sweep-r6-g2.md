---
id: sweep-r6-g2
type: note
title: Gate 5 round 6 class sweep, group g2, hidden direct tests in unread full texts
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-19
---

# Sweep r6, group g2: four hypothesis files (report only)

Brief: `work/gate5/sweep-r6-fulltext.md`. No file other than this one was edited. No git. All requests used a generic client name. No challenge page was solved; hosts that returned one are listed as unopened.

## Summary

| file | verdict | worst severity | hypothesis as posed already answered? |
|---|---|---|---|
| `hypothesis-stockpiling-follows-announcements` | finding (1 note text unopened) | material | no |
| `hypothesis-warning-to-stop-interval` | finding (1 note text unopened) | material | no |
| `hypothesis-staff-guidance-cuts-delay` | finding | material | no |
| `hypothesis-oscillation-onset-warning` | finding (4 texts unopened) | material | no |

No finding is fatal. Six are material, three minor. All four files carry the round 6 defect class: a tested-section sentence written from an abstract or a partly read report, which the full text extends or contradicts.

Page convention for the Gerlach PDF: printed page N is PDF page N + 4. Printed pages are cited below.

---

## 1. `frontier/hypothesis-stockpiling-follows-announcements.md`

Verdict: **finding**. One cited note's text (nagy-2025) would not open.

### Full texts opened

| note | URL opened | HTTP | what was read |
|---|---|---|---|
| `keane-2021-consumer-panic-covid` | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7447232&retmode=xml` | 200, 228,828 bytes | All of it: sections 1 to 5, Tables 1 to 4, captions of Figs 1 to 9, footnotes 1 to 21. The figure images and the online appendix (MMC S1) were not opened. |
| `oconnell-2021-pandemic-panic-buying-uk` | same endpoint, `id=8209877` | 200, 100,124 bytes | Sections 1, 2, 3 in full; section 4 opening and Fig. 3 caption; sections 5 and 6; whole text searched for region, announce, guidance, media, press. Online appendix not opened. |
| `bentall-2021-pandemic-buying` | `https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0246339&type=manuscript` | 302, then 200, 221,041 bytes | Abstract; Participants and procedure; Over-purchasing measure; Results opening with Fig. 2 and Table 2 captions; four Discussion paragraphs; keyword search of the rest. |
| `fletcher-2024-understanding-mass-panic` | `https://researchonline.lshtm.ac.uk/id/eprint/4681023/1/Fletcher-etal-2024-Understanding-mass-panic.pdf` (submitted version) | 200, 256,941 bytes | 21 text pages (3,008 to 5,440 characters each), 1 empty. Searched with line breaks removed for panic buying, stockpil, toilet, hoard; every hit read. |
| `nagy-2025-online-media-fuel-panic-buying` | `https://www.tandfonline.com/doi/pdf/10.1080/10696679.2025.2449923` and `/doi/full/...` | 403 both (challenge page) | **Unopened.** Europe PMC: 0 hits. OpenAlex lists no repository copy. CORE returned 429. |

Not re-opened: `rose-2023-walmart-lockdown-stringency`, `brackley-2025-panic-buying-newspapers` and `institute-for-government-2021-lockdown-timeline` (their notes record a full-text read). `drury-2020-covid-emergencies` and `haghani-2019-panic-irrationality-herding` are cited only in Why it is plausible, outside the brief. Chua and Tsiaplias 2024 stays unread, as the file says.

Extra, no notes: Prentice, Chen and Stantic 2020 (`efetch ... db=pmc&id=7414736`, 200, 79,178 bytes; methods and results of all three studies read). Hall and colleagues 2021 (`https://www.mdpi.com/2227-7099/9/2/46/htm`, 200, 514,794 bytes; keyword read). Lwin and colleagues 2023: repository copy returned 405, unopened.

### Finding 1.1 (material): the UK purchase peak has a date, and it precedes the guidance

File sentences:
- Line 92: demand for storable products "rose sharply in the days before lockdown"; "no percentages in the abstract"; and "Whether the spike follows the hypothesis depends on counting that advance guidance as an announcement. The hypothesis counts it".
- Line 110: "The partial tests lean to the second reading on timing: ... UK buying spread across many households in the days before lockdown".

Full text, O'Connell, de Paula and Smith 2021:
- Section 1 and section 3 (text on Fig. 1): daily spending on staples tracked 2019 until the end of February 2020, then rose sharply and **peaked on 14 March 2020 at over 80% above the same day in 2019**. Household supplies peaked on 14 March at nearly 75% above. Both were back near normal at the start of lockdown on 23 March.
- Section 2.1: total grocery spending in the panel peaked two weeks before lockdown (their Fig. A.2).
- Section 2.1: a balanced panel of 17,093 households in Great Britain, 1 January 2019 to 9 August 2020.
- Fig. 1 marks 3 March (the coronavirus action plan) and 23 March. The 16 March guidance is not mentioned anywhere in the paper.
- Section 5: retailers' purchase limits came in the last days before lockdown, when demand was already returning to normal.
- Sections 1 and 4.1: 138 categories; 30 rose by more than 25%; in those, 70% of the rise was purchase frequency. Top socio-economic group plus 54%, bottom plus 33% (section 1).

What this changes:
- The peak fell 2 days before the 16 March guidance and 9 days before the lockdown announcement. The rise began more than two weeks before the guidance. Counting the guidance as an announcement does not make the UK spike follow an announcement. The 10-day window from 16 March holds the falling side of the spike.
- Read with `brackley-2025-panic-buying-newspapers` (press peak 18 to 21 March): in the UK national series, buying peaked before both the guidance and the press peak.
- The "Reported, not decisive" item on UK excess between the 10 and 13 March advice and the 16 March guidance (line 126) is already partly known: the peak lies inside that span.
- "No percentages" is true of the abstract only.

Touches: a tested-section description and the Why it is plausible summary. It does not touch the hypothesis sentence, which is about regional announcement dates with calendar-day effects; the paper has no regional split, no announcement variable and no coverage term. The claim stays untested.

Minimal fix, librarian: in the note, replace "Full text not read" with the facts above at their sections (peak date and size for both groups, end-of-February onset, 17,093 households, Great Britain, 138 categories, purchase limits late).
Minimal fix, theorist: line 92, state the 14 March peak and the end-of-February onset; delete the sentence that the fit depends on counting the guidance, and say instead that the UK national peak preceded every UK announcement in the timeline note. Line 110, drop the UK scanner study from the list of tests that lean to the announcement reading on timing, or say it leans against at national level.

### Finding 1.2 (material): Keane and Neal report panic leading domestic announcements, the UK included

File sentence, line 91: "This study supports the hypothesis on timing and narrows its trigger to internal movement restrictions", with the limit "the abstract gives no effect sizes".

Full text, Keane and Neal 2021:
- Section 2.2 (text on Fig. 6) and footnote 20: in the UK the index peaked before domestic restrictions were announced, and rose sharply before substantial domestic cases or restrictions. The authors put the early March rise down to cases and policies abroad.
- Section 2.2 (text on Fig. 5): in seven late-acting countries, panic peaked well before tight measures.
- Section 2.1: the Europe and North America average peaked on 11 March. Section 2.2: most policy change fell between 13 and 24 March.
- Section 2.2: Australia went from 1.3 on 2 March to 7.9 on 4 March with no important policy announcement.
- Section 4.5: the model reproduces only about half to two thirds of the UK and US peaks, and misses spikes in Australia, Japan, Taiwan, Singapore and Germany.
- Effect sizes exist. Section 4.4 (Fig. 7): a one-unit rise in the index on 21 February raises panic about 19% the same day, 30% at the day-2 peak, gone after about a week to ten days; on 13 March the peak is 20%; on 1 April no significant effect. Table 3, Model 2: domestic change 0.191 (SE 0.072), its lag 0.261 (0.075), foreign average change 0.457 (0.182), travel 0.034 (0.034), R-squared 0.404, N = 54, T = 119.
- Scope of the trigger, section 2.2: the "internal restrictions" index is the sum of school closure (0 or 1), gathering bans (0 to 2) and movement limits (0 to 2), range 0 to 5. A one-unit step is, for example, closing schools or restricting gatherings (section 4.1). Movement level 1 includes strong encouragement to work from home. Policy is dated at announcement. Country level only; state action enters as half points.
- The weekly sales figures in section 1 (week ending 15 March, paper products up 134% in the UK and 217% in the US) are quoted from an industry tracker, not the paper's own data.

What this changes:
- The main result stands: announcements of internal restrictions raise the index for about a week to ten days. But the same paper shows the index rising and peaking ahead of domestic announcements in the UK and in late-acting countries, and a foreign-announcement channel. "Supports the hypothesis on timing" needs that qualifier, most of all because the UK is the file's worked example.
- "Narrows its trigger to internal movement restrictions" is too narrow: the index also counts school closures and gathering bans. The 10-day window is borrowed from the response to a one-unit step of that wider index.
- Design note, not blocking: if announcements elsewhere move buying, regions without an announcement are not clean controls, and day effects absorb part of the effect.

Touches: description only. The outcome is searches at country level, so no Confirms or Refutes condition is met.

Minimal fix, librarian: note Key findings: add the effect sizes, the index definition, the UK and late-country pattern and the fit limits, each with its section; drop "Full text not read" and "The abstract gives no effect sizes".
Minimal fix, theorist: line 91, add two sentences (index composition; panic led domestic announcements in the UK and late-acting countries, attributed to signals from abroad). Replace the "no effect sizes" limit. Precondition (a) should say whether school closures and gathering bans go on the frozen announcement list.

### Finding 1.3 (minor): Bentall shares by country

File sentence, line 97: "about three quarters of people reported minimal over-purchasing", from UK and Irish surveys, and "says nothing about timing".

Full text: Results, first paragraph and Fig. 2: 70.3% of the UK sample and 53.3% of the Irish sample had a mean item score below 2 (the "very slightly" point); 23.6% and 9.1% reported no over-purchasing at all. "About three quarters" is the abstract's phrase; it fits the UK loosely and Ireland not at all. Participants and procedure: fieldwork 23 to 28 March 2020 (UK, starting the day lockdown was announced) and 31 March to 5 April (Ireland); the item asks about "recent weeks". So no timing data, as the file says. The Discussion guesses that earlier government action explains more over-purchasing in Ireland.

Minimal fix: librarian adds the two country shares and the fieldwork dates; theorist replaces "about three quarters" with the two shares. Context bullet only.

### Finding 1.4 (minor): one near find is missing from Searched

Bentall's reference 76 is Prentice, Chen and Stantic 2020, Journal of Retailing and Consumer Services 57, 102203 (doi 10.1016/j.jretconser.2020.102203). Its title is about timed government intervention and panic buying. It is not in the file's Searched section. Full text opened: three descriptive studies in Australia (Queensland tweets from 20 March to 9 April 2020; a narrative of government measures set beside bank weekly card-spend charts; sentiment counts). No model, no regional windows, no coverage term; the authors warn against a causal reading. It is not a test. Add it to Searched as a find, not as support.

Hall and colleagues 2021 matches the file's one-line description. One detail worth a line: the paper reports a sharp change in purchases in Christchurch at the 13 August 2020 announcement, when Auckland went to level 3 and the rest of the country, Christchurch included, only to level 2. A signal aimed mainly at another region moved buying. That is the cross-region spillover noted in finding 1.2.

Fletcher 2024: conceptual, no data on buying. Nothing changes.

### Twin sentences

- `frontier/frontier-pandemic-collective-behaviour.md` line 191 ("rose sharply in the days before lockdown"; "neither abstract gives effect sizes") and line 200 ("whether it followed an announcement depends on counting earlier official guidance"). Line 200 repeats the sentence finding 1.1 contradicts.
- `frontier/review.md` line 376 ("Neither gives the spike's size or length": true of the abstracts; both full texts give size and length) and line 386.

---

## 2. `frontier/hypothesis-warning-to-stop-interval.md`

Verdict: **finding**. `kim-2026-itaewon-early-warning-index` would not open. Texts listed in the `redteam_r6` block as opened were not repeated; that block covered notes and two abstracts, no full text.

### Full texts opened

| note | URL opened | HTTP | what was read |
|---|---|---|---|
| `edelmann-2026-stadium-crushes` | `https://www.nature.com/articles/s41598-026-78422-4_reference.pdf` | 200, 2,248,079 bytes | 20 text pages (1,743 to 6,432 characters). Searched for non-fatal, injur, delay, response time, minutes, warning, data availability; read the variable table, category definitions, Table 1 header, outcome definitions, limitation six, data statement. |
| `feliciani-2023-crowd-accident-trends` | `https://pure.tue.nl/ws/files/297287670/1_s2.0_S0925753523001169_main.pdf` | 200, 6,159,965 bytes | 17 text pages. Read section 2 (inclusion rules, extracted fields), section 3.1 (fatality ratio and its footnote), dataset link. |
| same, dataset | `https://zenodo.org/api/records/7523480` and `.../files/accident_data_numeric.csv/content` | 200; 200, 27,334 bytes | Record description; the numeric CSV, 281 rows, all columns. |
| `yang-2024-crowd-disaster-database` | `https://publikationen.bibliothek.kit.edu/1000172908/154187255` | 200, 5,574,416 bytes | 15 text pages. Read sections 3.1.3, 3.1.4, 4 (definition, inclusion, characteristics), 6.1, 6.2.5, 6.2.6, Tables 2 to 5, data statement. |
| `gerlach-2021-loveparade-ursachen` | `https://www.svpt.uni-wuppertal.de/fileadmin/bauing/svpt/Loveparade_2010/Loveparade_Aufarbeitung_Gerlach.pdf` | 200, 5,136,630 bytes | 124 pages. Whole-PDF search by page for closure orders and times; printed pp. 28, 78 and 103 read in full, and the passage around each hit read on pp. 20, 21, 22, 37, 38, 39, 40, 41. PDF pp. 34 to 38 hold 6 characters each; viewed as images: simulation snapshots, 15:30 to 16:40, no text claims. |
| `liang-2024-seoul-crowd-crush` | `efetch ... db=pmc&id=11244771` | 200, 173,678 bytes | Searched for call times, police action, inflow; hits read. |
| `kim-2026-itaewon-early-warning-index` | `https://www.sciencedirect.com/science/article/pii/S2666165926002103/pdf` | 403 (challenge page) | **Unopened.** Elsevier article API: 200 but metadata only (2,017 bytes). Europe PMC: 0 hits. CORE: 429. |

Not opened: `su-2024-itaewon-preventable` (paywalled). `chowhan-2026-stampede-prevention-review`, `house-oversight-2021-astroworld-letter`, `texas-task-force-2022-concert-safety` and `landgericht-duisburg-2020-loveparade-einstellung` have notes that record a full read. Extra, no note: Edelmann, Oszi and Goda 2024 (`efetch ... id=11650299`, 200, 247,543 bytes): inclusion needs at least one death (section 2), and no delay variable is listed; this matches the file's Searched line. Edelmann and Goda 2026 (Safety Science) sits on the host that returned 403 and was not attempted.

### Finding 2.1 (material): two of the cited databases hold non-fatal incidents; one is public

File sentences:
- Line 83: "the only cross-event work on severity holds fatal events alone and codes causes, not timing".
- Line 78: "A typology, not a timing study ... The note records no timing variable. It serves here as a sampling frame."
- Line 77, on the press database: risk per person only.

Full text, Yang and colleagues 2024:
- Section 4: a crowd disaster is an incident in which people are injured or die because of crowd density. Injury-only events are in.
- Section 4: six coded characteristics: social scenario, physical environment, information, physical space, time, casualty. Casualty has four levels of deaths: 0, 1 to 10, 11 to 50, over 50.
- Section 6.2.6 and Table 5: type 4 (school, building, staircase) has casualty level 0 at its centre and a non-fatal share of 50%, the highest of the nine types. 14% of all disasters exceed 50 deaths.
- "Time" is a coded field, but it means a long wait at entry or exit (Ingress, Egress or none). It was identified in 21% of disasters (section 6.2.5); two-coder agreement 96.67%, kappa 0.870 (Table 3). It is not a response delay.
- No attendance field among the six. Cluster sizes 25, 24, 24, 24, 50, 43, 25, 19, 59 (Table 4), which sum to 293.
- Data on request; the codebook is in a supplement, not opened.

Full text, Feliciani and colleagues 2023:
- Section 2: events with no deaths and fewer than ten injured were excluded. So injury-only accidents with ten or more injured are in. 281 events, 1900 to 2019.
- The dataset is public (Zenodo, doi 10.5281/zenodo.7523480, CC BY 4.0) with deaths, injured and crowd size per event.
- Footnote 2, in the results on the fatality ratio (PDF p. 5): injury-only accidents were left out of the fatality-ratio result the file cites.
- My count from `accident_data_numeric.csv` (my computation, not the paper's): 257 fatal and 24 non-fatal events. Crowd size is non-zero for 193 fatal and 15 non-fatal; since 2000, for 138 and 7.

Full text, Edelmann 2026: matches the note. Fatal events only (limitation six), no time variable, crowd size replaced by capacity in 23 of 67 events, 4,672 injured, data on Figshare (doi 10.6084/m9.figshare.32095405).

What this changes:
- "The only cross-event work on severity holds fatal events alone" is wrong. Correct: the stadium analysis is fatal-only; the two press databases include injury-only events; none of the three codes a warning-to-stop delay; the typology has no attendance field.
- "No timing variable" needs one clause: a field called Time exists and codes waiting at entry or exit.
- Reanalysis: the public press data cannot settle even the attendance half of condition (2). They hold 15 non-fatal events with a crowd size, 7 since 2000, against a precondition of 60 controls from primary records. A crude rank AUC of crowd size, fatal against non-fatal, from my count is 0.51 for all years and 0.66 since 2000. Treat these as a feasibility check only: the control group is tiny, needs ten injured to enter, and comes from press reports. They are not evidence for or against the claim and should not be cited as such.

Touches: two tested-section statements and the sampling plan. The hypothesis sentence is untouched: no source codes the delay.

Minimal fix, librarian: yang note: add the definition, the six fields, casualty level 0, what Time means, cluster sizes, data on request. Feliciani note: add 281 events, the inclusion rule, the Zenodo link; add the fatal and non-fatal counts only after a second agent recounts them.
Minimal fix, theorist: rewrite lines 78 and 83 as above. In Sample, name casualty-level-0 events in the typology and the injury-only events in the press dataset as candidate controls, and keep precondition (a), since both are news-based.

### Finding 2.2 (material, description and measure): at Duisburg the stop came first and failed

File sentences:
- Line 81: "Seoul 2022, Houston 2021 and Duisburg 2010 each show a long gap between early signals and a stop".
- Line 89: an entry "stayed open from 16:02 to 16:55 despite an ordered closure"; the court said coordinated closures could still have prevented or softened the disaster.
- Line 104, censoring rule: covers only "where inflow was never stopped".

Full text, Gerlach 2021:
- pp. 20 and 37: all passages were closed at 15:53 at the east entry and 15:55 at the west entry, on the order of the organiser's entry control after agreement with the police section.
- p. 41: the west entry stayed shut 7 minutes (15:55 to 16:02) and the east entry 4 minutes (15:53 to 15:57), then reopened under crowd pressure. 22 people were injured at the two entries.
- p. 38: the east entry opened six more times after 15:57. About 16,000 people entered the west tunnel between 16:02 and 16:55, and about 8,700 the east tunnel between 15:57 and 17:10. The police unit on the ramps believed both entries were still shut.
- p. 103: the expert judges that after the fence opening at about 16:31 no coordinated control measure could still have prevented the deaths; before 16:31 a final closure might still have reduced them.
- p. 28: the pile formed between 16:45 and 16:49.

What this changes:
- Duisburg is not a late decision to stop. Inflow was stopped about 50 minutes before the pile; the stop was breached within 4 to 7 minutes; the final closure at 16:55 came after the pile. Line 81 misdescribes the event. Line 89 is accurate but leaves this out.
- The primary measure is undefined for the file's own example. Coded from the first stop, the delay is short or negative. Coded from the final stop, it is long. The censoring rule does not cover a stop that was enacted and then breached.
- The expert's point of no return (about 16:31, 14 to 18 minutes before the pile) is dated support for the reverse-timing rival, and it qualifies the court's wording the file cites.

Touches: one tested-section sentence and the Measures and Censoring rule. Not the hypothesis sentence.

Minimal fix, librarian: gerlach note Key findings: add the 15:53 and 15:55 closures, the 4 and 7 minute holds, the six reopenings, the 16:31 judgement, each with its page; correct the Method line on which pages were read.
Minimal fix, theorist: line 81, describe Duisburg as a stop that could not be held. Add a preregistered coding rule for stops that are enacted and breached (first effective stop, final stop, or both as a sensitivity run). Cite p. 103 under Reverse timing.

### Clean on the question

`liang-2024-seoul-crowd-crush`: overcrowding calls 18:34 to 22:11, staff sent after the third call, more officers after the sixth and eighth, incident at 22:15; no inflow stop is described. Matches the file.

### Twin sentences

- `cases/physical/love-parade-2010.md` lines 37, 39, 53, 54 already give the 15:53 and 15:55 closures and the failed hold (Gerlach pp. 22, 37, 38). The case and the hypothesis file disagree on what Duisburg shows; the case is right.
- `frontier/frontier-crowd-safety-and-dynamics.md` item 4 (line 109) and `frontier/review.md` line 586 list the databases without saying which hold non-fatal events. No wrong statement, but they are the place a reader would look.
- `methods/fieldwork.md` line 116 and `methods/forecasting.md` line 46: same.

---

## 3. `frontier/hypothesis-staff-guidance-cuts-delay.md`

Verdict: **finding**.

### Full texts opened

| note | URL opened | HTTP | what was read |
|---|---|---|---|
| `van-der-wal-2021-incident-videos` | `efetch ... db=pmc&id=10620751` | 200, 109,944 bytes | Method (data, coding, both delay measures, communication codes); Results with Tables 1 to 3; Discussion; limitations; Appendix with Tables 4 to 6. |
| `forssberg-2019-pre-movement-time` | `https://link.springer.com/content/pdf/10.1007/s10694-019-00881-1.pdf` | 200, 1,403,585 bytes | 23 text pages. Searched by page for staff (with the ligature spelling), night club, personnel; Tables 2, 3 and 6 and the limitations paragraph read. PDF pp. 13 to 15 hold 310 to 527 characters; viewed as images: Figs 3 to 8, distribution plots only. |

Not re-opened: `proulx-1991-underground-evacuation-messages` (note records a full read with tables). `averill-2005-wtc-occupant-behavior` and `drury-2020-covid-emergencies` are cited outside What is already tested and Searched.

Extra, no notes: Samochine, Boyce and Shields 2005 (`https://publications.iafss.org/publications/fss/8/519/view/fss_8-519.pdf`, 200, 181,330 bytes, 12 pages): staff pre-movement time, mean 18.1 s for 92 staff, about half the customers' mean; no announcement-only comparison. Matches the file. Kim and colleagues 2026 (doi 10.1016/j.dibe.2026.101104): repository handle returned 500; publisher host not attempted after its 403 elsewhere. Unopened. The Zeng, Balboa, Miyano and Wong items were not attempted.

### Finding 3.1 (material): the video study codes in-person staff and live announcements separately, and the staff result does not hold on timed starts

File sentences:
- Line 87: "Staff guidance went with the fastest response in 126 videos of 107 evacuations. Association only; staff and what staff said are not separated."
- Line 102: staff guidance "went with the fastest response, and alarms alone went with more delay than other communication types"; "the videos do not separate staff from what staff said".
- Line 92: "the video study is an association".

Full text, van der Wal and colleagues 2021:
- Method, communication codes, and Table 1: four codes, each present or absent per video. Alarm in 41 videos (33%). Staff guidance, meaning staff giving spoken or gestured instructions, in 40 (32%). General prerecorded message in 20 (16%). Live announcement, meaning a staff member heard giving live information or instructions, in 14 (11%).
- Method, delayed response: two measures. The timed one is seconds from the first sign of the incident until more than half of the visible people start to leave, cut at 30 s; it could be measured in 78 of 126 videos. The composite one adds visible reasons for delay such as congestion, collecting belongings or waiting for someone.
- Composite measure, 44 of 126 videos delayed. Table 2: delay in 20.0% of videos with staff guidance against 41.9% without (odds ratio 0.35, p < 0.05); live announcement 28.6% against 35.7% (0.72, not significant); prerecorded message 35.0% against 34.9% (1.00); alarm 48.8% against 28.2% (2.42, p < 0.05). Table 3, one logistic model with all four codes and visible threat: staff guidance 0.33 (95% interval 0.12 to 0.90, p = 0.03); live announcement 1.01 (0.24 to 4.24); prerecorded 0.43 (0.12 to 1.57); alarm 1.89 (0.64 to 5.67).
- Timed measure, Appendix, 32 of 78 videos delayed. Table 5: staff guidance 27.8% against 45% (odds ratio 0.47, not significant); alarm 59.3% against 31.4% (3.18, p < 0.05). Table 6, logistic: staff guidance 0.38 (0.09 to 1.53, p = 0.17); live announcement 1.24 (0.18 to 8.39). No communication code is significant.
- Limitations: correlational, convenience sample, events partly off camera.

What this changes:
- The study holds the hypothesis's own contrast at the level of association: staff in person and staff over a live announcement are separate codes in one model. Only in-person guidance goes with less delay; live announcements show no association. The file reports neither the split nor the numbers.
- "Went with the fastest response" is the abstract's wording. In the full text the significant staff result is for the composite code. On the timed measure, which uses the same half-of-the-crowd start definition as the file's primary measure, the staff association is not significant (p = 0.17, 78 videos).
- "Staff and what staff said are not separated" stays true for content. The channel is separated.
- It is still not a test of the claim: nothing is randomised, script and timing differ, only 14 videos have a live announcement, the two odds ratios are not compared with each other, and their intervals overlap widely. No Confirms or Refutes condition is met.

Touches: two tested-section and plausibility statements. Not the hypothesis sentence.

Minimal fix, librarian: note Key findings: add Tables 1 to 3 and Appendix Tables 4 to 6 as above; mark the abstract's "fastest" as the composite measure; state both delay definitions.
Minimal fix, theorist: lines 87 and 102, report the split by channel with the odds ratios and intervals, the null on the timed measure, and why it is still not a test. Put the composite result under Why it is plausible and the timed null under Strongest counter-evidence.

Lead for the librarian, not in Searched: the paper's Introduction draws on two response-time compilations by notification type (Fahy and Proulx 2001; Lovreglio and colleagues 2019) and reports its own secondary figures from the second: 0.68 min for a prerecorded voice message, 0.87 min for a voice alarm, 1.68 min for an alarm sound, 27.97 min with no alarm. No staff row is quoted. Whether the 2019 compilation has a staff-warning category was not checked.

### Finding 3.2 (minor): "one drill each" fits the night club only

File sentence, line 88: "Voice alarm against bell, and active against passive staff, one drill each, with alarm type not randomised".

Full text, Forssberg and colleagues 2019, Table 3 (PDF p. 10): cinema voice alarm, 900 data points from 14 experiments; cinema alarm bell, 886 from 10; cinema siren, 163 from 6; night club with staff assistance and voice alarm, 62 from 1; night club without staff assistance and siren, 84 from 1. Table 6 gives 891, 880 and 89 people for the three cinema rows. The limitations paragraph (PDF p. 19) says the night-club results rest on two experiments with different staff involvement.

The cinema contrast is 14 drills against 10, not one each. Lines 98 and 103 of the file already describe each contrast correctly; only line 88 is loose. The note is right on the night club and silent on the cinema drill counts.

Minimal fix: theorist rewords line 88 (night club one drill each; cinema 14 and 10 drills, Table 3). Librarian adds the Table 3 drill counts to the note. Lead: the night-club pair comes from a Lund University report (Nasr and Wall 2012, reference 28), which is the primary record of the staff-assisted and unassisted drills and is not in Searched.

### Twin sentences

- `frontier/frontier-crowd-safety-and-dynamics.md` line 118 ("Staff guidance beats alarms. In 126 coded evacuation videos, staff guidance went with the fastest response") and `frontier/review.md` line 588 ("staff guidance beating alarms"). Both repeat the abstract-level statement.
- `ledger/claims/mass-panic-in-disasters-is-rare.md` line 30 and `methods/fieldwork.md` line 68 cite the note for counts and coder agreement only; not affected.

---

## 4. `frontier/hypothesis-oscillation-onset-warning.md`

Verdict: **finding**. Four texts unopened.

### Full texts opened

| note | URL opened | HTTP | what was read |
|---|---|---|---|
| `gerlach-2021-loveparade-ursachen` | PDF as in section 2 | 200 | Whole-PDF search by page for wave, sway, turbulence and oscillation terms in German: hits on printed pp. 13, 19, 25, 27, 28, 36, 37, 40, 41, 43, 65, 70, 73, 76, 77, 78, 82, 100, 103, 112, 116, 117. Printed pp. 28, 78 and 103 read in full; the passage around each other hit was read. |
| `gu-2025-collective-oscillations` | `efetch ... db=pmc&id=11798876` | 200, 243,173 bytes | Searched for Love Parade, Duisburg, onset, anticipate, warning, minutes before, monitor; read the practical-implications paragraph, the Love Parade paragraph, Fig. 1 and 2 captions, data and code statements. |

Unopened:
- `kim-2026-itaewon-early-warning-index`: 403 at the publisher (see section 2).
- `ma-2013-crowd-quakes`: closed at OpenAlex; arXiv title search returned no copy.
- `bhargavan-2026-cctv-early-warning`: closed at OpenAlex, no repository copy; stays a title-only record.
- No notes: Chang 2026 (closed); Chang, Jung and Park 2024 (publisher PDF and landing page both 403, challenge page).

### Finding 4.1 (material): the Duisburg report dates the onset of the waves, minutes before the pile

File sentences:
- Line 83: "The Duisburg record shows no lead at the peak ... The windows overlap. When the waves first began is not in the note."
- Line 89, point 1: "The one lead reported on real disaster footage (Chang 2026) is seconds, not minutes".
- Review block, line 23: the overlap "shows no lead".

Full text, Gerlach 2021:
- p. 28: from about 16:38, frequent and wide wave motion near the stairs is visible on camera, reaching over much of the southern east ramp and part of the west tunnel. It was widest between 16:45 and 16:50. The pile formed between 16:45 and 16:49.
- p. 76: the same times, and the mood on the lower east ramp turned life-threatening at about 16:30.
- p. 78: waves on the lower east ramp are on record about 15 minutes before a vehicle drove in at 16:51, so from about 16:36. People had fallen on each other at least two minutes before the vehicle.
- p. 103: waves on the lower east ramp from 16:30, widest at about 16:45.
- p. 82: a dense crush with waves from about 16:30 to 17:10.
- The other side, same source. p. 73: at the east entry system, waves recurred from 15:54 in one-way inflow, first after a vehicle passed and later with no outside cause. p. 25: strong waves in front of the east entry pushed fence elements over. Nobody died there; 22 people were injured at the two entries together (p. 41).

What this changes:
- The onset is in the source. From the firmest statement (about 16:38, p. 28) to the earliest pile time (16:45) is 7 minutes. From the earliest onset statement (16:30, p. 103) to the latest pile time (16:49) is 19 minutes. Either way the visible waves led the first fall by more than the hypothesis's 5 minutes.
- "Shows no lead" compares the peak of the waves with the pile and is wrong as a reading of the record. "Not in the note" is a note gap, and the repository's own case already cites p. 28 for 16:38.
- Point 1 is wrong as worded. Two leads on real disaster footage are on record: seconds for a density-and-spacing index at Meron and Seoul (one abstract), and minutes for visible waves at Duisburg (the court expert).
- The same report gives a false-alarm instance inside the event: waves at the east entry about 50 minutes earlier, with injuries but no fatal pile. That bears on condition (2).
- It is one incident, judged by eye after the fact, with no frozen detector and no incident-free set. Condition (1) is met in part for one event only. The hypothesis (more than half of incidents, fewer than a quarter of safe dense crowds) is not answered.

Touches: one tested-section bullet, point 1 of Why the claim is still open, and a review-block sentence. Not the hypothesis sentence.

Minimal fix, librarian: gerlach note Key findings: add the wave onset with its three locators (about 16:38, p. 28; from 16:30, p. 103; about 15 minutes before 16:51, p. 78) and the east-entry waves from 15:54 (p. 73).
Minimal fix, theorist: retitle and rewrite the line 83 bullet (visible waves 7 to 19 minutes before the pile, by expert review of CCTV; one event; no detector). Rewrite point 1 to name both leads and that they point opposite ways. Add the east-entry waves under What would count against it.

### Clean on the question

`gu-2025-collective-oscillations`: the full text gives no lead time for Duisburg and analyses it only at a density of 8 plus or minus 1 per square metre. At Pamplona, velocity fluctuations rise about 30 minutes before the opening, at a density of 4.0 plus or minus 0.5 per square metre. The file's statements match. One point for the design, not a defect: plot data and simulation code are public (Zenodo, doi 10.5281/zenodo.14050598) and the Duisburg footage analysed is a public video, so a one-event run of a spectral detector against the 16:45 to 16:49 pile time is possible now. Precondition (d) must then say whether Duisburg is tuning data or test data.

### Twin sentences

- `cases/physical/love-parade-2010.md` line 41 already states the 16:38 onset with Gerlach p. 28, and line 62 says the card predicts waves before falls. The case and the hypothesis file disagree; the case is right.
- `frontier/frontier-crowd-safety-and-dynamics.md` and `frontier/review.md`: no "no lead" statement found (grep for "no lead", "16:38", "waves first").

---

## Could not verify

- `nagy-2025-online-media-fuel-panic-buying`, `kim-2026-itaewon-early-warning-index`, `ma-2013-crowd-quakes`, `bhargavan-2026-cctv-early-warning`: full texts unopened. The kim-2026 text matters most: it is cited in two of the four files for a timing argument, and its note is abstract-only.
- Online appendices of Keane and of O'Connell, the Yang codebook supplement, and the figure images of Keane were not opened.
- The fatal and non-fatal counts from the Zenodo file are my own single count. A second agent should recount before any note carries them.

## Requests

- Librarian: update notes `oconnell-2021-pandemic-panic-buying-uk`, `keane-2021-consumer-panic-covid`, `bentall-2021-pandemic-buying`, `van-der-wal-2021-incident-videos`, `forssberg-2019-pre-movement-time`, `yang-2024-crowd-disaster-database`, `feliciani-2023-crowd-accident-trends`, `edelmann-2026-stadium-crushes`, `gerlach-2021-loveparade-ursachen` as listed per finding. Leads: Prentice 2020, Lovreglio 2019, Nasr and Wall 2012.
- Theorist: fixes per finding in the four hypothesis files, and the twins in `frontier/frontier-pandemic-collective-behaviour.md` (lines 191, 200), `frontier/review.md` (lines 376, 588) and `frontier/frontier-crowd-safety-and-dynamics.md` (line 118).
- Orchestrator: the gerlach note is partial by its own Method line, and two hypothesis files leaned on it while the case file had read further. Other notes that say only parts of a long report were read may hide the same gap.
