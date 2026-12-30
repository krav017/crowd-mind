---
id: liu-2025-youtube-filter-bubble
type: source-note
title: "Short-term exposure to filter-bubble recommendation systems has limited polarization effects: Naturalistic experiments on YouTube"
authors: ["Liu, Naijia", "Hu, Xinlan Emily", "Savas, Yasemin", "Baum, Matthew A.", "Berinsky, Adam J.", "Chaney, Allison J. B.", "Lucas, Christopher", "Mariman, Rei", "de Benedictis-Kessner, Justin", "Guess, Andrew M.", "Knox, Dean", "Stewart, Brandon M."]
year: 2025
venue: "Proceedings of the National Academy of Sciences, 122(8), e2318127122"
doi_or_url: 10.1073/pnas.2318127122
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2318127122
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: minor
  date: 2026-12-13
  checks:
    - "Record re-fetched at Crossref (12 authors, PNAS 122(8) e2318127122, online 18 February 2025, CC BY, no update notice) and OpenAlex (is_retracted false). Abstract matches: nearly 9,000 participants, over 130,000 recommendations, 31,000 interactions."
    - "Full text re-opened at PMC11874454 via NCBI efetch. Checked at location: recruited samples 2,583, 2,442, 2,826 and 1,032 (Additional Recruitment); preanalysis-plan wording (Experimental Design); MDE 0.02 to 0.04 (Results opening); 6 and 12 percentage points, 0.03 for Study 3 conservatives, 0.04 upper bound for Study 1 conservatives (3.1); 7.3 and 4.9 minutes against 23 minutes, 0.05 for Study 3 moderates (3.2); seed effect (3.3); rabbit-hole null (3.4)."
    - "Retraction and comment search: 64 citing works in OpenAlex screened by title; no comment, reply, reanalysis or failed replication."
    - "Close wording: no 7-word run shared with the abstract or the full text. One quote, under 15 words."
  fixes:
    - "Start dates were ambiguous ('Studies started June 2021, April 2022 and May 2024'); the text gives Study 1 June 2021, Studies 2 and 3 April 2022, Study 4 May 2024. Reworded."
    - "Added the analytic sample sizes after exclusions (1,650, 1,679, 2,715; Additional Recruitment), so recruited counts are not read as analysed counts."
    - "Locator for the limits corrected: the ethics trade-off in choosing issues is in Experimental Design (Policy Issues), and the liberal skew is in Results 3.2, not Materials and Methods."
---
## Thesis
Slanting real YouTube recommendations toward one side changes which videos people pick, but in the short term it barely moves their policy views. The authors argue that the burden of proof now sits with claims that recommendation algorithms polarize.

## Method
Four randomized experiments on a purpose-built video site that looks like YouTube and serves real YouTube videos and real YouTube recommendations. Topics: gun control (Study 1) and the minimum wage (Studies 2 to 4). In Studies 1 to 3, people watched a seed video and then chose up to four more from sets of four recommendations. The set was either balanced (two matching the previous video's side, two opposing) or slanted (three matching, one opposing). Ideologues saw a seed from their own side; moderates got a randomly assigned liberal or conservative seed. Attitudes were surveyed about a week before and right after the session. Study 4 tested the rabbit-hole version: a fixed sequence of videos that either stayed at the same extremity or grew more extreme, in one survey wave, with no choice.

Samples (Materials and Methods, Additional Recruitment): Study 1, 2,583 people on MTurk via CloudResearch; Study 2, 2,442 on MTurk; Study 3, 2,826 from YouGov; Study 4, 1,032 on MTurk. Analysed samples after exclusions: Study 1, 1,650; Study 2, 1,679; Study 3, 2,715 (Additional Recruitment). All in the United States. Start dates: June 2021 for Study 1, April 2022 for Studies 2 and 3, May 2024 for Study 4 (Experimental Design). Analyses control for pretreatment attitudes and demographics "per our preanalysis plan" (Results), with corrections for multiple testing.

Sources opened on 2026-12-13. Record: Crossref (above): 12 authors, PNAS 122(8), e2318127122, 18 February 2025, CC BY, no update notice. Abstract: OpenAlex, https://api.openalex.org/works/doi:10.1073/pnas.2318127122 (is_retracted false). Full text: PMC11874454, read through https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11874454.

## Key findings
- Nearly 9,000 participants in total, about 130,000 altered recommendations and 31,000 user actions on the site (abstract).
- Slanted recommendations changed choices. Averaged over Studies 1 to 3, liberals on the slanted feed picked a 6 percentage point higher share of liberal videos, and conservatives a 12 point lower share, than those on the balanced feed (Results, section 3.1).
- Policy attitudes barely moved. Among ideologues, the only significant effect was in Study 3 for conservatives: 0.03 on the index, which runs from 0 to 1. The upper 95% bound for conservatives in Study 1 was 0.04 units (Results, section 3.1).
- Studies 1 to 3 had the power to detect effects of 0.02 to 0.04 on the 0 to 1 attitude index, after multiple-testing correction (Results, introduction).
- Moderates: slant changed choices and, in two cases, time on the platform (plus 7.3 minutes in one arm of Study 3, minus 4.9 in one arm of Study 1, against an average of 23 minutes). One attitude effect, 0.05 units, in Study 3 (Results, section 3.2).
- The randomly assigned seed video did move moderates slightly under the slanted feed, which the authors use to show the design could detect a persuasion effect (Results, section 3.3).
- Rabbit hole: increasing extremity had no effect on ideologues or moderates beyond the seed effect (Results, section 3.4).
- Affective polarization and media trust: nearly all effects indistinguishable from zero (Results, sections 3.1 and 3.2; full results in SI section 10, not opened).

## Replication and critique
No retraction (OpenAlex flag false; no Crossref update). Among 64 citing works in OpenAlex, none has a title marking it as a comment, reply or reanalysis (searched 2026-12-13).

Limits stated by the authors (Discussion; Experimental Design, Policy Issues; Results, section 3.2): one session, so months of exposure are not tested; two issues only, chosen partly to avoid ethically risky topics; online panel samples that skew liberal; a small, highly susceptible subgroup could be missed; YouTube may have changed since earlier critiques; supply of videos is held fixed. The authors themselves say that effects smaller than these may be impossible to detect in academic experiments of this kind. Andrew Guess is an author here and on the Meta 2020 election studies such as [[guess-2023-feed-algorithms]]; the data and platform differ, so this counts as separate evidence with one shared author.

## What it changes in the map
It is the cleanest test of the filter-bubble and rabbit-hole stories on a video platform: a real recommender, real videos, real choice, and large samples. Recommendations move behaviour (what is watched) but not, over one session, opinions. It sits with the Meta and X nulls on attitudes and against the narrow reranking effects in [[piccardi-2025-feed-reranking]]; the designs differ, because this study slants by side, not by hostility.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[affective-polarization]]`, `[[echo-chambers]]`, `[[engagement-ranking]]`; claims: `[[algorithms-drive-polarization]]`, `[[echo-chambers-enclose-most-users]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[frontier-movements-and-mobilization]]`, `[[hypothesis-network-level-feed-effects]]`, `[[review]]`; methods: `[[computational-social-science]]`; other notes: `[[haroon-2023-youtube-audit]]`.

[[engagement-ranking]], [[echo-chambers]], [[affective-polarization]].
