---
id: edelmann-2026-stadium-crushes
type: source-note
title: "Global spatiotemporal analysis identifies patterns of fatal crowd crush disasters in stadiums from 1979 to 2025"
authors: ["Edelmann, Dóra"]
year: 2026
venue: "Scientific Reports (published 5 December 2026)"
doi_or_url: 10.1038/s41598-026-78422-4
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41598-026-78422-4
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: dataset
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: minor
  date: 2026-12-13
  signoff:
    - verdict: minor
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "OpenAlex abstract re-fetched; Crossref confirms title, single author, Scientific Reports, published 5 December 2026, CC BY-NC-ND, no volume yet. 67 incidents, 1,470 deaths, 88% under 20,000 US dollars GDP per capita, 1950-1990 facilities, football before 2000 and multi-purpose above half, inflow control most frequent, p > 0.20 and p > 0.15, N = 67, 67 and 44: all match."
      fixes:
        - "Thesis and map section said operational failures 'matter more'. The abstract reports operational factors as significant in some model specifications only. Both sentences narrowed to what the abstract says."
librarian_wording_r6b:
  date: 2026-12-19
  agent: librarian
  check: "Each pair rewords one sentence that shared a run of 7 or more tokens with the OpenAlex abstract. No number, name, scope or meaning was changed. Abstract re-fetched from OpenAlex on 2026-12-19 and the run check re-run."
  changed:
    - before: "- GDP per capita (p > 0.20) and facility age (p > 0.15) did not predict severity in any model (N = 67, 67 and 44)."
      after: "- Neither facility age (p > 0.15) nor GDP per capita (p > 0.20) predicted severity in any model (N = 67, 67 and 44)."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  answers: "work/gate5/sweep-r6-g2.md, finding 2.1 (confirm fatal-only inclusion, the absence of a time variable and where crowd size was replaced by capacity; add the data link)"
  opened:
    - "https://www.nature.com/articles/s41598-026-78422-4_reference.pdf (HTTP 200, 2,248,079 bytes, 20 pages): publisher PDF, Article in Press version without page numbers; Methods, Results opening, Limitations, Appendix 2 data dictionary and Data availability read."
  changes:
    - "Method: database name and make-up, inclusion rule (one or more deaths), the 44 and 23 split between counted crowd size and capacity proxy with the three model denominators, the absence of any time variable other than the date, with search terms."
    - "Key findings: 44 countries and 4,672 injured added; sensitivity check of counted against proxy cases; Figshare link."
    - "Replication and critique: the author's own fatal-only limitation; the capacity proxy; the sentence that the database is known only by its acronym is replaced."
  confirmed:
    - "Fatal-only: confirmed (inclusion rule, PDF p. 4; limitation six, PDF p. 14)."
    - "No time variable: confirmed (data dictionary, PDF p. 16; text search)."
    - "Crowd size replaced by capacity: 23 of 67 cases (PDF pp. 4 and 6; data dictionary, PDF p. 16); model Y3 uses only the 44 counted cases (PDF p. 7)."
  not_confirmed:
    - "The Figshare data set and reference 65 (Heliyon 2024) were not opened."
  sweep_figures: "All figures the sweep gives for this paper were found."
  quote: "One quote, three words: the version label on the PDF."
  wording_check: "No run of 7 or more tokens shared with the PDF text or the abstract (script check on the body, quoted span removed, and on this block). The sentence on GDP and facility age had already been reworded by another librarian and passes."
review_r6sign:
  date: 2026-12-20
  verdict: pass
  opened:
    - "https://www.nature.com/articles/s41598-026-78422-4_reference.pdf (HTTP 200, 2,248,079 bytes, 20 pages)"
    - "https://api.openalex.org/works/doi:10.1038/s41598-026-78422-4 (HTTP 200): abstract read, not retracted"
  checked:
    - "Checked at PDF page: p. 4 inclusion rule (at least one death, pure fire or structural failure excluded, two independent reports), 44 (65.7%) and 23 (34.3%) with a capacity proxy; p. 7 Y1 to Y3, 44 countries, 1,470 deaths, 4,672 injured; p. 10 adjusted severity 25.06 against 4.81, medians about 3.9 and 3.0; p. 14 sixth limitation (fatal events only); p. 16 data dictionary holds Date only, delayed gate opening inside the Blockage definition; p. 17 Figshare DOI; p. 19 reference 65."
    - "Absence statement re-run: no hits for minutes, response time, time of day or warning. Holds."
    - "Own words: no 7-word run shared outside the title and a quoted before-string. evidence_type dataset, access open: right."
    - "Not opened: the Figshare deposit and the Heliyon paper behind reference 65."
---
## Thesis
Fatal stadium crushes cluster in poorer countries, but national wealth and stadium age do not predict how deadly a crush is. Operational factors, such as conflict and blocked escape routes, were significant in some model specifications but not in all.

## Method
Retrospective statistical analysis of fatal stadium crushes from 1979 to 2025. Incidents were coded by facility age, national GDP per capita, event type and incident category (for example inflow control, exit blockage, conflict). Severity was modelled with robust quantile regression under several denominators and subsets.

Source database (PDF p. 4). The paper names it the Tensor-Based CCA Database, TBDCA, compiled by the author in 2024; CCA stands for crowd crush accident. Its reference 65 is a 2024 methods paper by Edelmann, Őszi and Goda in Heliyon (doi 10.1016/j.heliyon.2024.e40330, not opened). The database rests on public records: press reports, eyewitness accounts, video, and police, legal and forensic material. Each incident needed at least two independent reports.

Inclusion (PDF p. 4). Every crowd crush event in a sports facility with one or more deaths, leaving out events caused purely by fire or structural failure. Non-fatal events are out by design.

Crowd size and its substitute (PDF pp. 4, 6, 7 and the data dictionary, Appendix 2, Table 3, PDF p. 16). A reported or recorded crowd size existed for 44 of the 67 cases (65.7%). For the other 23 (34.3%) the stadium's design capacity stands in as the denominator of the mortality rate. The three models are: Y1, deaths over crowd size with capacity filled in, N = 67; Y2, deaths over stadium capacity, N = 67; Y3, deaths over crowd size on the 44 cases with a reported count.

Time (data dictionary, PDF p. 16). The only time variable is the date of the incident. No clock time, duration or interval is coded. A search of the PDF for minutes, response time, warning, time of day and interval (as a time span) found nothing; "delay" occurs once, in the definition of the blockage category.

Full text read on 2026-12-19 in the publisher's open PDF (https://www.nature.com/articles/s41598-026-78422-4_reference.pdf, 20 pages, an unpaginated "Article in Press" version, so locators are PDF pages). Abstract also read on OpenAlex; the Crossref record (https://api.crossref.org/works/10.1038/s41598-026-78422-4) has no abstract and no volume yet.

## Key findings
- 67 fatal incidents in 44 countries, with 1,470 deaths and 4,672 injured (Results, PDF p. 7).
- 88% of the deaths were in countries with GDP per capita under 20,000 US dollars (abstract).
- More fatal incidents occurred in facilities built in 1950 to 1990 (abstract).
- Football dominated until 2000; multi-purpose use now accounts for more than half of incidents (abstract).
- Poor inflow control was the most common category, especially in Africa, but its crowd-adjusted severity was not higher than that of exit blockage (abstract).
- Neither facility age (p > 0.15) nor GDP per capita (p > 0.20) predicted severity in any model (N = 67, 67 and 44).
- A sensitivity check compares the 44 cases with reported crowd counts and the 23 capacity-proxy cases: mean mortality 25.06 against 4.81 per 10,000, medians about 3.9 against about 3.0 (PDF p. 10). The author reads the central tendency as stable.
- Data availability (PDF p. 17): the data sets are said to be in the Figshare repository at https://doi.org/10.6084/m9.figshare.32095405. Not opened.

## Replication and critique
- Single author; no comment or retraction found on OpenAlex (2026-12-13).
- A sample of fatal events only, so it can describe severity among disasters but not the risk of a disaster. The paper says so itself: its sixth limitation (PDF p. 14) is that non-fatal cases are left out and that this may bias which triggers are found. With 67 events, power to detect predictors is low; a non-significant p-value is not evidence of no effect.
- For about a third of cases (23 of 67) the crowd size is the stadium capacity, not a count. Per-attendee mortality for those cases is a rate per seat.
- The database is the author's own, built from public reports; its event list was not opened here, so coverage was not checked.
- Comparable in scope to [[feliciani-2023-crowd-accident-trends]] (different team, all venue types).
- It does not code the time from first warning to stopping inflow, or any clock time, so it does not test that interval.

## What it changes in the map
Consistent with the view that crush severity turns on operations (exits, inflow, conflict) more than on wealth or old buildings, but the operational effects held only in some models and power is low.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[crowd-crush]]`, `[[crowd-safety-engineering]]`; claims: `[[crowd-crushes-come-from-density-not-panic]]`; cases: `[[hillsborough-1989]]`; frontier: `[[frontier-crowd-safety-and-dynamics]]`, `[[hypothesis-warning-to-stop-interval]]`, `[[review]]`; methods: `[[fieldwork]]`, `[[forecasting]]`.

Crowd crushes from density. Crowd safety engineering. Frontier file hypothesis-warning-to-stop-interval.
