---
id: sulemana-2023-pandemic-fatigue-japan
type: source-note
title: "Pandemic Fatigue in Japan: Factors Affecting the Declining COVID-19 Preventive Measures"
authors: ["Sulemana, Abdul-Salam", "Lal, Sumeet", "Nguyen, Trinh Xuan Thi", "Khan, Mostafa Saidur Rahim", "Kadoya, Yoshihiko"]
year: 2023
venue: "Sustainability 15(7), article 6220"
doi_or_url: 10.3390/su15076220
verified: true
verified_via: https://api.openalex.org/works/doi:10.3390/su15076220
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: osaka-preference-parameters-study
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: minor
  date: 2026-12-14
  notes:
    - "skeptic check 2026-12-14: OpenAlex record re-fetched (title, five authors, Sustainability 15(7) 6220, published 2023-04-04, is_retracted false, 11 citing works) and abstract read; the MDPI article page opened and every locator checked: 2,046 and 1,990 observations, 1,580 combined (section 2.1); three 1-5 items and the binary decline flag (Table 1); median age 61 and 62 (section 3.1); means 4.6 to 4.3, 4.8 to 4.7, 4.3 to 4.1 (section 3.1; Table 2 gives 4.626, 4.322, 4.866, 4.754, 4.379, 4.125); 10%, 4% and 13% are the shares with the decline flag (Table 2 means 0.109, 0.044, 0.136); men for all three, financial satisfaction for hand hygiene, household size for masks, log assets for distancing, exercise against dropping hand hygiene (section 3.3); limits on self-report, unmeasured reasons such as medical advice, and two waves while emergency rules were relaxed (section 5); special issue on financial literacy and health behaviour (article page)."
    - "Fixed in place: one sentence shared an 8-word run with the abstract (regular exercisers and hand hygiene); reworded. No trading advice."
redteam_round3:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 3, part A (seed 20261219), from scratch"
  checked:
    - "OpenAlex (verified_via) re-opened: title, five authors, Sustainability 15(7) 6220, 4 April 2023, is_retracted false, 11 citing works. Crossref now returns the record (same fields, no update-to or updated-by)."
    - "MDPI article page re-opened and searched: 2046 and 1990 observations and 1580 combined (section 2.1); median age 61 and 62 (section 3.1); Table 2 means 4.626, 4.322, 4.866, 4.754, 4.379, 4.125 and decline shares 0.109, 0.044, 0.136; section 3.3 decline probit (men for all three, financial satisfaction for hand hygiene, household size for masks, log assets for distancing, exercise against dropping hand hygiene); section 5 limits (self-report, unmeasured medical reasons, two waves while emergency rules were relaxed); special issue on financial literacy and rational health behaviour. All match."
    - "Critique search: all 11 OpenAlex citing works listed by title (cites:W4362614886); none is a comment, reply, critique or replication. The 2024 systematic review (doi 10.46234/ccdcw2024.068) confirmed at Crossref. No later version on the MDPI page."
  fixes:
    - "Thesis shared a 7-word run with the abstract (the date span running into the next sentence); reworded."
---
## Thesis
In Japan, self-reported hand washing, mask wearing and social distancing all slipped from January 2021 to January 2022. Men, people with more wealth or financial satisfaction, and larger households were more likely to drop a measure. Regular exercise went with a lower chance of giving up hand washing.

## Method
- Records opened on 2026-12-14: OpenAlex (in verified_via; published 4 April 2023) for the bibliographic record and abstract. The MDPI article page (`https://www.mdpi.com/2071-1050/15/7/6220`) for methods, results and limitations. The Crossref API returned an empty response for this DOI on two tries, so it was not used.
- Data: two January waves (2021 and 2022) of the Preference Parameters Study, a nationwide panel survey run by Osaka University's Institute of Social and Economic Research (section 2.1).
- Sample: 2,046 and 1,990 observations in the two waves, combined into about 1,580 after removing missing values (section 2.1). The median age was 61 in 2021 and 62 in 2022 (section 3.1), so the panel is older than the adult population.
- Measures: three self-report items, each on a 1-5 scale, about frequent hand washing, always masking outdoors, and keeping distance when talking (section 2.2). "Decline" is a binary flag for practising a measure in 2021 but not in 2022 (Table 1).
- Models: ordered probit for each year's level and probit for decline, with demographic, socioeconomic, health and lifestyle predictors (section 2.3).

## Key findings
- Mean scores fell from 4.6 to 4.3 out of 5 for hand hygiene, from 4.8 to 4.7 for masks, and from 4.3 to 4.1 for distancing (section 3.1).
- 10% of respondents dropped hand hygiene, 4% dropped mask wearing and 13% dropped distancing between the two waves (Abstract; section 3.1).
- Men were more likely to drop all three measures. Financial satisfaction predicted dropping hand hygiene, and log assets predicted dropping distancing. Larger households predicted dropping masks. Regular exercise predicted keeping hand hygiene (section 3.3; Abstract).
- Coefficients and marginal effects are in Table 8, which was not read in detail; no effect sizes are given here.

## Replication and critique
- No retraction: OpenAlex `is_retracted` is false (checked 2026-12-14). Eleven citing works are listed, including a 2024 systematic review of pandemic-fatigue definitions (doi 10.46234/ccdcw2024.068). None found is a critique.
- The authors list the limits (section 5). Measures are self-reported. Other reasons for dropping a measure, such as medical advice, were not captured. There are only two waves, both taken when state-of-emergency rules were being relaxed.
- Two time points cannot separate fatigue from changing rules, falling perceived risk or vaccination. The article calls the change "pandemic fatigue" but does not test fatigue directly.
- Ceiling effects: masks started at 4.8 out of 5, which leaves little room to measure a fall.
- The article is in a special issue on financial literacy and health behaviour, which may explain its focus on money variables.

## What it changes in the map
- A single-country, individual-level panel showing self-reported protective behaviour slipping in Japan through 2021. It complements country-level mobility evidence such as [[liang-2023-vaccine-mobility-107-countries]].
- Distancing dropped most and masks least. The article does not test why; a strong local masking norm is one possible reason, not a finding.
- Weak evidence: one survey, two waves, self-report, an older sample.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-pandemic-collective-behaviour]]`, `[[review]]`.

No pandemic-adherence card exists. Related: [[normative-conformity]]. Frontier: [[frontier-pandemic-collective-behaviour]].
