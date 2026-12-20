---
id: pfaff-2003-exit-voice-dynamics
type: source-note
title: "Exit-Voice Dynamics in Collective Action: An Analysis of Emigration and Protest in the East German Revolution"
authors: ["Pfaff, Steven", "Kim, Hyojoung"]
year: 2003
venue: "American Journal of Sociology, 109(2), 401-444"
doi_or_url: 10.1086/378342
verified: true
verified_via: https://api.openalex.org/works/doi:10.1086/378342
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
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
    - "Re-fetched https://api.openalex.org/works/doi:10.1086/378342 on 2026-12-13: title, both authors, year, AJS 109(2), 401-444 match; not retracted."
    - "Hirschman basis, county-level data for 1989-90, the controls and the inverted U are in the abstract. No numbers claimed."
  fixes:
    - "Thesis stated two causal steps (exit signals weakness; mass exit removes ties) as the paper's claim. The abstract gives only social embeddedness and the inverted U. The steps are now marked as an unverified reading."
    - "2006 book confirmed in Crossref search; 'extends the analysis' removed because the book was not opened."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'fix-theorist-1-handoffs and fix-skeptic-ledger-handoffs (Cards line)'
  opened: []
  changed:
  - 'Cards that depend on it: the files that cite the note now are named (checked by grep on 2026-12-20). No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits Cards line: citing files re-listed by grep today and compared with the names given. Outside library/: cards preference-falsification and critical-mass, the ledger claim preference-falsification-and-sudden-cascades and the case leipzig-monday-demonstrations-1989.", verdict: pass}
---
## Thesis
Flight from a repressive state first goes with more protest and then with less. The abstract says the theory rests on social embeddedness. It does not spell out the steps. One possible reading is that some exit signals regime weakness while mass exit removes the ties protest needs. That reading is not in the abstract and is not verified.

## Method
The authors rework Hirschman's exit and voice theory to include social embeddedness. Per the abstract, their data cover migration and protest in East Germany during the revolution of 1989-90, and the analysis is of variation across counties. Controls include political loyalty, movement organisation and social and economic conditions. Only the abstract was read; the number of counties is not verified.

## Key findings
- The abstract reports strong support for the reworked model.
- The relationship between emigration and protest has an inverted U shape: protest rises with exit up to a point and falls beyond it.
- No coefficients or turning points appear in the abstract.

## Replication and critique
OpenAlex lists no retraction. The unit is the county, so the result says nothing directly about individuals. Emigration and protest may both follow from a third local factor, such as nearness to the border. The abstract speaks of the whole country, not Leipzig alone. Crossref lists a 2006 book by Pfaff under a near-identical title (DOI 10.1215/9780822387923); it was not opened. The paper challenges accounts that explain the Leipzig marches by information alone, as in [[lohmann-1994-informational-cascades]], because it makes the exit wave of 1989 a cause. Survey evidence is in [[opp-1993-dissident-groups-networks]].

## What it changes in the map
It adds exit as a variable in protest forecasts. An analyst should ask how many are leaving and whether those leaving are the connected ones.

## Cards that depend on it
Exit, voice and loyalty. Revolutionary cascades. Network erosion. As of 2026-12-20 the cards [[preference-falsification]] and [[critical-mass]], the ledger claim [[preference-falsification-and-sudden-cascades]] and the case [[leipzig-monday-demonstrations-1989]] cite it.
