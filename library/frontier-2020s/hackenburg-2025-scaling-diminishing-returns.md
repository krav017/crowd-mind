---
id: hackenburg-2025-scaling-diminishing-returns
type: source-note
title: "Scaling language model size yields diminishing returns for single-message political persuasion"
authors: ["Hackenburg, Kobi", "Tappin, Ben M.", "Röttger, Paul", "Hale, Scott A.", "Bright, Jonathan", "Margetts, Helen"]
year: 2025
venue: "Proceedings of the National Academy of Sciences, 122(10), e2413443122"
doi_or_url: 10.1073/pnas.2413443122
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2413443122
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: hackenburg-oxford-aisi
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "The team generated 720 persuasive messages on 10 US political issues from"
      after: "The team used 24 language models, which span several orders of magnitude"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
Bigger models are not much more persuasive. For one-shot political messages, persuasiveness flattens quickly as model size grows.

## Method
The team used 24 language models, which span several orders of magnitude in size, to generate 720 persuasive messages across 10 US political issues. A randomized survey experiment with N = 25,982 estimated how persuasive each model's messages were. Abstract read at Crossref.

## Key findings
- Returns to size diminish sharply. Frontier models were only slightly more persuasive than models at least ten times smaller.
- After adjusting for task completion (coherent, on-topic text), the link between size and persuasiveness shrank toward zero and lost significance.
- Frontier models already hit the ceiling on task completion in this setting.
- The abstract opens by stating that models can now write political messages as persuasive as human-written ones, citing earlier work.

## Replication and critique
No correction listed at Crossref (checked 2026-12-13). The design covers static single messages. The same group's later dialogue study, [[hackenburg-2025-levers-political-persuasion]], found post-training and prompting matter more than scale, which is consistent. Size is a rough proxy for capability, and the newest models at publication were the largest tested, so the curve beyond them is extrapolated.

## What it changes in the map
It argues against a forecast of runaway persuasive power from scale alone. The ceiling for a written message looks close to what a competent human writer reaches.

## Cards that depend on it
LLM persuasion at scale. Forecasts of AI persuasion capability. Ceiling effects in message persuasion.
