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
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "OpenAlex record and abstract re-fetched: title, five authors, Fire Technology 55(6) 2491-2513, 2019, not retracted. 2,486 data points, 1,954 cinema points from 30 drills and the lognormal/loglogistic summary match the abstract."
        - "Springer PDF blocked by a bot check to curl; Table 6, Table 3 and the article text opened through the Springer article page by web fetch. All nine Table 6 rows (n, mean, SD, range, distribution and parameters) match. Figures 7-9 parameters match. Table 3 confirms one drill per night club, voice alarm with staff assisting versus siren without, and school as the sixth occupancy."
        - "Author-stated limits (non-independence, people leaving camera view, outliers kept, recognition/response boundary a judgement) and the discussion points (watching others, sitting back down, restaurant guests and paid-for food) confirmed in the article text. Wording is the librarian's own."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  answers: "work/gate5/sweep-r6-g2.md, finding 3.2 (Table 3 counts, the limitations paragraph and the source of the night-club pair were missing)"
  opened:
    - "https://link.springer.com/content/pdf/10.1007/s10694-019-00881-1.pdf (HTTP 200, 1,403,585 bytes, 23 pages; PDF page N is printed page 2490 + N). Text extracted per page; PDF pages 13 to 15 hold 250, 245 and 433 characters and were rendered and viewed: Figures 3 to 8 only."
  changes:
    - "Method: the six occupancies as the paper lists them, with page locators; record of the 2026-12-19 reading."
    - "Key findings: Table 3 observations and experiments per condition, the staff pre-alert footnote, the Lund report behind both night-club rows (bibliographic detail only), and four count mismatches found by this note's own addition."
    - "Replication and critique: the authors' limitation on the night-club pair and on small samples; the data-availability link."
    - "What it changes in the map: the sizes of the two night-club drills."
  note_arithmetic: "The sums 2,486, 46 and 1,949 and the row-by-row comparison of Table 3 with Table 6 are this note's own; the paper prints none of them."
  not_confirmed:
    - "Reference 28 (Nasr and Wall 2012, Lund University) not opened. The spreadsheet at the Lund student-papers address not opened."
    - "The paper gives no reason for 40 against 46 experiments, 1,954 against 1,949 cinema points, or the smaller n in Table 6."
  sweep_figures: "Table 3 values and the limitations paragraph found as the sweep describes. The three count mismatches are additions by this note, not sweep figures."
  wording_check: "No run of 7 or more tokens shared with the PDF text or the abstract (script check on the body and on this block). Three matches are left on purpose because they are data, not prose: the Swedish title of reference 28, the data-set web address, and the fitted parameter values from Figures 7 and 9."
review_r6sign:
  date: 2026-12-20
  verdict: pass
  opened:
    - "https://link.springer.com/content/pdf/10.1007/s10694-019-00881-1.pdf (HTTP 200, 1,403,585 bytes, 23 pages; printed p. 2491 is PDF page 1)"
    - "https://api.openalex.org/works/doi:10.1007/s10694-019-00881-1 (HTTP 200): Fire Technology 55(6) 2491-2513, not retracted"
  checked:
    - "Table 3 (printed p. 2500): every row of observations and experiments matches; sums 2,486 and 46, and 1,949 and 30, recomputed; text says 40 experiments; footnote a on the staff message read. Table 6 (printed p. 2502): every mean, s.d., n, range and fitted distribution matches. Method (p. 2498) lists six occupancies. p. 2500: no cue but the alarm. p. 2507: people who left camera view were not counted. p. 2508: sitting back down seen in some cinema and university drills. p. 2509: two night-club drills, groups under 100 except cinemas, restaurant meals paid. p. 2511: Lund data deposit. Fig. 9 values 40.5 and 5.8."
    - "PDF pages 13 to 15 hold 313, 344 and 528 characters (figures only) and were read by eye."
    - "Own words: no 7-word run shared outside the title and a URL. evidence_type dataset (pooled re-analysis of drill video), access open: right."
    - "Not opened: the Lund spreadsheet and reference 28; the note does not rest a number on either."
---
## Thesis
The delay before people start to leave a building after an alarm is often the largest part of evacuation time. It is not one number: it follows a skewed distribution, with most people reacting within a short window and a long tail of people who linger.

## Method
Re-analysis of video from forty earlier unannounced evacuation drills in six kinds of premises: an office, cinemas, department stores, a restaurant or cafe, a university (called school in the tables) and night clubs (Method, printed p. 2498; Table 3 on printed p. 2500 lists the source drills). No cue other than the alarm was present in any drill (p. 2500). For each visible person the authors coded recognition time (alarm to first sign of understanding), response time (preparing to leave) and total pre-movement time, then fitted statistical distributions. Alarm types were bells, sirens and voice alarms; in two drills night-club staff either assisted or did not. Record and abstract read on OpenAlex; Crossref record at https://api.crossref.org/works/10.1007/s10694-019-00881-1 has no abstract. Full text read in the open PDF at https://link.springer.com/content/pdf/10.1007/s10694-019-00881-1.pdf (re-opened 2026-12-13 for the standard deviations and fitted parameters in Tables 4 to 6, and again on 2026-12-19, all 23 pages, for Table 3, the limitations and the reference list). Printed pages 2503 to 2505 hold only Figures 3 to 8 (density curves, probability plots and two histograms); they were viewed as images and carry no numbers beyond the captions.

## Key findings
From the abstract: 2,486 pre-movement times in total; cinema data are the most reliable (1,954 data points from 30 drills); most occupancies fit a lognormal or loglogistic curve with a fast rise and a slow tail.

From Table 6 of the full text, total pre-movement time in seconds: mean, standard deviation (SD), range, number of people, and the fitted distribution with its parameters as printed.

| occupancy | n | mean | SD | min-max | fitted distribution |
|---|---|---|---|---|---|
| office | 45 | 64.4 | 45.6 | 12-201 | loglogistic, c = 0, b = 52.5, a = 3.0 |
| cinema, voice alarm | 891 | 44.0 | 18.0 | 17-138 | loglogistic, c = 0, b = 40.5, a = 5.8 |
| cinema, siren | 89 | 30.0 | 28.1 | 14-179 | lognormal, mu = 25.0, sigma = 6.2 |
| cinema, alarm bell | 880 | 32.5 | 17.2 | 11-224 | loglogistic, c = 0, b = 29.5, a = 5.0 |
| department store | 229 | 35.9 | 17.7 | 5-111 | lognormal, mu = 35.9, sigma = 18.3 |
| restaurant or cafe | 27 | 52.5 | 15.7 | 20-86 | Weibull, a = 3.8, b = 58.1 |
| school | 72 | 74.9 | 42.3 | 13-170 | gamma, a = 3.0, b = 24.5 |
| night club, active staff | 62 | 46.6 | 18.7 | 11-87 | Weibull, a = 2.7, b = 52.5 |
| night club, passive staff | 84 | 65.4 | 64.0 | 5-417 | loglogistic, c = 0, b = 50.6, a = 2.3 |

- The lognormal parameters are printed in seconds. For the department store, mu equals the sample mean (35.9) and sigma is near the SD, which suggests they describe the times themselves, not their logarithms. The table does not say which scale is meant. Check before using them in a simulation.
- Tables 4 and 5 give the same statistics for recognition time and response time separately. Figures 7 to 9 give fitted parameters for the cinema voice-alarm data: recognition loglogistic (c = 0, b = 25.6, a = 5.3), response gamma (a = 3.5, b = 4.2), total loglogistic (c = 0, b = 40.5, a = 5.8).
- Table 3 (printed p. 2500) gives the data behind each row as observations and experiments: office with alarm bell, 45 observations from 1 experiment; cinema with voice alarm, 900 from 14; cinema with siren, 163 from 6; cinema with alarm bell, 886 from 10; department store with voice alarm, 229 from 4; restaurant or cafe with voice alarm, 27 from 3; school with alarm bell, 90 from 6; night club with staff assisting and a voice alarm, 62 from 1; night club without staff assistance and with a siren, 84 from 1.
- A footnote to Table 3 says that in the department-store and restaurant drills staff got a coded warning first, ahead of the voice alarm that the public heard.
- The two night-club rows are one drill each, and alarm type also differed (voice versus siren). Both come from one report, the paper's reference 28 (printed p. 2513): Nasr and Wall, 2012, a report of the fire safety engineering department at Lund, titled Utrymning av nattklubb: Resultat från två fullskaleförsök. That report was not opened.
- Counts that do not line up, by this note's own addition. The observations column of Table 3 sums to 2,486, the total in the text. Its experiments column sums to 46, while the text says 40. The three cinema rows sum to 1,949 observations from 30 experiments, while the abstract says 1,954. Table 6 has fewer people than Table 3 in four rows: cinema voice alarm 891 against 900, cinema siren 89 against 163, cinema alarm bell 880 against 886, school 72 against 90. The paper does not explain these gaps. It does say that some people in the videos could not be followed through the whole phase and were left out (printed p. 2507).
- Abstract and Table 6 differ on the mix: the abstract says most occupancies fit a lognormal or loglogistic curve; Table 6 also uses Weibull for the restaurant and active-staff night club, and gamma for the school.

From the discussion: people watched others and sometimes sat back down when no one else moved; restaurant guests were slow to leave food they had paid for.

## Replication and critique
- No retraction flag on OpenAlex. An OpenAlex search of citing works for comment, reply, replication, critique and failed (2026-12-13) found none.
- Limits stated by the authors: data points are not independent (people move in groups), some people left the camera view, outliers were kept, and coding the boundary between recognition and response was a judgement.
- Limits on the night-club pair, stated by the authors (printed p. 2509): some occupancies rest on a single experiment or a handful; the night-club result rests on two experiments that differed in how staff took part; and every occupancy except cinemas has fewer than 100 observations. Table 3 shows the department store with 229, so that last statement holds only per condition for the smaller sets.
- The full data set is said to be available as a spreadsheet at https://lup.lub.lu.se/student-papers/search/publication/8917982 (printed p. 2511). Not opened.
- Voice alarms were not faster than bells in the cinema data, which cuts against a simple "voice beats bell" reading. Alarm type was not randomised across drills.
- Complements [[proulx-1991-underground-evacuation-messages]] and [[kuligowski-2011-wtc-pre-evacuation]].

## What it changes in the map
Supplies base rates for evacuation delay by occupancy, as distributions with a long tail. The staff contrast is a single pair of drills (62 and 84 people, one experiment each) and is confounded with alarm type, so it is a lead, not a test. The authors themselves list it as a limitation.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-crowd-safety-and-dynamics]]`, `[[hypothesis-staff-guidance-cuts-delay]]`; methods: `[[fieldwork]]`; other notes: `[[proulx-1991-underground-evacuation-messages]]`.

Evacuation and pre-movement delay. Panic myth. Social influence in emergencies. Frontier file hypothesis-staff-guidance-cuts-delay.
