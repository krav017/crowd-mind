---
id: liang-2023-vaccine-mobility-107-countries
type: source-note
title: "Human mobility increased with vaccine coverage and attenuated the protection of COVID-19 vaccination: A longitudinal study of 107 countries"
authors: ["Liang, Li-Lin", "Le, Huong Mai", "Wu, Chun-Ying", "Sher, Chien-Yuan", "McGuire, Alistair"]
year: 2023
venue: "Journal of Global Health 13, article 06009"
doi_or_url: 10.7189/jogh.13.06009
verified: true
verified_via: https://api.crossref.org/works/10.7189/jogh.13.06009
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-14
  notes:
    - "skeptic check 2026-12-14: Crossref record re-fetched (title, five authors, J Glob Health 13, article 06009, published 2023-04-07, no update relation); OpenAlex abstract re-fetched (is_retracted false, 10 citing works); the open PDF downloaded from jogh.org (13 pages) and every locator opened: about 75,600 country-days (p. 3); 50, 30 and 27 countries by income (p. 4); four location types, parks and residences left out (p. 3); random effects for mobility, fixed effects for case growth, Gelbach decomposition (p. 3); robustness list (pp. 4-5); 39,450 post-vaccination country-days (p. 8); 0.28 points, CI -0.43 to -0.13 (p. 7); limits (p. 10) and no causal inference (p. 11). Abstract figures 1.4 to 4.3, 7.9 (5.3 to 10.5), 19.2 (15.1 to 23.2), 33.4%, 26.4%, 15.4% match. The stringency control is confirmed (PDF p. 4 and the mobility table, p. 6)."
    - "Grade-relevant: primary observational panel; the authors' own causal disclaimer is stated; the confound with reopening and fatigue is stated fairly. Seven-word overlaps with the abstract are the title and data-source names only. No trading advice."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "- Data: Google COVID-19 Community Mobility Reports, the Oxford COVID-19 Government Response"
      after: "- Data: World Development Indicators, Our World in Data, Oxford COVID-19 Government"
    - before: "in four location types: retail and recreation, transit stations, grocery stores and"
      after: "in four location types: workplaces, retail and recreation, transit stations, and grocery"
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- In lower-income countries the rise was larger, up to 7.9 points"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; one shared run of 7 tokens remains, a confidence interval (number string)."
redteam_fix_r1: {date: 2026-12-26, changed: "A one-member independence group that contradicted the label on the overlapping note is cleared, and the prose now states exactly which public data sources the two notes share and that they share no author; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. Author lists of this paper and of Petherick 2021 (10.1038/s41562-021-01181-x) opened at Crossref and OpenAlex: no shared author. Petherick abstract opened at Europe PMC: self-report from 14 countries, mobility and policy data for 124 countries, March to December 2020, so the overlap sentence is right. No other note carries the cleared group label, and no card or claim cites both notes (grep). Clearing the one-member group changes no unit count. 10 citing works in OpenAlex, as stated. Dependents line compared with grep. nature.com page of Petherick answered 503 and was not needed.", verdict: pass}
---
## Thesis
As COVID-19 vaccine coverage rose across countries, people went out more. That extra movement gave back part of what vaccination gained against case growth. The authors read this as risk compensation (the Peltzman effect): people take more risks when they feel protected.

## Method
- Records opened on 2026-12-14: Crossref (in verified_via; published 7 April 2023). OpenAlex (`https://api.openalex.org/works/doi:10.7189/jogh.13.06009`) for the abstract. The open-access PDF at `https://jogh.org/wp-content/uploads/2023/04/jogh-13-06009n.pdf` (13 pages) for methods and limitations. Page numbers below are that PDF's pages.
- Design: an observational country-day panel of 107 countries from 15 February 2020 to 6 February 2022, about 75,600 country-days (p. 3; Abstract). 50 high-income, 30 upper-middle-income and 27 lower-middle-income countries (p. 4).
- Data: World Development Indicators, Our World in Data, Oxford COVID-19 Government Response Tracker and Google COVID-19 Community Mobility Reports (Abstract).
- Outcome: daily mobility against a pre-pandemic baseline in four location types: workplaces, retail and recreation, transit stations, and grocery stores and pharmacies. Parks and residences were left out (p. 3).
- Models: country random effects for mobility. A separate case-growth model with country fixed effects used only post-vaccination data, about 39,450 country-days (p. 3 and p. 8). A Gelbach decomposition estimated how much of the vaccine coefficient on case growth is offset once mobility is added (p. 3).
- Robustness: country fixed effects, 7-day moving averages, a 7-day lag on coverage, instrumental variables for coverage, and booster terms (pp. 4-5).

## Key findings
From the abstract, checked against the PDF (p. 1, p. 6, p. 9):
- Each 10-percentage-point rise in vaccine coverage went with a 1.4 to 4.3 percentage-point rise in mobility, depending on location type (P < 0.001).
- In lower-income countries the rise was larger, up to 7.9 points (95% CI 5.3 to 10.5). It was also larger early in rollouts, up to 19.2 points (95% CI 15.1 to 23.2).
- This vaccination-linked mobility cut the vaccine's measured effect on case growth by 33.4% for retail and recreation, 26.4% for transit stations and 15.4% for grocery stores and pharmacies.
- In the base model without mobility, a 10-point rise in effective coverage went with a 0.28-point fall in the daily case growth rate (95% CI -0.43 to -0.13) (p. 7).
- The authors conclude that the extra mobility weakened the vaccine's effect on case growth but did not cancel it.

## Replication and critique
- No retraction: OpenAlex `is_retracted` is false and Crossref shows no update relation (checked 2026-12-14). Ten citing works are listed in OpenAlex. None found is a comment or rebuttal.
- The authors list the limits themselves (p. 10). Google mobility data cover only people who turned on location history, so children and older adults are under-represented. There are no individual data, so vaccinated and unvaccinated people cannot be told apart. The extra mobility may be a spillover onto the unvaccinated rather than compensation by the vaccinated. Confounding remains despite the controls and an instrument. Country reporting was not harmonized. The authors state the design cannot support causal claims (p. 11).
- A key confound: governments eased restrictions as coverage rose. The model controls for the stringency index, but timing of reopening, seasonality and fatigue all move with coverage.
- Data overlap. [[petherick-2021-pandemic-fatigue-adherence]] uses two of the same public sources, Google mobility reports and the Oxford policy tracker, for the period up to December 2020; its main outcome is survey self-report in 14 countries. The two notes share no author. That note's `oxcgrt` group marks the team that built the tracker, which this team is not part of. This note carried a group label of its own that no other note used; it is cleared, because a one-member group counts nothing. As of 2026-12-26 no card or claim cites both notes. If one ever does, count the 2020 mobility evidence once.

## What it changes in the map
- Cross-country evidence that protective behaviour fell as vaccine coverage rose in 2021. This fits risk compensation, but it is also consistent with reopening and fatigue.
- Behaviour weakens a technical fix but does not reverse it: about a third of the effect was lost in the location type hit hardest.
- It answers the open item in [[frontier-pandemic-collective-behaviour]] on whether adherence kept falling after vaccines arrived. It did, at the level of country mobility.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-pandemic-collective-behaviour]]`, `[[review]]`; other notes: `[[sulemana-2023-pandemic-fatigue-japan]]`.
