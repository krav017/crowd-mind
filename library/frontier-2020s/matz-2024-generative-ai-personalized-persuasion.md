---
id: matz-2024-generative-ai-personalized-persuasion
type: source-note
title: "The potential of generative AI for personalized persuasion at scale"
authors: ["Matz, S. C.", "Teeny, J. D.", "Vaid, S. S.", "Peters, H.", "Harari, G. M.", "Cerf, M."]
year: 2024
venue: "Scientific Reports, 14, article 4692"
doi_or_url: 10.1038/s41598-024-53755-0
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41598-024-53755-0
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
critscan_fix:
  date: 2026-12-14
  found: "PNAS letter exchange read in full at Europe PMC (PMC11513910, PMC11513937). Teeny and Matz (doi 10.1073/pnas.2418005121), two authors of this paper, cite it as evidence for AI-enhanced personalization. The Hackenburg and Margetts reply (doi 10.1073/pnas.2418817121) names this paper among studies that, unlike theirs, did not measure attitude change directly in a large randomized experiment with many targeting attributes."
  changed: "Replication and critique now records the exchange and the design objection raised against this paper. Findings unchanged. Status lowered to draft for skeptic re-check."
  resolved: "2026-12-14, skeptic, verdict minor. Both letters re-read in full through the Europe PMC full-text service. Teeny and Matz cite this paper as their reference 6 among parallel studies supporting AI-enhanced personalization; the Hackenburg and Margetts reply lists it as reference 10 in its design contrast (direct attitude measure, large sample, many attributes) and does not reanalyse it. Both match the note. Crossref update filter and OpenAlex is_retracted re-checked: nothing. Fixed in place: the Teeny and Matz argument restated as conditions (perceptible, trait that matters) rather than 'only when'; retraction line given a searched list."
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record re-opened 2026-12-13 at Crossref (Scientific Reports 14, 4692, six authors) and OpenAlex abstract: four studies, seven sub-studies, N = 1,788, matched beat unmatched across domains and profile types from a short prompt, no effect sizes. All match. Critique search: a PNAS exchange on measuring personalized persuasion exists (Teeny and Matz letter; Hackenburg and Margetts reply, 10.1073/pnas.2418817121); it concerns the Hackenburg 2024 study, not a failure of this one. Librarian may add it under Replication and critique."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
A chatbot given a one-line description of a target trait writes messages that persuade people with that trait better than generic messages. That makes psychological targeting cheap to scale.

## Method
Four studies, split into seven sub-studies; 1,788 participants in total. ChatGPT wrote messages matched or not matched to a recipient's psychological profile. Profiles covered personality traits, political ideology and moral foundations. Domains covered consumer products and political appeals such as climate action. The model got only a short prompt that named or described the target dimension. Abstract read in the Crossref record and in OpenAlex (https://api.openalex.org/works/doi:10.1038/s41598-024-53755-0). Full text not read, so effect sizes per study are not given here.

## Key findings
From the abstract:
- Matched messages were significantly more persuasive than unmatched ones.
- This held across product and political domains and across the three kinds of profile.
- A single short prompt was enough to produce the matched versions.
- No effect sizes are in the abstract.

## Replication and critique
No retraction or correction (searched: Crossref update relations and OpenAlex `is_retracted` field for the DOI, 2026-12-14). Independent of [[simchon-2024-ai-political-microtargeting]], which reaches a similar result with another team. Both test single static messages in online samples with stated or inferred profiles, not real ad delivery. Against it: [[hackenburg-2024-llm-microtargeting]] also tested static model-written messages and found no significant gain from microtargeting on political attributes, and [[hackenburg-2025-levers-political-persuasion]] found personalization a weak lever in dialogue. Matz matched on psychological traits, Hackenburg mostly on demographic and political attributes, which may explain part of the gap. The conflict is unresolved.

The two camps argued it out in PNAS 121(43), 17 October 2024; both letters were read in full at Europe PMC. Teeny and Matz (doi 10.1073/pnas.2418005121; Teeny and Matz are both authors of this paper) cite this study as evidence that generative AI can make personalized persuasion work. They argue that tailoring needs to be perceptible to the reader and to target a trait that matters to that reader. In reply, Hackenburg and Margetts (doi 10.1073/pnas.2418817121, reference 10 of their letter) list this paper among cited studies that, unlike theirs, did not measure attitude change directly in a large randomized experiment that targeted many attributes. The reply does not reanalyse this paper's data. The objection is about outcome and design, and this note has not checked it against the full text (searched: Crossref and OpenAlex records, OpenAlex citing-work titles, OpenAlex search "Matz personalized persuasion" with comment, reply or critique, 2026-12-14).

## What it changes in the map
It is one of two independent results showing a matching gain from model-written messages. It keeps the question of AI microtargeting open rather than closed.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; other notes: `[[hackenburg-2024-llm-microtargeting]]`, `[[simchon-2024-ai-political-microtargeting]]`.

Personalized persuasion. AI microtargeting. Message-person fit.
