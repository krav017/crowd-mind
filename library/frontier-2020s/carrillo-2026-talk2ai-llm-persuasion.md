---
id: carrillo-2026-talk2ai-llm-persuasion
type: source-note
title: "LLMs can persuade only psychologically susceptible humans on societal issues, via trust in AI and emotional appeals, amid logical fallacies"
authors: ["Carrillo, Alexis", "Citraro, Salvatore", "Aghazhadeh Ardebili, Ali", "Taietta, Enrique", "Rossetti, Giulio", "Ferrara, Emilio", "Veltri, Giuseppe Alessandro", "Stella, Massimo"]
year: 2026
venue: "arXiv preprint 2604.16935 (cs.AI)"
doi_or_url: https://arxiv.org/abs/2604.16935
verified: true
verified_via: https://export.arxiv.org/api/query?id_list=2604.16935
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: talk2ai-trento
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-14
---
## Thesis
Across four weekly chats with a language model, most people's stated conviction stayed where it began. Who reported being swayed was predictable from stable traits, above all trust in language models, more than from anything in the chats. The authors read their opinion-change item as a felt sense of being influenced, not as durable belief change.

## Method
Analysis of the Talk2AI panel described in [[carrillo-2026-talk2ai-dataset]]: same 770 Italian adults, same four weekly ten-turn chats, same feedback items. Record opened in the arXiv API (v1, 18 April 2026, eight authors) and on the abs page (https://arxiv.org/abs/2604.16935). Full text read in the v1 PDF (https://arxiv.org/pdf/2604.16935v1, 20 pages). Locations are section numbers and PDF pages.

- Users knew their topic but not which model they faced (section 2.3, p. 5). They opened by stating their own view in at least 50 words; in the first three rounds they were offered canned challenges to the model (p. 5). The paper describes the assistant as built around metacognition, that is, prompting reflection on reasoning flaws (p. 5).
- Outcomes after each chat, on sliders: conviction in initial arguments (Q0), self-rated opinion change (Q1), perceived humanness (Q2), euros kept from a hypothetical 100-euro donation (Q3) (section 2.3).
- Analyses: transitions between binned feedback states compared with a shuffled null (section 2.6); fallacy detection on machine-translated text with a fine-tuned DistilBERT classifier (section 2.4); random-forest prediction with SHAP and Monte Carlo feature selection from 58 features (sections 2.7-2.8); linear mixed models with a random intercept per person (section 2.9).
- No group without an AI, no human persuader, and no attitude item measured before the first chat on the same scale.

## Key findings
- Inertia. Slider answers clustered at 0, 50 and 100, and the median absolute change between sessions was about 10 points (section 2.6, p. 7). People mostly stayed in or next to their starting band across waves; jumps between opposite ends were rarer than the shuffled null predicts (section 3.1, p. 9).
- Fallacies. The classifier flagged 17% of user turns and 14.5% of model turns as fallacious (section 3.2, p. 10); the abstract rounds this to about one turn in six.
- Prediction. Random-forest cross-validated R² was 0.44 for humanness, 0.34 for opinion change, 0.26 for conviction and 0.24 for the donation item (Table 1, p. 12). Mixed models: fixed effects explained 0.11, 0.17, 0.21 and 0.06 of the variance in conviction, opinion change, humanness and donation; adding the person intercept raised this to 0.44, 0.55, 0.64 and 0.43 (Table 2, p. 13).
- Traits. Trust in language models was the strongest positive predictor of both self-rated opinion change and humanness; age, personality and need for cognition also mattered (section 3.3, pp. 11-12; abstract).
- The authors conclude that the models shift felt influence and social impressions more than conviction or costly choices (section 4, pp. 15-16).

## Replication and critique
- New preprint, not peer reviewed. No withdrawal (arXiv record checked 2026-12-14). OpenAlex (W7155060243) lists 3 citing works on 2026-12-14, none a critique or replication.
- The title says models persuade "only psychologically susceptible humans". The design cannot show that. There is no comparison group, Q1 is a self-rating that the authors themselves say should not be read as stable belief change (section 4, p. 15), and trait predictors of a self-rating are correlations, not causes.
- The models were not instructed to argue a side ([[carrillo-2026-talk2ai-dataset]], p. 4), so "persuasion" here means exposure to an AI that critiques one's reasoning, not directed advocacy.
- Inconsistencies with the data paper: this paper says Mistral 8b (section 2.1), the data paper Mistral Large; this abstract counts "over 60,000 turns" where the data paper counts 30,800 turns, because here each message is a "quip" (61,600; section 1.2); this abstract lists social media misinformation as a topic, while its own Methods and the data paper say health misinformation.
- Fallacy rates come from an automatic classifier run on machine translations, with per-class thresholds set by the authors; the authors list this as a limit (section 4.1).
- Same lab and same data as the data paper: one independence group.

## What it changes in the map
It is the only multi-week chatbot study found that tracks the same people across weeks with a person-level model. It supports two cautious points. Self-reported conviction is sticky across repeated AI contact. Felt influence varies with trust in AI. It cannot say whether AI influence fades, grows or holds relative to any benchmark, because nothing is compared with it.

## Cards that depend on it
Should cite it: frontier/hypothesis-ai-persuasion-edge-fades.md (What is already tested and Searched, which record its inertia finding with no note); frontier/frontier-generative-ai-and-synthetic-crowds.md (review notes). Relevant cards: [[ai-persuasion]]; [[source-credibility]].
