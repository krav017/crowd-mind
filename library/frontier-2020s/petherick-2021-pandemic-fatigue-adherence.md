---
id: petherick-2021-pandemic-fatigue-adherence
type: source-note
title: "A worldwide assessment of changes in adherence to COVID-19 protective behaviours and hypothesized pandemic fatigue"
authors: ["Petherick, Anna", "Goldszmidt, Rafael", "Andrade, Eduardo B.", "Furst, Rodrigo", "Hale, Thomas", "Pott, Annalena", "Wood, Andrew"]
year: 2021
venue: "Nature Human Behaviour, 5(9), 1145-1160"
doi_or_url: https://doi.org/10.1038/s41562-021-01181-x
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41562-021-01181-x
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: oxcgrt
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
redteam_r6:
  date: 2026-12-19
  verdict: minor
  auditor: skeptic
  opened:
    - "Crossref and OpenAlex records for 10.1038/s41562-021-01181-x re-fetched: Nature Human Behaviour 5(9), pages 1145-1160, published 3 August 2021, seven authors; no update relation on Crossref; is_retracted false."
    - "Full article at nature.com re-opened. Every number in Method and Key findings was found in the article text: 14 countries, 238,797 responses, 1 April to 24 November 2020, 124 mobility countries, 50 World Values Survey countries, and each estimate and interval in Key findings."
    - "Later replies and critiques: titles of the 483 OpenAlex citing works screened for comment, reply, matters arising, replication, reanalysis, correction and retraction. None is aimed at this paper."
    - "evidence_type primary-study fits an observational multi-country study. The oxcgrt independence group is justified by the shared author and data source."
    - "Citing files checked: frontier/frontier-pandemic-collective-behaviour.md (Suspected and Unknown), frontier/review.md section 1 and ledger/claims/trust-migration-from-institutions-to-in-groups.md carry, between them, the 14 countries, 238,797 responses, 124 mobility countries, the fall of about 15% with a partial rebound, the mask rise, the trust moderator and the unseparated causes. All match."
  fixes:
    - "Key findings, first bullet: one phrase of numbers and scale words ran seven words in common with the article. Reordered; no number changed."
review:
  verdict: minor
  date: 2026-12-13
  notes:
    - "skeptic check (work run 2026-12-14 UTC): Crossref and OpenAlex records (not retracted) and the full article at nature.com opened. Every number matches the article: 14 countries, 238,797 responses, 1 April to 24 November 2020, 124 mobility countries, 50 WVS countries; -0.68 (-0.74 to -0.62) and -0.54 at 150-180 days, 0.54 and 0.46 at 210-240 days; 6.80 and 19.3 points; 15% and 0.76 s.d., 12% and 0.61 with controls; 44% and 46%; rebounds 18%, 15%, 19% and 5%, 7%, 13%; masks 0.73 and 0.99; 15.5 points (-19.34 to -11.55) at 180-210 days. The three follow-up abstracts (Delussu 2022, Brankston 2022, Rikani 2026) re-opened at OpenAlex and match. Fixed in place: the institutional-trust null holds for the index and each item except trust in courts, which showed a small slowing; now said. Critique search (OpenAlex citing works, 494, titles with comment, reply, critique, matters arising, reanalysis, replication, correction, retraction): none. No close wording beyond country lists."
---
## Thesis
Adherence to costly protective behaviours did fall over 2020, but not in the simple straight-line way the "pandemic fatigue" story predicts. Physical distancing dropped, the drop slowed, and then it partly recovered. Mask wearing, which is cheap and becomes habit, rose steadily. Countries with high trust between strangers saw a smaller drop.

## Method
Records opened on 2026-12-13:
- the Crossref record: Nature Human Behaviour volume 5, issue 9, pages 1145 to 1160, published 3 August 2021, no update or retraction notice;
- the OpenAlex record (`is_retracted` false; PMID 34345009);
- the Europe PMC abstract;
- the full article at https://www.nature.com/articles/s41562-021-01181-x.

The study is observational and covers the pre-vaccine period up to December 2020. It uses three datasets:
- Self-reports: the ICL-YouGov repeated cross-section surveys in 14 countries, 1 April to 24 November 2020, 238,797 responses (Results; Methods, Data). The 14 countries are Canada, Denmark, Finland, France, Germany, Italy, Japan, the Netherlands, Norway, Singapore, South Korea, Spain, Sweden and the United Kingdom.
- Google mobility data for 124 countries.
- Policy strength from the Oxford COVID-19 Government Response Tracker (OxCGRT).

Time is counted from each country's first required closure or containment measure. The baseline is the first 30 days.

Multi-level mixed models control for policy strength. Residual models assign shared variance to policy. Extra controls in some models: death trends, Google searches for "COVID" and temperature. Trust moderators come from the World Values Survey for 50 countries.

## Key findings
From the opened article; brackets give 95% intervals.
- Distancing in self-reports, from baseline to 150 to 180 days: avoiding gatherings fell by 0.68 points [−0.74 to −0.62] and avoiding going out by 0.54 points; the survey scale has five points. By 210 to 240 days the net falls were smaller, at 0.54 and 0.46 points, because of a rebound around October and November (Results, Presence and patterns).
- Mobility data showed the same U shape. Time at home fell 6.80 percentage points relative to baseline at 150 to 180 days, and retail and recreation visits rose 19.3 points (same section).
- Size of the decline: self-reported distancing fell 15%, or 0.76 standard deviations, from baseline to its low point; with controls the figures were 12% and 0.61 SD. The mobility measures fell 44% and 46% of baseline adherence (same section).
- The rebounds were small: 18%, 15% and 19% of the prior declines, and 5%, 7% and 13% with controls (same section).
- Mask wearing rose 0.73 points by 150 to 180 days and 0.99 points by 210 to 240 days, beyond what policy strength predicted (same section).
- The decline appeared in every income group and region tested. It was steepest in Europe and in high-income countries. A rebound appeared for some groups but not for lower-middle-income countries (Results, Regions and income levels).
- The decline appeared in every gender, age, household and employment group. Starting levels differed: older people, women and people with chronic illness began higher (Results, Individual-level moderators).
- Institutional trust did not moderate the decline. That holds for the index and for each item in it except trust in courts, which showed a small slowing of the decline (Results, Trust as a moderator).
- Interpersonal trust did. In countries below the median, retail and recreation adherence was 15.5 percentage points lower at 180 to 210 days than in high-trust countries [−19.34 to −11.55] (same section).
- The authors say they cannot separate causes (Discussion). Candidates they discuss are economic cost, shifting risk perception, changes in enforcement, and psychological fatigue. The cheap-versus-costly contrast and the similar pattern across income groups argue against a purely economic or purely risk-driven account.

## Replication and critique
- No retraction, correction or matters-arising found on Crossref, OpenAlex or the article page on 2026-12-13.
- The authors state that the design is observational and cannot show causes (Results; Discussion). They also note that the survey panels may under-represent hard-to-reach groups (Methods).
- Hard limits of the design:
  - The self-report sample covers 14 countries, most of them in Europe and East Asia, so country-level comparisons rely on mobility data.
  - Mobility is a proxy for distancing, not a direct measure of it.
  - Coverage stops in late 2020.
- Independent follow-ups, with abstracts read at OpenAlex on 2026-12-13; none has a note:
  - An Italian regional study found adherence waned, and waned faster under the strictest tier (Delussu, Tizzoni and Gauvin 2022, PLOS Digital Health, doi 10.1371/journal.pdig.0000035).
  - A five-wave Canadian survey of 1,030 adults per wave, June to November 2020, found no change in precautions once stringency and case counts were controlled (Brankston and colleagues 2022, Preventive Medicine Reports, doi 10.1016/j.pmedr.2022.101993).
  - A six-region mobility study found that responses faded fastest with time spent under one tier, and recovered when short restrictions were reintroduced after relaxation. Its authors say this fits fatigue but also other explanations (Rikani and colleagues 2026, PNAS, doi 10.1073/pnas.2533284123).
- The literature therefore agrees that distancing waned in 2020. It disagrees on whether the waning survives controls in every setting, and on its cause.
- Shared authorship: Thomas Hale is first author of the OxCGRT database paper that the article cites as its policy source (reference 1). Studies built on OxCGRT data by the same team should share the `oxcgrt` independence group.

## What it changes in the map
- The pandemic adherence item: in 2020, decay of costly distancing behaviour is shown across many countries, with a U shape. Rising adoption of cheap habits such as masks is shown too. Why distancing decayed is still unknown.
- The word "fatigue" is a label for the pattern, not a tested mechanism.
- Trust: interpersonal trust, not trust in institutions, went with a smaller decline. This is relevant to claims about institutional trust and compliance.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[trust-migration-from-institutions-to-in-groups]]`; frontier: `[[frontier-pandemic-collective-behaviour]]`, `[[review]]`; other notes: `[[liang-2023-vaccine-mobility-107-countries]]`.

Collective compliance with public-health rules; institutional trust; social norms. Frontier file: [[frontier-pandemic-collective-behaviour]].
