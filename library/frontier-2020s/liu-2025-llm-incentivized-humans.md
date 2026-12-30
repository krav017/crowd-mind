---
id: liu-2025-llm-incentivized-humans
type: source-note
title: "When Large Language Models are More Persuasive Than Incentivized Humans, and Why"
authors: ["Liu, Jiacheng", "Salvi, Francesco", "Schoenegger, Philipp", "Nan, Xiaoli", "Debnath, Ramit", "Fasolo, Barbara", "Leivada, Evelina", "Recchia, Gabriel", "Günther, Fritz", "Zarifhonarvar, Ali", "Kwon, Joe", "Islam, Zahoor Ul", "Dehnert, Marco", "Lee, Daryl Y. H.", "Reinecke, Madeline G.", "Kamper, David G.", "Kobaş, Mert", "Sandford, Adam", "Kgomo, Jonas", "Hewitt, Luke", "Kapoor, Shreya", "Oktar, Kerem", "Kucuk, Eyup Engin", "Feng, Bo", "Jones, Cameron R.", "Gainsburg, Izzy", "Olschewski, Sebastian", "Heinzelmann, Nora", "Cruz, Francisco", "Tappin, Ben M.", "Ma, Tao", "Park, Peter S.", "Onyonka, Rayan", "Hjorth, Arthur", "Slattery, Peter", "Zeng, Qingcheng", "Finke, Lennart", "Grossmann, Igor", "Salatiello, Alessandro", "Karger, Ezra"]
year: 2025
venue: "arXiv preprint 2505.09662 (version 4)"
doi_or_url: https://arxiv.org/abs/2505.09662
verified: true
verified_via: https://arxiv.org/abs/2505.09662
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: liu-2025-incentivized-persuasion
shares_authors_with: [hackenburg-2025-levers-political-persuasion, hackenburg-2026-ai-out-persuades-experts, hackenburg-2025-scaling-diminishing-returns]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_round5:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  checked:
    - "Gate 5 red-team round 5, part B (seed 20261221), from scratch. arXiv API record re-fetched (https://export.arxiv.org/api/query?id_list=2505.09662): v4 of 2026-08-13, 40 authors with Liu first, title as in the note (the record runs 'Persuasive' and 'Than' together). Submission history on the abs page: v1 2025-05-14, v2 2025-05-21, v3 2026-03-01, v4 2026-08-13; v1, v2 and v3 API records list Schoenegger first; v1 and v2 have the earlier title, and the v1 abstract covers only the Claude study. OpenAlex (W4415198176, preprint, 99 citing works): no journal version found by title search."
    - "Every Thesis and Key findings line checked against the v4 abstract; all supported. v4 PDF opened (https://arxiv.org/pdf/2505.09662v4, 48 pages): N = 1,242 (p. 6, p. 47), 29 minutes (p. 47), 10 questions, 13 points and 1.0 per question, human p = .927 (p. 13)."
    - "evidence_type primary-study kept: Study 1 is preregistered with 1,242 people, but the note's distinctive findings (the DeepSeek study and the waning edge) are not preregistered (the waning analysis is labelled exploratory, p. 13), and the work is an unreviewed preprint. Recording it as large-preregistered would overstate those findings."
    - "Critique search: OpenAlex cites:W4415198176 (99 works, titles screened for comment, reply, critique, replication, reanalysis, correction, retraction): none. No retraction."
    - "Citing files checked: hypothesis-ai-persuasion-edge-fades (full text p. 13, 10 questions, one sitting), frontier/review.md (within one sitting, 10 quiz questions), frontier-generative-ai-and-synthetic-crowds, ledger/claims/llms-persuade-as-well-as-humans, holbling-2025 note. All agree with the note as now worded."
  fixes:
    - "Key findings bullet 1 shared a 7-word run with the full text (the phrase on incentivized humans in truthful and deceptive contexts); reworded."
    - "Key findings: the waning edge now says it was measured across 10 questions in one session, with the p. 13 figures, so the note matches the files that cite its full text. Method: added the opened full-text facts (preregistered Study 1, N = 1,242, 29 minutes) and the version history."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
librarian_independence_p8:
  date: '2026-12-20'
  agent: librarian
  scope: frontmatter only; body unchanged
  set: 'shares_authors_with: [hackenburg-2025-levers-political-persuasion, hackenburg-2026-ai-out-persuades-experts, hackenburg-2025-scaling-diminishing-returns]; independence_group: liu-2025-incentivized-persuasion'
  why: 'Luke Hewitt and Ben M. Tappin are on this author list and on those of hackenburg-2025-levers and hackenburg-2026; Tappin is also on hackenburg-2025-scaling. independence_group was empty, so the validator keyed this note by the surname Liu, which joined it to two notes by other first authors named Liu (liu-2025-youtube-filter-bubble, liu-2026-terra-luna-run). A group label of its own stops the new links from pulling those two unrelated notes into the persuasion unit. HANDOFF.md W25 and W36: these pairs must not count as independent sources.'
  opened:
  - 'https://export.arxiv.org/api/query?id_list=2505.09662 (200): author list read'
  - 'https://api.crossref.org/works/10.1126/science.aea3884 (200): author list read'
  - 'https://export.arxiv.org/api/query?id_list=2606.16475 (200): author list read'
  - 'https://api.crossref.org/works/10.1073/pnas.2413443122 (200): author list read'
  status_change: 'verified to draft, reviewer_agent cleared (was skeptic); the skeptic re-signs.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line: frontmatter only, body unchanged. shares_authors_with checked today: Hewitt and Tappin are on the arXiv author lists of 2505.09662 and 2606.16475 and on the Crossref list of doi 10.1126/science.aea3884; Tappin is on doi 10.1073/pnas.2413443122. The new independence_group keeps this note apart from two unrelated notes whose first author shares the surname. wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "Replication and critique: the held meta-analysis that pools an earlier version of this preprint, and its null overall estimate, are named from the holbling-2025 note"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "compared with the holbling-2025 note, Method (S_1, n = 708, Claude 3.5 Sonnet, earlier version) and Key findings (g = 0.02, p = .530). Fixed in place, wording: the result inside the pool is the Claude edge of the earlier version, not all of what this note reports", verdict: minor}
---
## Thesis
A language model can out-persuade people who are paid to persuade, but the advantage depends on the model, on whether the push is toward truth or falsehood, and it fades with repeated contact.

## Method
A preprint with 40 authors. The arXiv record (version 4, August 2026) lists Liu first; the work is often cited under Schoenegger, who is third. Persuaders, human or model, chatted in real time with people answering an online quiz for a reward, and tried to steer them to an assigned answer, correct or incorrect. Human persuaders had incentives. Experiment 1 used Claude 3.5 Sonnet; a follow-up used DeepSeek v3. Abstract read at arXiv; no sample size appears in it. The v4 PDF was opened on 2026-12-14 for three facts: Study 1 was preregistered, with 1,242 US participants recruited on Prolific (PDF p. 6 and p. 47); sessions averaged 29 minutes (p. 47). Earlier arXiv versions (v1 and v2, May 2025; v3, March 2026) list Schoenegger first, v1 and v2 carry the title "Large Language Models Are More Persuasive Than Incentivized Human Persuaders", and the v1 abstract reports only the Claude study.

## Key findings
- Claude out-persuaded the paid human persuaders whether it steered quiz takers toward the right answer or the wrong one.
- Truthful persuasion raised quiz accuracy; deceptive persuasion lowered it.
- With DeepSeek, the accuracy effects replicated, but the model beat humans only when deceiving.
- The model advantage waned over repeated interactions; human persuasiveness did not. The full text shows these interactions were the 10 quiz questions of one session with one persuader: Claude started roughly 13 points ahead of the humans on the first question and gave back about 1.0 point with each later one, while the human trend was flat (p = .927) (arXiv v4 PDF, p. 13, an analysis the authors call exploratory).
- Text analysis suggests models express more conviction.

## Replication and critique
Not peer reviewed in the record opened. Author Salvi also led [[salvi-2025-conversational-persuasiveness-gpt4]], so the two are not fully independent. The meta-analysis in [[holbling-2025-llm-persuasion-meta-analysis]] pools an earlier version of this preprint (its study S_1, n = 708) with six other studies and finds no overall gap between models and humans (g = 0.02, p = .530). The two are not separate lines of evidence, and the Claude edge, as measured in that earlier version, is one result inside a null pooled estimate. The DeepSeek study is not in the pool. Quiz answers with a right response differ from political attitudes. The fading advantage is a caution against projecting a one-off lab edge onto long campaigns.

## What it changes in the map
It adds the strongest human benchmark so far, paid persuaders, and still finds a model edge, with stated limits.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`; claims: `[[llms-persuade-as-well-as-humans]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-ai-persuasion-edge-fades]]`, `[[review]]`; other notes: `[[holbling-2025-llm-persuasion-meta-analysis]]`, `[[salvi-2025-conversational-persuasiveness-gpt4]]`.

LLM versus human persuasion. Deceptive persuasion. Decay of persuasion with repeated exposure.
