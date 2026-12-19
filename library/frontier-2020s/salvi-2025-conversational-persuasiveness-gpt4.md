---
id: salvi-2025-conversational-persuasiveness-gpt4
type: source-note
title: "On the conversational persuasiveness of GPT-4"
authors: ["Salvi, Francesco", "Horta Ribeiro, Manoel", "Gallotti, Riccardo", "West, Robert"]
year: 2025
venue: "Nature Human Behaviour, 9(8), 1645-1653"
doi_or_url: 10.1038/s41562-025-02194-6
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41562-025-02194-6
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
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
    - before: "topic of low, medium or high opinion strength."
      after: "topic whose opinion strength was low, medium or high."
    - before: "... in the odds of higher post-debate agreement, 95% confidence interval +26.0% to"
      after: "... in the odds that post-debate agreement was higher, with a 95% confidence"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
In short live debates, GPT-4 given basic personal data about its opponent out-persuades a human debater.

## Method
A preregistered experiment, N = 900. Participants held short multi-round debates and were assigned to one of 12 cells in a 2 x 2 x 3 design: human or GPT-4 opponent; opponent with or without the participant's sociodemographic data; topic whose opinion strength was low, medium or high. The outcome was agreement after the debate. Abstract read at Crossref and OpenAlex.

## Key findings
- Where the AI and human were not equally persuasive, personalized GPT-4 was the more persuasive side 64.4% of the time.
- That equals an 81.2% rise in the odds that post-debate agreement was higher, with a 95% confidence interval of +26.0% to +160.7%.
- The interval is wide: the effect is clearly positive but poorly sized.

## Replication and critique
An Author Correction appeared on 3 September 2026 (10.1038/s41562-026-02588-0, abstract read at OpenAlex). The original text said personalized GPT-4 beat plain GPT-4 at P = 0.04. That came from a calculation error. The corrected contrast is +48.7%, interval -2.9% to +127.6%, P = 0.07: not significant. The authors now say the study cannot establish that personalization adds anything beyond GPT-4's general ability. The advantage over humans stands. That fits [[hackenburg-2024-llm-microtargeting]], which found no gain from tailoring. Human debaters were ordinary participants, not trained persuaders, and 900 people spread over 12 cells leaves each cell small. The meta-analysis in [[holbling-2025-llm-persuasion-meta-analysis]] finds no overall LLM advantage.

## What it changes in the map
It is the headline study behind the idea that AI beats humans in debate. After correction, its safe reading is narrower: one model, with personal data, beat untrained people in one format.

## Cards that depend on it
LLM versus human persuasion. Personalization and microtargeting. Corrected-result flags.
