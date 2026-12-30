---
id: steinert-threlkeld-2021-state-protester-violence
type: source-note
title: "How State and Protester Violence Affect Protest Dynamics"
authors: ["Steinert-Threlkeld, Zachary C.", "Chan, Alexander M.", "Joo, Jungseock"]
year: 2021
venue: "The Journal of Politics, 84(2), 798-813 (online 3 June 2021; issue dated April 2022)"
doi_or_url: 10.1086/715600
verified: true
verified_via: https://api.openalex.org/works/doi:10.1086/715600
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-14
  notes:
    - "Record re-opened at OpenAlex (three authors, Journal of Politics 84(2), 798-813, online 3 June 2021, not retracted). Full text re-opened at PMC (PMC10722884): five polities chosen by Polity4 score, 24 cities, 6,303 images over 4,143 city-days, 137% at a score of 0.3, 77 of 1,467 city-days above 0.3, 63% and 12% per s.d., all match."
    - "Fixed in place: image count 4.5 million corrected to 4.6 million (the manuscript says 4.6 million of 42.6 million tweets contain an image); a 7-word run shared with the manuscript (the squared-term sentence) reworded."
    - "Critique search: OpenAlex citing works searched for replication, critique, comment and reanalysis. Nearest: a 2021 PLOS One simulation by Shane and Zachary Steinert-Threlkeld (doi 10.1371/journal.pone.0250784, abstract opened) showing that sampling alone can make repression look mobilizing, demobilizing or neutral; same author, not a replication. Librarian may add it under Replication and critique. No retraction or failed replication found."
redteam_fix_r2: {date: 2026-12-30, changed: "Key findings: the weaker robustness of the protester-violence result is stated from the Robustness checks section; the line on country splits says the main text summarises them"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "manuscript PMC10722884 opened, Robustness checks, Tables 6 and 7: protester violence not significant in model 3 (duplicate images removed), significant again when weighted by tweets, not significant in time models 1 and 4, at times close to zero in the country splits; Figure 3 supports the Thesis line", verdict: pass}
---
## Thesis
How state violence at a protest changes the next day's protest depends on how severe it is. Mild state violence is followed by bigger protests; severe state violence by smaller ones. The shape is an upside-down U (the authors call it n-shaped). Violence by protesters is followed by smaller protests at every level.

Record: OpenAlex (verified_via) and Crossref (https://api.crossref.org/works/10.1086/715600) agree on title, three authors, journal, volume 84, issue 2, pages 798-813. OpenAlex dates the online version 3 June 2021; Crossref dates the issue 1 April 2022. The brief's year (2021) follows the online date. OpenAlex: not retracted. Crossref: no update or correction notice. Full text read in the PubMed Central author manuscript (https://pmc.ncbi.nlm.nih.gov/articles/PMC10722884/). Locations below are section names of that manuscript; it has no journal page numbers.

## Method
- Data: geolocated tweets with images from protest waves in Hong Kong, Pakistan, South Korea, Spain and Venezuela, chosen to span regime types (Methodology). About 42.6 million tweets were screened, 4.6 million of them with an image (Methodology).
- Three neural-network classifiers: one flags protest images, one scores state and protester violence on a 0 to 1 scale, one estimates faces, age and gender. Crowd size is the log of faces summed per city-day (Methodology, Operationalization).
- Unit: city-day, 24 cities kept, 6,303 geolocated protest images over 4,143 city-days (Methodology, note to Table 2).
- Model: OLS with city fixed effects, all predictors lagged one day, a squared term for state violence (end of Methodology).
- Size estimates were checked against newspaper, Wikipedia and crowd-density counts in four cities (Table 3), and event coverage against ICEWS, ACLED and MMAD (Table 4).

## Key findings
- Low state violence goes with larger next-day protest and high state violence with smaller (both p < 0.001); protester violence goes with smaller next-day protest (p < 0.05) (Results).
- Up to a violence score of about 0.3, state violence goes with larger protests; at that point, next-day size is 137% higher than with no state violence. Only 77 of 1,467 protest city-days score above 0.3, so most observed repression sat on the rising side (Results).
- One standard deviation of state violence from zero goes with a 63% larger protest; one standard deviation of protester violence with a 12% smaller one (Results).
- The n-shape holds with LOESS, splines, binned effects, 15 lags of the outcome, weekday effects and a control for consecutive repression days (Robustness checks, Figure 5, Table 7). In one model of strategic-behaviour checks the squared term loses significance (Robustness checks). The protester-violence result is less robust. It loses significance in one of the strategic-behaviour models (duplicate images removed; weighting by tweets restores it) and in two of the four models with fuller time dynamics (Table 7). In the country splits its coefficient is at times indistinguishable from zero (Robustness checks).
- The authors' summary: light state violence brings backlash; severe state violence works to shrink protest (Discussion).

## Replication and critique
No replication or direct critique found (OpenAlex citing works scanned 2026-12-13; 112 citations listed). Limits:
- Violence and size are both read from images people chose to post. The authors call the measures "perceived" for this reason and test some selection checks (Methodology, appendix S8), but posting is still strategic.
- The horizon is one day. It says nothing about a week.
- The data mix five countries; the n-shape is pooled, and the country splits sit in the appendix (S9.9, not opened; the main text sums them up).
- It is observational. Police may use more force where a protest is already about to shrink.
- In Bangladesh 2024, the most lethal phase still showed backfire ([[siddiqui-2025-bangladesh-repression-backfire]]), and in Chile 2019 high-severity beatings and rubber bullets were followed by short-term rises ([[castro-2022-deterrence-or-defiance]]). Both are related tests with other designs, not replications.

## What it changes in the map
It gives a concrete, measurable form to the old repression-dissent puzzle: severity sets the sign. It is the main peer-reviewed evidence that the next-day effect of force can be positive at low levels and negative at high levels.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[elaborated-social-identity-model]]`, `[[policing-legitimacy]]`, `[[political-opportunity]]`, `[[riot-escalation]]`; claims: `[[indiscriminate-policing-escalates-crowd-conflict]]`; frontier: `[[frontier-crowd-safety-and-dynamics]]`, `[[frontier-movements-and-mobilization]]`, `[[hypothesis-police-force-next-week-turnout]]`, `[[review]]`; methods: `[[fieldwork]]`; other notes: `[[castro-2022-deterrence-or-defiance]]`, `[[siddiqui-2025-bangladesh-repression-backfire]]`.

Related test for [[riot-escalation]], [[policing-legitimacy]] and [[political-opportunity]]. Cited as a related test in frontier/hypothesis-police-force-next-week-turnout.
