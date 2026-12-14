---
id: castro-2022-deterrence-or-defiance
type: source-note
title: "Deterrence or Defiance? How Severity and Selectivity Shape Protest Responses to Repression"
authors: ["Castro, Francisca"]
year: 2022
venue: "OSF Preprints (version 1 posted 25 January 2022; version 2, the DOI cited here, posted 22 July 2025)"
doi_or_url: 10.31219/osf.io/2nfhz_v2
verified: true
verified_via: https://api.openalex.org/works/doi:10.31219/osf.io/2nfhz_v2
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: pass
  date: 2026-12-14
  notes:
    - "Record re-opened at OpenAlex (one author, preprint, not retracted). Full text re-opened (OSF v2 PDF): Table 2 counts 258, 750, 103 and 1,191 (p. 19); 346 municipalities, 74 days, 25,604 observations (p. 19); beatings, rubber bullets (0.03 to 0.05; 0.04 to 0.07), arrests and crowd-control findings (pp. 22-25); ACLED media result 0.172 at 7 days, 18.8% per incident, n.s. at 1 and 3 days (pp. 26-27, Table 3); larger coefficients without lagged protest (p. 29); under-reporting of routine tactics (p. 31). All match."
    - "Fixed in place: ammunition-records locator p. 31 corrected to pp. 30-31 (the passage starts on p. 30)."
    - "Critique search: OpenAlex citing works searched for replication, critique, comment and reanalysis; none found. Preprint, single author; the note says so."
---
## Thesis
In Chile's 2019 protest wave, nearly every kind of police repression was followed by more protest in the same municipality, not less. This held for severe, targeted tactics such as beatings, which theory expects to deter, and for mild tactics such as arrests and tear gas, whatever their targeting.

Record: OpenAlex (verified_via) gives the title, one author (Humboldt-Universität zu Berlin), type preprint, not retracted. Crossref (https://api.crossref.org/works/10.31219/osf.io/2nfhz_v2) dates this version 22 July 2025 and links it to the base DOI 10.31219/osf.io/2nfhz, which Crossref dates 25 January 2022. The OSF API (https://api.osf.io/v2/preprints/2nfhz_v1/) confirms version 1 was published 25 January 2022. The year field and slug follow the first posting, as in the brief; the findings below come from version 2. Not peer reviewed. Full text read in the version 2 PDF from OSF (https://osf.io/download/h9vrz/). Page numbers below are the printed page numbers of that PDF.

## Method
- Protest events: Social Conflict Observatory press-based catalogue, 18 October to 31 December 2019 (Section 5.1, p. 18).
- Repression: Chilean National Human Rights Institute (INDH) records of legal complaints against state agents; the four most common of 22 categories, over 85% of events, are kept: arrests (258), beatings (750), tear gas or water cannon (103), rubber-bullet shootings (1,191) (Section 5.1, pp. 18-19, Table 2).
- Panel: 346 municipalities over 74 days, 25,604 observations (p. 19).
- Model: zero-inflated negative binomial with repression and protest lagged 1 day, or summed over the prior 3 or 7 days (Section 6, pp. 21-22).
- Tactics placed on a severity by selectivity grid: beatings high and selective; rubber bullets high and less selective; arrests low and selective; crowd control low and indiscriminate (pp. 22-25).
- Extra checks: ACLED media reports of state violence against civilians (Section 6.1, pp. 26-27), police ammunition records for Santiago Province (pp. 30-31), and a national opinion survey (CEP) linked to repression in the respondent's municipality (pp. 31-33).

## Key findings
- Beatings: small positive link with protest at a 1-day lag, slightly larger over 3 days, flat over 7 days (p. 22, Figure 3). This is the high-severity selective half the abstract stresses.
- Rubber bullets: predicted protest probability rose from about 0.03 to 0.05 at a 1-day lag and from 0.04 to 0.07 over 3 days, then flattened over 7 days (p. 23, Figure 4). The author links the fade to protesters adopting goggles, helmets and shields (pp. 23-24).
- Arrests: slight positive link at 1 day, strongest over 7 days, with wider intervals at longer windows (pp. 24-25, Figure 5).
- Tear gas and water cannon: positive link that grows with longer windows (p. 25, Figure 6).
- Media reports of police violence (ACLED): not significant at 1 or 3 days; over 7 days each extra reported incident goes with an 18.8% higher expected protest occurrence (pp. 26-27, Table 3).
- Survey: only crowd-control exposure moved both perceived police human-rights abuses and the view that protest is justified; rubber bullets raised justification only over 7 days; beatings and arrests did not shift attitudes (pp. 31-33, Figure 7).
- Results hold without lagged protest terms; coefficients are then larger (p. 29).

## Replication and critique
Preprint, no published comment or replication found (OpenAlex citing works, 2026-12-13; two citing works). Limits:
- Repression data come from formal complaints. Routine tactics such as tear gas are likely under-reported; the author argues this biases effects toward zero (p. 31).
- Protest and repression cluster in the same places and days; lags and fixed structure reduce but do not remove reverse causation.
- Effects are reported mostly as predicted-probability plots; most sizes are not stated in the text.
- Chile in 2019 was a democracy with a crisis of police legitimacy; the author flags that results may not travel to autocracies (p. 13).
- Contrasts: [[onursal-2026-arrests-delay-protest]] finds arrests delay the next protest across 149 countries. [[steinert-threlkeld-2021-state-protester-violence]] predicts severe force should shrink protest; here severe tactics did not.

## What it changes in the map
It is a within-wave, local test with short lags in a democracy. Both halves matter: severe selective tactics brought short-term mobilization, and mild tactics brought rising mobilization over a week. The media-report finding suggests news of repression spreads its effect beyond the place it happened.

## Cards that depend on it
Related test for [[riot-escalation]], [[policing-legitimacy]] and [[elaborated-social-identity-model]]. Cited as a related test in frontier/hypothesis-police-force-next-week-turnout; its media-report result also bears on frontier/hypothesis-protest-news-not-calls.
