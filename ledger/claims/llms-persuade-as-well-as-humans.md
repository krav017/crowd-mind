---
id: llms-persuade-as-well-as-humans
type: claim
claim: Large language models persuade at least as well as humans
grade: contested
supporting: [holbling-2025-llm-persuasion-meta-analysis, bai-2025-llm-messages-policy, salvi-2025-conversational-persuasiveness-gpt4, liu-2025-llm-incentivized-humans, huang-2023-ai-persuasion-meta-analysis]
opposing: [holbling-2025-llm-persuasion-meta-analysis, liu-2025-llm-incentivized-humans, huang-2023-ai-persuasion-meta-analysis, hackenburg-2025-scaling-diminishing-returns]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-13
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
---
## Why this grade

Parity with ordinary people on short-term attitude measures is well supported. The unqualified claim is not yet settled, so the seed grade stands.

Direct comparisons:
- [[holbling-2025-llm-persuasion-meta-analysis]] pooled 7 studies with 17,422 participants. Overall difference: g = 0.02, not significant.
- [[bai-2025-llm-messages-policy]], three preregistered experiments, total N = 4,829: model messages moved policy attitudes about as much as messages by lay humans.
- [[salvi-2025-conversational-persuasiveness-gpt4]], N = 900: GPT-4 with personal data beat human debaters. A 2026 correction removed the claimed edge of personalized over plain GPT-4.
- The preprint [[liu-2025-llm-incentivized-humans]]: one model beat paid human persuaders on quiz answers, not attitudes. It shares an author with the Salvi paper.
- [[huang-2023-ai-persuasion-meta-analysis]], 121 experiments: AI sources matched human sources overall. Most of these predate current models.

These teams are separate, and one source is a meta-analysis. On a count of sources the claim could be called solid. I hold it at contested for four reasons. The meta-analysis is small, shows high heterogeneity (I-squared = 75.97%) and a significant Egger test. Its Crossref reference list includes the Bai and Salvi papers, so it probably pools primary studies cited here and is not a fully separate confirmation; the list of included studies was not read. The human benchmark is mostly untrained people. Outcomes are survey answers minutes after exposure.

Counter-evidence, stated fairly. In [[liu-2025-llm-incentivized-humans]] a second model beat humans only when deceiving, and the model edge faded over repeated contact. [[huang-2023-ai-persuasion-meta-analysis]] found AI weaker than humans on behavioural intentions. [[hackenburg-2025-scaling-diminishing-returns]] found a ceiling for single messages as models grow. None of this shows models are worse than humans on attitudes. It shows the result depends on model, task and outcome.

Background only, no human arm: [[hackenburg-2024-llm-microtargeting]] and [[hackenburg-2025-levers-political-persuasion]].

One strong source has no note. Hackenburg and colleagues (2026, arXiv 2606.16475, opened at https://arxiv.org/abs/2606.16475) report four preregistered experiments with 6,923 people in which AI out-persuaded expert humans. It is a preprint.

## What would change the grade

Up to solid:
- A verified note for the 2026 expert-human preprint once it is peer reviewed, or an independent team repeating it.
- An updated meta-analysis with more than 7 studies that still finds parity or better, with lower heterogeneity.
- Parity on behaviour or on attitudes measured weeks later.

Down to dead:
- Preregistered studies from two teams in which trained human persuaders reliably beat current models on the same task.

Needed in the library: a note for arXiv 2606.16475.
