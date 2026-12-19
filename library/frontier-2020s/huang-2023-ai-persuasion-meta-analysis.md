---
id: huang-2023-ai-persuasion-meta-analysis
type: source-note
title: "Is artificial intelligence more persuasive than humans? A meta-analysis"
authors: ["Huang, Guanxiong", "Wang, Sai"]
year: 2023
venue: "Journal of Communication, 73(6), 552-562"
doi_or_url: 10.1093/joc/jqad024
verified: true
verified_via: https://api.crossref.org/works/10.1093/joc/jqad024
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "red-team 2026-12-13: reworded three passages that tracked the abstract"
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
    - "removed an untraceable statement that many pooled studies were label-only designs; the abstract does not give that share"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "Each study compared AI and human agency on persuasion outcomes: perceptions, attitudes,"
      after: "Each study compared human and AI agency on outcomes of persuasion: perceptions,"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
Across experiments that compare an AI source with a human source, the two persuade about equally.

## Method
A meta-analysis of 121 randomized experiments, total N = 53,977. Each study compared human and AI agency on outcomes of persuasion: perceptions, attitudes, intentions and behaviours. The AI agents filled many roles; the abstract names assistants, journalists and doctors as examples. Abstract read at Crossref.

## Key findings
- Pooled over all outcomes, AI and human sources persuaded equally.
- On behavioural intentions alone, humans did better than AI.
- No significant difference for perceptions, attitudes or actual behaviour.
- Results varied by the AI's role, direction of communication, setting and demographics.

## Replication and critique
No correction listed at Crossref (checked 2026-12-13). The scope is the main limit. The paper went online in August 2023, so its studies mostly predate current large language models. A comparison of agents in such roles tests who the source is said to be, not the writing ability of a language model. How many of the 121 experiments used a label-only design was not read. The paper is therefore weak evidence about what GPT-4-class systems can do. The later meta-analysis restricted to language models, [[holbling-2025-llm-persuasion-meta-analysis]], reaches the same parity conclusion from 7 studies.

## What it changes in the map
It sets the base rate: people do not discount a message much for coming from a machine. That removes one expected brake on AI persuasion.

## Cards that depend on it
LLM versus human persuasion. Source credibility of machines. Attitude versus intention versus behaviour outcomes.
