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
shares_authors_with: [liu-2025-llm-incentivized-humans]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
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
      after: "topic whose opinion strength was low, medium or high."
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "... in the odds that post-debate agreement was higher, with a 95% confidence"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'fix-skeptic-ledger-handoffs, librarian item 1'
  opened:
  - 'https://api.crossref.org/works/10.1038/s41562-025-02194-6 (200): author list read; first author Francesco Salvi.'
  - 'http://export.arxiv.org/api/query?id_list=2505.09662 (200): author list read; 40 authors, second is Francesco Salvi.'
  - 'https://api.openalex.org/works?filter=author.id:A5084817430 (200): one author record lists both works.'
  changed:
  - 'Frontmatter: shares_authors_with set to liu-2025-llm-incentivized-humans (one shared author, confirmed on three records).'
  - 'Replication and critique: one sentence added that the two studies share an author and count as one unit.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Shared author checked on two fetched records: Crossref for doi 10.1038/s41562-025-02194-6 lists Francesco Salvi first; the arXiv API for 2505.09662 lists 40 authors with Francesco Salvi second. shares_authors_with and the new sentence agree with them. Stored old wording replaced by pointers: not checked, as the brief allows.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Twin of the Hölbling fix: the sentence on the meta-analysis now says this study is inside its pool, from the meta-analysis table opened today."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read: one sentence added. Holbling 2025 full text opened at Europe PMC (PMC12705996, 200): 7 studies, 17,422 participants; its table of included studies lists this paper as S_3 with two rows, R_1 and R_2, 300 participants each, and the reference list names the Nature Human Behaviour article. The sentence and its conclusion (not separate lines of evidence) are right. The Author Correction abstract (doi 10.1038/s41562-026-02588-0) was re-opened too: +48.7%, -2.9% to +127.6%, P = 0.07 stand as the note has them. shares_authors_with unchanged. 7-word scan against the abstract, the correction and the meta-analysis: no run.", verdict: pass}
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
An Author Correction appeared on 3 September 2026 (10.1038/s41562-026-02588-0, abstract read at OpenAlex). The original text said personalized GPT-4 beat plain GPT-4 at P = 0.04. That came from a calculation error. The corrected contrast is +48.7%, interval -2.9% to +127.6%, P = 0.07: not significant. The authors now say the study cannot establish that personalization adds anything beyond GPT-4's general ability. The advantage over humans stands. That fits [[hackenburg-2024-llm-microtargeting]], which found no gain from tailoring. Human debaters were ordinary participants, not trained persuaders, and 900 people spread over 12 cells leaves each cell small. The meta-analysis in [[holbling-2025-llm-persuasion-meta-analysis]] finds no overall LLM advantage. This study is one of the seven it pools (two effect sizes, n = 300 each; its table of included studies, opened at Europe PMC on 2026-12-26), so the two are not separate lines of evidence. The first author is also second author of [[liu-2025-llm-incentivized-humans]], so the two studies count as one unit of evidence, not two.

## What it changes in the map
It is the headline study behind the idea that AI beats humans in debate. After correction, its safe reading is narrower: one model, with personal data, beat untrained people in one format.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`; claims: `[[llms-persuade-as-well-as-humans]]`, `[[time-ordered-feed-leaves-affective-polarization-unchanged]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; other notes: `[[hackenburg-2024-llm-microtargeting]]`, `[[holbling-2025-llm-persuasion-meta-analysis]]`, `[[horta-ribeiro-2020-youtube-radicalization]]`, `[[liu-2025-llm-incentivized-humans]]`.

LLM versus human persuasion. Personalization and microtargeting. Corrected-result flags.
