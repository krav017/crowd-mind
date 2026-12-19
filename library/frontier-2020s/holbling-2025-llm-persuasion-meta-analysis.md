---
id: holbling-2025-llm-persuasion-meta-analysis
type: source-note
title: "A meta-analysis of the persuasive power of large language models"
authors: ["Hölbling, Lukas", "Maier, Sebastian", "Feuerriegel, Stefan"]
year: 2025
venue: "Scientific Reports, 15(1), 43818"
doi_or_url: 10.1038/s41598-025-30783-y
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41598-025-30783-y
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
    - "added to Replication and critique: Hackenburg and colleagues 2026 preprint with expert human persuaders (abstract opened at arXiv)"
librarian_fix_2: {date: 2026-12-19, agent: librarian, scope: "link-only edit", change: "Replication and critique: the Hackenburg 2026 preprint, described before as having no note, now links hackenburg-2026-ai-out-persuades-experts. The line that liu-2025 may not be included now says the reference list holds its earlier version, arXiv 2505.09662 (Crossref record re-opened 2026-12-19 at https://api.crossref.org/works/10.1038/s41598-025-30783-y: 74 references, reference 22). No bibliographic field or finding changed; verified status kept."}
---
## Thesis
Pooled across studies, large language models and humans persuade equally well. Which side wins in a given study depends on the set-up.

## Method
A systematic review and meta-analysis of head-to-head comparisons between language models and human persuaders. It found 7 studies with 17,422 participants, mostly from English-speaking countries, giving 12 effect sizes expressed as Hedges' g. Publication bias was checked with Egger's test and trim-and-fill. Abstract read at Crossref.

## Key findings
- Overall difference: g = 0.02, p = .530. No significant gap between models and humans.
- Heterogeneity was high: I-squared = 75.97%.
- No single moderator (model, conversation design, domain) was significant alone.
- Together those factors explained 81.93% of between-study variance, leaving residual I-squared of 35.51%.
- Egger's test flagged possible small-study effects (p = .018); trim-and-fill imputed no studies.

## Replication and critique
No correction listed (checked 2026-12-13). Seven studies is a thin base, and the moderator model is exploratory and likely overfitted with 12 estimates. The authors say so. The field moves fast: newer models may not be included. The paid-persuader comparison in [[liu-2025-llm-incentivized-humans]] is in the reference list under its earlier title (Crossref record, reference 22 of 74: Schoenegger and others, arXiv 2505.09662), so it may be one of the pooled studies; a reference-list entry does not show that, and the list of included studies was not read. Not in the pool is a 2026 preprint by Hackenburg and colleagues, [[hackenburg-2026-ai-out-persuades-experts]] (arXiv 2606.16475), posted six months after this paper came out. Its abstract reports four preregistered experiments, 6,923 people, in which AI systems out-persuaded expert humans, including professional canvassers and championship debaters; the note records which of its studies were formally registered. It is not peer reviewed. High heterogeneity means the average hides real cases of model advantage, as in [[salvi-2025-conversational-persuasiveness-gpt4]], and of none, as in [[bai-2025-llm-messages-policy]].

## What it changes in the map
It is the best current summary for the claim under test: parity on average is supported; superiority is not. It converges with the older, broader [[huang-2023-ai-persuasion-meta-analysis]].

## Cards that depend on it
LLM versus human persuasion. Context dependence of persuasion effects.
