---
id: jakesch-2023-ai-language-heuristics
type: source-note
title: "Human heuristics for AI-generated language are flawed"
authors: ["Jakesch, Maurice", "Hancock, Jeffrey T.", "Naaman, Mor"]
year: 2023
venue: "Proceedings of the National Academy of Sciences, 120(11), e2208839120"
doi_or_url: 10.1073/pnas.2208839120
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2208839120
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: minor
  date: 2026-12-14
  notes:
    - "Re-opened 2026-12-14: Crossref (PNAS 120(11) e2208839120, 7 March 2023, three authors, no update relation), OpenAlex abstract (six experiments, N = 4,600, is_retracted false, 660 citing works) and the arXiv v4 PDF at the stated pages: p. 2 (50 to 52%; 7,600 self-presentations), p. 3 (Fleiss' kappa 0.07; 1,300 crowdworkers), p. 4 (58.8%), p. 5 (65.7% vs 51.7%), p. 7 (final two validation experiments preregistered), p. 8 (774M GPT-2, 13B GPT-3). Diel 2024 re-opened at OpenAlex: text detection 52.00%, interval crossing 50%. Critique search: none. Fixed in place: 'Newer models should be at least as hard to detect' softened to an inference not tested here. No 7-word run shared with the abstract."
---
## Thesis
People cannot tell short personal profiles written by a language model from profiles written by people. Their guesses are not random: they share cues, but most of the cues are wrong. Because the cues are shared and predictable, a model can be tuned to exploit them and produce text that readers rate as more human than real human text.

Record: Crossref (verified_via) and OpenAlex (https://api.openalex.org/works/doi:10.1073/pnas.2208839120) agree on title, three authors, PNAS 120(11), e2208839120, published 7 March 2023. Abstract read in both. Full text read in the arXiv version 4 (https://arxiv.org/pdf/2206.07271), whose record names this PNAS article as its journal reference (export.arxiv.org API). Page numbers below are pages of that arXiv PDF, not of the journal.

## Method
- Six experiments, 4,600 participants in total, reading 7,600 self-presentations: three main experiments and three validation experiments (abstract; p. 2).
- Contexts: hospitality (host profiles), dating and professional profiles (p. 2).
- Text generators: a fine-tuned 774M-parameter GPT-2 for hospitality and a fine-tuned 13B-parameter GPT-3 for the other two contexts (p. 8).
- Treatments in the main experiments: incentives for effort (dating) and feedback training (professional) (p. 3).
- A separate group of 1,300 crowdworkers labelled text features such as nonsense, repetition and grammar errors (p. 3).
- Classifiers trained on participants' judgments were used to pick AI texts tuned to look human; these were tested in the three validation experiments (pp. 4-5, 8-9).
- Only the last two validation experiments were preregistered (p. 7).

## Key findings
- In the three main experiments people named the source correctly 50-52% of the time; chance is 50% (p. 2).
- Incentives and feedback did not lift accuracy off chance (p. 3).
- Agreement between raters was above chance (Fleiss' kappa 0.07), which points to shared heuristics rather than noise (p. 3).
- Some cues were valid: nonsense and repetition did mark AI text. A classifier using only such cues reached 58.8% (p. 4).
- Most cues were wrong. First-person speech and family topics were read as human but were not linked to the true source. Long words and rare word pairs were read as AI but mostly came from people (p. 4).
- AI texts selected to look human were rated human 65.7% of the time, against 51.7% for real human texts (p. 5).

## Replication and critique
- Not retracted: OpenAlex `is_retracted` false; Crossref shows no correction or update relation (both checked 2026-12-13). Cited about 660 times in OpenAlex.
- The models are GPT-2 and GPT-3, now old. Newer models may be at least as hard to detect, which would keep accuracy near chance; that is an inference, not tested here, and the specific wrong cues may differ.
- The texts are short self-descriptions in three narrow settings, not political posts or comment threads.
- Participants judged texts one at a time, with no account history, network or timing data that a platform or a careful reader could use.
- A pooled synthesis of human deepfake detection across text, audio, image and video (Diel and colleagues 2024, doi 10.1016/j.chbr.2024.100538, abstract opened at https://api.openalex.org/works/doi:10.1016/j.chbr.2024.100538) reports text detection near chance, in line with this paper. That review has no note here yet.
- [[go-2026-coordinated-llm-comments]] later found that readers of AI-written news comments told them from human comments near chance without labels, a closer test in a crowd setting.

## What it changes in the map
- Synthetic crowds: unaided readers cannot be the line of defence against AI-written posts; detection has to come from labels, provenance or account-level signals.
- The "more human than human" result means detection can get worse, not better, as producers tune text to reader heuristics.
- The paper tests detection only. It does not show that undetected AI text persuades or shifts perceived consensus.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[synthetic-consensus]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; mind: `[[detect-synthetic-consensus]]`.

- [[synthetic-consensus]]
- [[epistemic-vigilance]]
- [[ai-persuasion]]
- Frontier file that may cite it after review: [[frontier-generative-ai-and-synthetic-crowds]].
