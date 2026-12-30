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
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: minor
  date: 2026-12-14
  checked:
    - "arXiv API re-opened (https://export.arxiv.org/api/query?id_list=2604.16935): title, eight authors in order (Aghazhadeh spelling as on the record), v1 only, submitted 2026-04-18, cs.AI. v1 PDF re-downloaded (https://arxiv.org/pdf/2604.16935v1, 20 pages)."
    - "Every located claim checked: topic known, model unknown, 50-word opener, three canned challenges in the first 3 rounds, metacognition framing (section 2.3, p. 5); Mistral 8b with Ministral link and health misinformation in Methods (section 2.1, p. 5); 61,600 quips (section 1.2, p. 4); DistilBERT on Mistral Small 3.2 translations with per-class thresholds (section 2.4, p. 6); anchors at 0, 50, 100 and median shift about 10 (section 2.6, p. 7); shuffled null, random intercept per participant, 58 features (sections 2.6-2.9); self-loops above and opposite-pole jumps below the null (section 3.1, p. 9); 17% and 14.5% (section 3.2, p. 10); Table 1 R2 0.255/0.339/0.442/0.240 (p. 12); trust strongest for Q1 and Q2 (section 3.3, p. 11); Table 2 marginal 0.111/0.174/0.214/0.055 and conditional 0.442/0.554/0.642/0.434 (p. 13); Q1 read as felt influence (section 4, p. 15); conclusion on social appraisal against conviction and costly action (pp. 15-16); limits in section 4.1 (pp. 16-17)."
    - "Critique search: OpenAlex W7155060243, is_retracted false; the 3 citing works listed (DelusionEval, two same-lab preprints); none a critique or replication."
    - "The critique of the title is fair: no comparison group, self-rated outcomes, trait correlations. evidence_type primary-study and the shared independence_group with the data paper are right. No 7-word run shared with either PDF or the arXiv abstract (script check)."
  fixes:
    - "Quotes cut to one (the title phrase): 'over 60,000 turns' and 'quip' are now paraphrased."
redteam_fix_r2: {date: 2026-12-30, changed: "What it changes in the map: the study is now one of four multi-week chatbot panels held, with the other three named and what sets this one apart"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "the changed paragraph against the velez-2026, kirk-2025, fang-2025 and carrillo-2026 dataset notes; library/ searched again for chatbot use over four weeks or more, no fifth study found. Fixed in place: the stock methods phrase on mixed models in Method is reworded", verdict: minor}
---
## Thesis
Across four weekly chats with a language model, most people's stated conviction stayed where it began. Who reported being swayed was predictable from stable traits, above all trust in language models, more than from anything in the chats. The authors read their opinion-change item as a felt sense of being influenced, not as durable belief change.

## Method
Analysis of the Talk2AI panel described in [[carrillo-2026-talk2ai-dataset]]: same 770 Italian adults, same four weekly ten-turn chats, same feedback items. Record opened in the arXiv API (v1, 18 April 2026, eight authors) and on the abs page (https://arxiv.org/abs/2604.16935). Full text read in the v1 PDF (https://arxiv.org/pdf/2604.16935v1, 20 pages). Locations are section numbers and PDF pages.

- Users knew their topic but not which model they faced (section 2.3, p. 5). They opened by stating their own view in at least 50 words; in the first three rounds they were offered canned challenges to the model (p. 5). The paper describes the assistant as built around metacognition, that is, prompting reflection on reasoning flaws (p. 5).
- Outcomes after each chat, on sliders: conviction in initial arguments (Q0), self-rated opinion change (Q1), perceived humanness (Q2), euros kept from a hypothetical 100-euro donation (Q3) (section 2.3).
- Analyses: transitions between binned feedback states compared with a shuffled null (section 2.6); fallacy detection on machine-translated text with a fine-tuned DistilBERT classifier (section 2.4); random-forest prediction with SHAP and Monte Carlo feature selection from 58 features (sections 2.7-2.8); mixed models that let each person have their own baseline level (section 2.9).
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
- Inconsistencies with the data paper: this paper says Mistral 8b (section 2.1), the data paper Mistral Large; this abstract counts more than 60,000 turns where the data paper counts 30,800 turns, because here each single message counts as a quip (61,600; section 1.2); this abstract lists social media misinformation as a topic, while its own Methods and the data paper say health misinformation.
- Fallacy rates come from an automatic classifier run on machine translations, with per-class thresholds set by the authors; the authors list this as a limit (section 4.1).
- Same lab and same data as the data paper: one independence group.

## What it changes in the map
The library holds four studies in which the same people used a chatbot for four weeks or more, and this is one of them (searched: library/ for chatbot studies with weekly or longer contact, 2026-12-30). The others are [[velez-2026-stealth-ai-persuasion]] (eight weeks, seven weekly surveys), [[kirk-2025-relationship-seeking-ai]] and [[fang-2025-chatbot-psychosocial-rct]] (four weeks each). Of the four, only Velez reports what a chatbot told to argue one side did to attitudes, against a plain chatbot. This study asks people to rate their own conviction and opinion change after each weekly chat, and has no such comparison arm. It supports two cautious points. Self-reported conviction is sticky across repeated AI contact. Felt influence varies with trust in AI. It cannot say whether AI influence fades, grows or holds relative to any benchmark, because nothing is compared with it.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-ai-persuasion-edge-fades]]`; other notes: `[[carrillo-2026-talk2ai-dataset]]`.

Should cite it: frontier/hypothesis-ai-persuasion-edge-fades.md (What is already tested and Searched, which record its inertia finding with no note); frontier/frontier-generative-ai-and-synthetic-crowds.md (review notes). Relevant cards: [[ai-persuasion]]; [[source-credibility]].
