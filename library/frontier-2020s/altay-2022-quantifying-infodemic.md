---
id: altay-2022-quantifying-infodemic
type: source-note
title: "Quantifying the \"infodemic\": People turned to trustworthy news outlets during the 2020 coronavirus pandemic"
authors: ["Altay, Sacha", "Nielsen, Rasmus Kleis", "Fletcher, Richard"]
year: 2022
venue: "Journal of Quantitative Description: Digital Media, 2"
doi_or_url: 10.51685/jqd.2022.020
verified: true
verified_via: https://api.crossref.org/works/10.51685/jqd.2022.020
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
redteam_round4:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 4, part B (seed 20261220), from scratch"
  checked:
    - "Crossref and OpenAlex re-opened for doi 10.51685/jqd.2022.020: title, three authors (Altay, Nielsen, Fletcher), Journal of Quantitative Description: Digital Media volume 2, 26 August 2022; no update relations; is_retracted false."
    - "Every number checked against the abstract: 905 billion visits; 54 billion Facebook engagements; four countries; 2017 to 2021; 2.3% and 14.0%; 1.4% and 6.8%; UK pattern on Facebook. All match. evidence_type primary-study is right."
    - "Citing works scanned for comment, reply, critique, replication and erratum: none of this paper. Oswald and Munzert 2026 (doi 10.51685/jqd.2026.006, abstract opened) find untrustworthy sources under 1% of German desktop diets in 2017 and 2024, consistent with the note."
  fixes:
    - "verified_via was an OpenAlex title search URL; replaced with the Crossref DOI record opened today, verified_on 2026-12-14."
    - "The two share lines repeated the abstract's 7-word runs ('of web traffic and 14.0% of Facebook engagement'); reworded, numbers unchanged."
    - "'No retraction (OpenAlex)' now gives its searched list."
redteam_r7:
  date: '2026-12-20'
  auditor: skeptic
  part: gate 5 red-team round 7, part C
  verdict: pass
  opened:
  - Crossref and OpenAlex records re-fetched; no update notice, is_retracted false; abstract numbers match Key findings.
  - '121 citing works screened by title: no critique, replication or reply that changes what the note supports.'
  - '7-word shingle check against the abstract: no overlap. Citing files use the figures as the note gives them.'
  fixes:
  - last_checked moved from 2026-12-14 to 2026-12-20.
---
## Thesis
When the pandemic raised demand for news, the extra attention went mostly to trustworthy outlets. Untrustworthy outlets stayed a small part of web traffic and a larger but still minority part of Facebook engagement.

## Method
Descriptive comparative analysis of news outlets in the United States, United Kingdom, France and Germany from 2017 to 2021. The abstract reports an estimated 905 billion desktop and mobile visits and 54 billion Facebook engagements. Outlets were classed by trustworthiness. Record and abstract opened on OpenAlex.

## Key findings
- Online news consumption rose in 2020, and trustworthy outlets gained the most web traffic.
- On Facebook, trustworthy outlets gained most in the United Kingdom; elsewhere both kinds gained.
- Untrustworthy outlets: 2.3% of all web visits and 14.0% of Facebook engagement.
- Outlets that often publish false content: 1.4% of web visits and 6.8% of Facebook engagement.

## Replication and critique
No retraction or correction (searched: OpenAlex `is_retracted` field, Crossref update relations for the DOI, and OpenAlex titles of citing works for comment, reply, critique, replication and erratum, 2026-12-14). The measure is outlet-level, so false items from trustworthy outlets and true items from untrustworthy ones are miscounted. It covers news outlets only, not posts by individuals, groups or video channels. The Facebook share is several times the web share, which shows that the platform measured changes the answer. It agrees with [[allen-2020-fake-news-ecosystem]] on low overall prevalence.

## What it changes in the map
It gives verified shares for untrustworthy news in four countries, and shows the share is higher in social engagement than in browsing.

## Cards that depend on it
Exposure concentration. Rumor and misinformation cascades, see also [[cinelli-2020-covid-infodemic]].
