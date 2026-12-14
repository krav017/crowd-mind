---
id: simchon-2024-ai-political-microtargeting
type: source-note
title: "The persuasive effects of political microtargeting in the age of generative artificial intelligence"
authors: ["Simchon, Almog", "Edwards, Matthew", "Lewandowsky, Stephan"]
year: 2024
venue: "PNAS Nexus, 3(2), pgae035"
doi_or_url: 10.1093/pnasnexus/pgae035
verified: true
verified_via: https://api.crossref.org/works/10.1093/pnasnexus/pgae035
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: lewandowsky-bristol
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
critscan_fix:
  date: 2026-12-14
  found: "PNAS letter exchange read in full at Europe PMC (PMC11513910, PMC11513937). Teeny and Matz (doi 10.1073/pnas.2418005121) cite this paper as support for AI-enhanced personalization. The Hackenburg and Margetts reply (doi 10.1073/pnas.2418817121, its reference 11) names this paper among studies that, unlike theirs, did not measure attitude change directly in a large randomized experiment with many targeting attributes."
  changed: "Replication and critique now records the exchange and the design objection. Findings unchanged. Status lowered to draft for skeptic re-check."
  resolved: "2026-12-14, skeptic, verdict minor. Both letters re-read in full through the Europe PMC full-text service. Teeny and Matz cite this paper as their reference 7; the reply lists it as reference 11 in its design contrast and does not reanalyse it. Both match the note. Crossref update filter and OpenAlex is_retracted re-checked for the DOI: nothing. Fixed in place: the first retraction line given a searched list."
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record re-opened 2026-12-13 at Crossref (PNAS Nexus 3(2), pgae035, three authors) and OpenAlex abstract: studies 1a and 1b tailored ads beat non-tailored, studies 2a and 2b automatic generation and validation feasible, no numbers. All match. Critique search found a same-group follow-up, Carrella, Simchon, Edwards and Lewandowsky 2025 (10.1038/s44271-025-00188-8): targeting advantage in three studies (N = 666, 432, 669) persisted despite warnings. Same lab group, so not independent confirmation; librarian may add it."
---
## Thesis
Political ads matched to a reader's personality persuade better than unmatched ads, and a language model can write and check such ads at scale with no human in the loop. The authors call the combination a possible manipulation machine.

## Method
Four studies. Studies 1a and 1b compared personality-tailored with non-tailored political ads. Studies 2a and 2b tested whether a generative model could produce and validate tailored ads automatically. Abstract read in the Crossref record and in OpenAlex (https://api.openalex.org/works/doi:10.1093/pnasnexus/pgae035). Crossref lists a PsyArXiv preprint (10.31234/osf.io/62kxq). Full text not read; sample sizes and effect sizes are not given here.

## Key findings
From the abstract:
- Ads tailored to personality were more effective than non-tailored ads (studies 1a and 1b).
- Automatic generation and validation of tailored ads at scale was feasible (studies 2a and 2b).
- No numbers are in the abstract.

## Replication and critique
No retraction or correction (searched: Crossref update relations and OpenAlex `is_retracted` field for the DOI, 2026-12-14). Independent of [[matz-2024-generative-ai-personalized-persuasion]], which finds a similar matching gain. Against it: [[hackenburg-2024-llm-microtargeting]] found little extra gain from microtargeting with model-written messages. The outcome is rated persuasiveness of single ads in a study, not votes. This paper was drawn into a PNAS exchange on [[hackenburg-2024-llm-microtargeting]] (PNAS 121(43), 17 October 2024; both letters read in full at Europe PMC). Teeny and Matz (doi 10.1073/pnas.2418005121) cite it as support for AI-enhanced personalization. In reply, Hackenburg and Margetts (doi 10.1073/pnas.2418817121, their reference 11) list it among cited studies that, unlike theirs, did not measure attitude change directly in a large randomized experiment that targeted many attributes. The reply does not reanalyse this paper's data. No other comment or reply was found (searched: Crossref and OpenAlex records, OpenAlex citing-work titles, OpenAlex search "Simchon microtargeting" with comment, reply or critique, 2026-12-14). Lewandowsky also co-authored [[lewandowsky-2019-science-by-social-media]]; the two share a lab group.

## What it changes in the map
It supports the claim that AI makes personality targeting cheap. It does not show that it changes behaviour at the ballot box.

## Cards that depend on it
AI microtargeting. Personalized persuasion. Detection of automated influence campaigns.
