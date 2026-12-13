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
last_checked: 2026-12-13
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
---
## Thesis
The delay before people start to leave a building after an alarm is often the largest part of evacuation time. It is not one number: it follows a skewed distribution, with most people reacting within a short window and a long tail of people who linger.

## Method
Re-analysis of video from forty earlier unannounced evacuation drills in six kinds of premises: offices, cinemas, restaurants, department stores, night clubs and a university (Table 3 of the full text lists the source drills). For each visible person the authors coded recognition time (alarm to first sign of understanding), response time (preparing to leave) and total pre-movement time, then fitted statistical distributions. Alarm types were bells, sirens and voice alarms; in two drills night-club staff either assisted or did not. Record and abstract read on OpenAlex; Crossref record at https://api.crossref.org/works/10.1007/s10694-019-00881-1 has no abstract. Full text read in the open PDF at https://link.springer.com/content/pdf/10.1007/s10694-019-00881-1.pdf (re-opened 2026-12-13 for the standard deviations and fitted parameters in Tables 4 to 6).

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
- The two night-club rows are one drill each, and alarm type also differed (voice versus siren).
- Abstract and Table 6 differ on the mix: the abstract says most occupancies fit a lognormal or loglogistic curve; Table 6 also uses Weibull for the restaurant and active-staff night club, and gamma for the school.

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
