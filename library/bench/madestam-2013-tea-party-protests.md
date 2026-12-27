---
id: madestam-2013-tea-party-protests
type: source-note
title: "Do Political Protests Matter? Evidence from the Tea Party Movement"
authors: ["Madestam, Andreas", "Shoag, Daniel", "Veuger, Stan", "Yanagizawa-Drott, David"]
year: 2013
venue: "The Quarterly Journal of Economics"
doi_or_url: 10.1093/qje/qjt021
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/qje/qjt021
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_twin_r7: {date: 2026-12-27, changed: "Mellon 2024 abstract opened at OpenAlex and reported: 289 studies, 194 variables, violations often large enough to overturn results; what it does not say about this paper is stated; deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Abstract of Mellon 2024 opened at OpenAlex: 289 studies, 194 variables, many violations large enough to overturn results; it does not name this paper. Own abstract re-opened, not retracted. wording_check offline: 0 prose hits", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "OpenAlex record re-fetched: title, four authors, 2013, QJE, not retracted. Accepted manuscript re-opened on Harvard DASH: Santelli and February 2009, 15 April 2009, 440,000 to 810,000, more than 500 rallies, 542 rallies, three attendance sources, 51% and 58%, 1.55 points, 12 votes, placebo tests all traced."
    - "Mellon 2024 Crossref record re-opened; it is a general critique of weather instruments and the note does not claim more. OpenAlex search found no retraction or direct re-analysis."
    - "Wording is the librarian's own. evidence_type primary-study is right."
---
## Thesis
Protest size has a causal effect on politics. Bigger Tea Party rallies on Tax Day 2009 built stronger local groups, moved opinion and added Republican votes in 2010. Protests change views, not only reveal them.

## Method
Natural experiment. Rain on 15 April 2009 is used as an instrument for rally attendance, county by county, with controls for the normal chance of rain. Attendance comes from three sources: Tea Party self-reports, a New York Times count and a think-tank count. The dataset holds 542 rallies. Placebo tests use other days. Numbers below were read in the authors' accepted manuscript on Harvard DASH (handle 1/13457753).

## Key findings
- Timeline: a televised call by CNBC editor Rick Santelli for a Chicago tea party prompted small local protests in February 2009. The first large national showing was 15 April 2009.
- Turnout that day: roughly 440,000 to 810,000 people at more than 500 rallies.
- Rain cut rally size by about 51% (mean of sources) to 58% (highest source).
- Rain-free counties: Republican House vote share in 2010 about 1.55 percentage points higher.
- Each extra protester is linked to about 12 more Republican votes.

## Replication and critique
- No retraction flag in OpenAlex.
- The design rests on the assumption that rain affects votes only through attendance.
- Mellon (American Journal of Political Science, 2024, DOI 10.1111/ajps.12894) lists many ways weather instruments can violate that assumption. Its abstract (https://api.openalex.org/works/doi:10.1111/ajps.12894, opened 2026-12-27) speaks of every study that uses weather in this way. A review of 289 studies turned up 194 variables that others had tied to weather, each a possible second path. By the paper's estimate, many violations are large enough to overturn published results. The abstract does not name this paper, and the article text was not opened (the publisher page returned 403), so how this design fares in his test is not known here.
- No independent re-analysis was found. Until one exists, read the vote effect as one study's estimate under a disputed assumption.

## What it changes in the map
Turnout at a coordinating event is a cause of later movement strength, not only a symptom.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cases [[tea-party-2009]]; other files [[unified-model]].
