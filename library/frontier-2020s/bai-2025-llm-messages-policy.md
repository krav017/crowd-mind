---
id: bai-2025-llm-messages-policy
type: source-note
title: "LLM-generated messages can persuade humans on policy issues"
authors: ["Bai, Hui", "Voelkel, Jan G.", "Muldowney, Shane", "Eichstaedt, Johannes C.", "Willer, Robb"]
year: 2025
venue: "Nature Communications, 16(1), 6037"
doi_or_url: 10.1038/s41467-025-61345-5
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41467-025-61345-5
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "Policies included polarized ones: a carbon tax, paid parental leave and an"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_wording_p8: {date: 2026-12-20, runs: 3, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. One stored old wording replaced by a pointer: nothing to check.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Twin of the Hölbling fix: the sentence on the pooled estimate now says this paper is inside that pool, from the meta-analysis table opened today."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. The included-studies table of the meta-analysis opened at Europe PMC (PMC12705996): this paper is S_7, two of 12 effect sizes, n = 600 and n = 1,008, as the note now says; the abstract of this paper re-read. No run of 7 or more words shared with either.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "Method: the arms, sample sizes and topics of each study corrected from the open full text (PMC12215518); Key findings: the parity result scoped to Studies 1 and 2"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "full text PMC12215518 re-opened: four arms in Studies 1 and 2, two in Study 3; N = 1,203, 2,016 and 1,610; message picked from a set of five; topics of all three studies; all match", verdict: pass}
---
## Thesis
Openly available language models can write policy messages that change attitudes about as much as messages written by ordinary people.

## Method
The paper reports three experiments, all preregistered, with 4,829 people in total. Studies 1 and 2 (N = 1,203 and 2,016) had four arms: a persuasive message from a model, one that a lay human wrote, a model message that earlier participants had picked out of five (Human-in-the-Loop), and a neutral control message. Study 3 (N = 1,610) had only the model arm and the control arm. So the comparison of model with human rests on Studies 1 and 2, on two topics: a public smoking ban and an assault weapons ban. Study 3 gave each person one of four policies: a carbon tax, a larger child tax credit, paid parental leave or automatic voter registration. Participants also rated how they perceived the author. Abstract read at Crossref; design read in the open full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC12215518/, opened 2026-12-30).

## Key findings
- Model-written messages produced more attitude change than the neutral control.
- Model-written and lay-human messages were similarly effective (Studies 1 and 2, the only ones with a human arm).
- The routes differed. Model messages persuaded when the author seemed factual, logical and dispassionate. Human messages persuaded when the author seemed unique and original.

## Replication and critique
No correction listed at Crossref (checked 2026-12-13). The human benchmark is lay writers, not professional campaigners, so parity here means as good as an average person. The perception pathways are correlational. Effects are immediate survey responses. Independent of the Hackenburg and Salvi teams. The pooled estimate in [[holbling-2025-llm-persuasion-meta-analysis]] also shows no overall difference between models and humans, but it is not a separate check on this paper: two of the 12 effect sizes it pools come from this paper (n = 600 and n = 1,008; its table of included studies, opened at Europe PMC on 2026-12-26).

## What it changes in the map
It is one of the cleaner direct tests of parity for written messages. It supports parity with lay humans, not superiority over humans.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`; claims: `[[llms-persuade-as-well-as-humans]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; other notes: `[[holbling-2025-llm-persuasion-meta-analysis]]`, `[[stray-2026-prosocial-ranking-challenge]]`.

LLM versus human persuasion. Message persuasion on polarized issues. Cost of persuasion at scale.
