---
id: castro-2022-deterrence-or-defiance
type: source-note
title: "Deterrence or Defiance? How Severity and Selectivity Shape Protest Responses to Repression"
authors: ["Castro, Francisca"]
year: 2025
venue: "Mobilization: An International Quarterly, 30(4), 387-408 (December 2025). First posted on OSF Preprints (version 1, 25 January 2022; version 2, 22 July 2025, doi 10.31219/osf.io/2nfhz_v2), the text read for this note"
doi_or_url: 10.17813/1086-671x-30-4-387
verified: true
verified_via: https://api.crossref.org/works/10.17813/1086-671x-30-4-387
verified_on: 2026-12-26
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Diff against 81371a7. Crossref and OpenAlex records of the journal DOI opened: Mobilization 30(4), pages 387-408, December 2025, one author, closed access, not retracted, no update or relation. Its abstract and the version 2 preprint abstract compared by script: same text once apostrophe characters are made alike, so the note's statement stands. Crossref dates version 2 to 22 July 2025. Citing works of both records listed at OpenAlex: four, none a reply or replication by title. Article text not opened, as the note says. Fixed in place: the dependents line said no card cites the note; the elaborated-social-identity-model card does.", verdict: minor}
review:
  verdict: pass
  date: 2026-12-14
  notes:
    - "Record re-opened at OpenAlex (one author, preprint, not retracted). Full text re-opened (OSF v2 PDF): Table 2 counts 258, 750, 103 and 1,191 (p. 19); 346 municipalities, 74 days, 25,604 observations (p. 19); beatings, rubber bullets (0.03 to 0.05; 0.04 to 0.07), arrests and crowd-control findings (pp. 22-25); ACLED media result 0.172 at 7 days, 18.8% per incident, n.s. at 1 and 3 days (pp. 26-27, Table 3); larger coefficients without lagged protest (p. 29); under-reporting of routine tactics (p. 31). All match."
    - "Fixed in place: ammunition-records locator p. 31 corrected to pp. 30-31 (the passage starts on p. 30)."
    - "Critique search: OpenAlex citing works searched for replication, critique, comment and reanalysis; none found. Preprint, single author; the note says so."
redteam_fix_r1: {date: 2026-12-26, changed: "Journal publication recorded from the Crossref and OpenAlex records opened today (Mobilization 30(4), 387-408, December 2025); venue, DOI, year and verified_via now point to the article; body says the findings and page numbers come from the version 2 preprint and that the article text was not opened; dependents line regenerated."}
---
## Thesis
In Chile's 2019 protest wave, nearly every kind of police repression was followed by more protest in the same municipality, not less. This held for severe, targeted tactics such as beatings, which theory expects to deter, and for mild tactics such as arrests and tear gas, whatever their targeting.

Publication status, checked 2026-12-26: published after peer review as Castro 2025, Mobilization: An International Quarterly 30(4), 387-408, December 2025, doi 10.17813/1086-671x-30-4-387 (Crossref, the verified_via record, and https://api.openalex.org/works/doi:10.17813/1086-671x-30-4-387, both opened 2026-12-26; type journal article, one author, not retracted, closed access). The journal abstract on those records has the same text as the preprint abstract; only the apostrophe characters differ. The journal article itself was not opened, so every finding and page number below comes from the version 2 preprint, and any change made between that version and the printed article is not known here. The year field follows the journal record; the slug keeps the year of first posting.

Preprint record: OpenAlex (https://api.openalex.org/works/doi:10.31219/osf.io/2nfhz_v2) gives the title, one author (Humboldt-Universität zu Berlin), type preprint, not retracted. Crossref (https://api.crossref.org/works/10.31219/osf.io/2nfhz_v2) dates this version 22 July 2025 and links it to the base DOI 10.31219/osf.io/2nfhz, which Crossref dates 25 January 2022. The OSF API (https://api.osf.io/v2/preprints/2nfhz_v1/) confirms version 1 was published 25 January 2022. The preprint text read here is not the peer-reviewed text. Full text read in the version 2 PDF from OSF (https://osf.io/download/h9vrz/). Page numbers below are the printed page numbers of that PDF.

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
No published comment or replication was found. The preprint's citing works were searched on OpenAlex on 2026-12-13 (two citing works). The journal article's OpenAlex record lists 2 citing works on 2026-12-26; their titles were not screened. The Crossref record of the article carries no update or relation entry (2026-12-26). Limits:
- Repression data come from formal complaints. Routine tactics such as tear gas are likely under-reported; the author argues this biases effects toward zero (p. 31).
- Protest and repression cluster in the same places and days; lags and fixed structure reduce but do not remove reverse causation.
- Effects are reported mostly as predicted-probability plots; most sizes are not stated in the text.
- Chile in 2019 was a democracy with a crisis of police legitimacy; the author flags that results may not travel to autocracies (p. 13).
- Contrasts: [[onursal-2026-arrests-delay-protest]] finds arrests delay the next protest across 149 countries. [[steinert-threlkeld-2021-state-protester-violence]] predicts severe force should shrink protest; here severe tactics did not.

## What it changes in the map
It is a within-wave, local test with short lags in a democracy. Both halves matter: severe selective tactics brought short-term mobilization, and mild tactics brought rising mobilization over a week. The media-report finding suggests news of repression spreads its effect beyond the place it happened.

## Cards that depend on it
Cited by, as of 2026-12-27 (grep of `map`, `cases`, `ledger`, `frontier`, `mind`): card [[elaborated-social-identity-model]]; frontier files [[frontier-movements-and-mobilization]], [[hypothesis-police-force-next-week-turnout]] (as a related test) and [[hypothesis-protest-news-not-calls]] (for the media-report result). Candidate cards, which do not cite it yet: [[riot-escalation]] and [[policing-legitimacy]].
