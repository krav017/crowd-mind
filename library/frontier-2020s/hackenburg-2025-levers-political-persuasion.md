---
id: hackenburg-2025-levers-political-persuasion
type: source-note
title: "The levers of political persuasion with conversational artificial intelligence"
authors: ["Hackenburg, Kobi", "Tappin, Ben M.", "Hewitt, Luke", "Saunders, Ed", "Black, Sid", "Lin, Hause", "Fist, Catherine", "Margetts, Helen", "Rand, David G.", "Summerfield, Christopher"]
year: 2025
venue: "Science, 390(6777), eaea3884"
doi_or_url: 10.1126/science.aea3884
verified: true
verified_via: https://api.crossref.org/works/10.1126/science.aea3884
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: hackenburg-oxford-aisi
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
    - "added pointer to the same group's 2026 preprint with a human comparison arm (abstract opened at arXiv)"
librarian_fix_2: {date: 2026-12-19, agent: librarian, scope: "link-only edit", change: "Replication and critique: the same group's 2026 preprint with a human arm, described before as having no note, now links hackenburg-2026-ai-out-persuades-experts. No bibliographic field or finding changed; verified status kept."}
---
## Thesis
What makes a conversational model persuasive is how it is trained and prompted, not how big it is or how much it knows about the listener. The same methods that raise persuasion lower accuracy.

## Method
Three large experiments, N = 76,977 participants in total. The team deployed 19 language models, some post-trained specifically to persuade, on 707 political issues. They then fact-checked 466,769 claims the models made. Abstract read at Crossref. The abstract does not say whether the studies were preregistered, so the note is typed as a primary study.

## Key findings
- Post-training raised persuasiveness by as much as 51%.
- Prompting methods raised it by as much as 27%.
- Personalization and model scale had smaller effects.
- Persuasion gains came from the models' ability to retrieve and deploy information fast.
- Where persuasiveness rose, factual accuracy fell systematically.

## Replication and critique
No correction listed at Crossref (checked 2026-12-13). The percentages are relative gains over a baseline model effect, not percentage-point shifts in opinion; the abstract gives no absolute effect. There is no human persuader arm in the abstract, so this paper speaks to what drives model persuasion, not to the model-versus-human question. Outcomes are survey attitudes shortly after a chat. A 2026 preprint led by the same first author adds the human arm: [[hackenburg-2026-ai-out-persuades-experts]] (arXiv 2606.16475). Authors overlap with [[hackenburg-2024-llm-microtargeting]] and [[hackenburg-2025-scaling-diminishing-returns]].

## What it changes in the map
It identifies information density as the working mechanism, which matches [[costello-2025-just-the-facts]]. It also shows a trade-off: optimizing for persuasion degrades truthfulness.

## Cards that depend on it
LLM persuasion at scale. Information as persuasion lever. Accuracy-persuasion trade-off.
