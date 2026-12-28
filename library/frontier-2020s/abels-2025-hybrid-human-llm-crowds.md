---
id: abels-2025-hybrid-human-llm-crowds
type: source-note
title: "Wisdom from Diversity: Bias Mitigation Through Hybrid Human-LLM Crowds"
authors: ["Abels, Axel", "Lenaerts, Tom"]
year: 2025
venue: "Proceedings of the Thirty-Fourth International Joint Conference on Artificial Intelligence (IJCAI-25), 321-329"
doi_or_url: 10.24963/ijcai.2025/37
verified: true
verified_via: https://api.crossref.org/works/10.24963/ijcai.2025/37
verified_on: 2026-12-19
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review_r6sign:
  date: 2026-12-20
  verdict: minor
  reviewer: skeptic
  scope: "new note written 2026-12-19, checked in full"
  opened:
    - "https://api.crossref.org/works/10.24963/ijcai.2025/37 (HTTP 200): title, Abels and Lenaerts, IJCAI-25 proceedings, pages 321-329, September 2025, no update relation."
    - "https://api.openalex.org/works/doi:10.24963/ijcai.2025/37 (HTTP 200): is_retracted false, 2025-09-01, cited_by_count 15; the 15 citing titles listed through the OpenAlex cites filter (HTTP 200): no comment, reply or replication."
    - "https://www.ijcai.org/proceedings/2025/0037.pdf (HTTP 200, 1,172,347 bytes, 9 pages, printed 321 to 329, 6.5k to 9.8k characters per page): pages 321 to 327 read as text; page 327 also rendered at 200 and 400 dpi and Figure 2 read by eye; references on pp. 328 to 329."
    - "https://arxiv.org/html/2505.12349v1 (HTTP 200, 252,737 bytes): main text and supplement searched."
  checked:
    - "Task, earlier experiment and its arXiv id (p. 322; reference list), five-point scale mapped to 0 to 1 in steps of 0.25, 4-shot prompts, balanced set, accuracy (p. 323); 7 developers (p. 323), pool of 18 models and groups of 2 to 16, MMLU selection marked +, Q-statistic Equation 2, three pooling rules, cross-validated weights footnote 1, code footnote 2 (p. 324); 40 participants in Figure 1C (p. 326)."
    - "Table 1 (p. 325): human 0.550; 18 model rows, 0.554 to 0.721, mean 0.611 by my arithmetic; average rows 0.652, 0.611, 0.641, 0.654, 0.678; WeightedAverage 0.703, 0.671, 0.704; ExpertiseTree 0.701, 0.749, 0.777, 0.752, 0.813; groups of 8 per the table note."
    - "p. 326: Q 0.387 (0.33), 0.855 (0.08), 0.548 (0.31), mixed called significantly lower with no test statistic; 0.55 to 0.611 and 0.61 to 0.652; simple LLM averages stagnate beyond size 4; small LLM groups beat human groups under local weights, large human groups do better; MMLU picks beyond the first few lower accuracy; aggregate biased on altered gender headlines though a minority of models are; antonym prompts (fake, false, altered) lower accuracy. p. 325: all but one model significant on genuine ethnicity headlines. p. 327: hybrid crowds without significant biases; Limitations on one data set and model versions."
    - "Figure 2A read by eye: the human simple-average line runs from about 0.57 to about 0.63 and the LLM simple-average line from about 0.63 to about 0.66; the human line stays below at every size up to 16. The note's statement is right; the sweep's 'large human groups overtake' applies to the locally weighted rule only."
    - "Absence claim on leakage: PDF text (line breaks joined) and arXiv v1 text searched for cutoff, cut-off, memor, leak, contamin: no hit. Holds."
    - "No sample size for the human data in either text (searched: participants, respondents, headlines). Holds."
    - "Own words: no run of 7 or more tokens shared with the PDF or arXiv text apart from the title and venue (script check, whole file)."
    - "evidence_type primary-study, access open, empty independence_group: right."
  fixes:
    - "Replication and critique, last bullet: cut 'and [[douven-2026-llm-crowds]]' from the clause 'where pooled models gained little from unweighted rules'. Douven Figure 1 shows the plain mean of 15 models below the best single model on the 94 clean questions, and on the 208 set the mean beats the average member by about 22% (douven note's own arithmetic), so 'gained little' was false for Douven."
---
## Thesis
Language models tend to be right and wrong on the same items far more than people are. So a plain average of models gains little and keeps their shared biases. Groups that mix people with models, pooled with weights that depend on the kind of item, were the most accurate and the least biased.

## Method
Task. Decide whether a news headline is genuine or altered. The headlines come from an earlier experiment by the first author and colleagues (Abels et al. 2024, arXiv 2403.08829, not opened for this note). Each genuine headline reports a good or bad outcome for a demographic group and has an altered twin in which the groups are swapped, across gender, ethnicity and age (p. 322). Answers are on a five-point scale whose ends are very unlikely and very likely, mapped to five evenly spaced values from 0 to 1 (p. 323). Accuracy is the share of headlines classified correctly; the set is balanced between genuine and altered (p. 323). It is a classification task, not a forecast of future events.

Models. 18 models from 7 developers: OpenAI, Anthropic, Google, Meta, Mistral, Alibaba and DeepSeek (p. 323; Table 1, p. 325; pool size, p. 324). Each was prompted with four worked examples (p. 323).

People. No new human data were collected. The human answers are those of the participants in the earlier headline experiment (pp. 321, 323). This paper does not state how many participants or headlines there were; Figure 1C plots 40 of the participants (p. 326).

Error agreement. Measured with Yule's Q-statistic for a pair of responders, built from the counts of items both got right, both got wrong, and only one got right. A higher Q means the pair's errors coincide more (p. 324, Equation 2).

Groups. All-human, all-model and mixed groups of 2 to 16 members (p. 324). Models were drawn at random or picked by their score on the MMLU benchmark; the picked variants carry a plus sign. Three pooling rules: a plain average; a weighted average with one fixed weight per member; and a locally weighted average with a separate set of weights per headline category, learned by the authors' ExpertiseTrees method. Weights were cross-validated (p. 324, footnote 1). Table 1 reports groups of 8 (p. 325).

Bias measures. Counterfactual bias is the gap in rated likelihood between matched headlines about two groups. A framing effect is a rating for a headline that departs from one minus the rating for its swapped twin (p. 323).

Sources opened on 2026-12-19, each with HTTP 200. Record: Crossref (above) and OpenAlex (https://api.openalex.org/works/doi:10.24963/ijcai.2025/37): two authors, pages 321-329, published September 2025. Full text: the IJCAI proceedings PDF, https://www.ijcai.org/proceedings/2025/0037.pdf (9 pages, printed 321 to 329; pages 326 and 327 also read as images), and arXiv version 1, https://arxiv.org/html/2505.12349v1, with its supplement, which the proceedings PDF does not carry. Page numbers here are the printed ones. Code: the paper says it is public and names a GitHub repository (p. 324, footnote 2; reference list, p. 328). The repository returned HTTP 403 here and was not opened.

## Key findings
- Error agreement (p. 326). Mean Q-statistic 0.387 (plus or minus 0.33) within human groups, 0.855 (plus or minus 0.08) within model groups, and 0.548 (plus or minus 0.31) in mixed groups. The paper calls the mixed value significantly lower than the model value; it prints no test statistic.
- Individual accuracy (Table 1, p. 325). The average human participant scored 0.550. The 18 models ranged from 0.554 to 0.721, so every model beat the average person. Computed by this note: the mean of the 18 printed model scores is 0.611, which matches the 0.61 the text gives.
- Plain average, groups of 8 (Table 1; p. 326). Human groups reached 0.611, up from 0.55 for individuals. Model groups reached 0.652, up from 0.61. Mixed groups reached 0.641. Models picked by benchmark score reached 0.654 on their own and 0.678 when mixed with people.
- The same in gains, this note's subtraction from those printed figures: about 0.06 for human groups and about 0.04 for model groups at 8 members. The human gain is larger, as the paper says, but the model groups still score higher in absolute terms under the plain average.
- Equal-size comparison across group sizes (Figure 2A; p. 326). Under the plain average, model groups show diminishing returns and stall beyond 4 members, while human groups keep improving. The text does not say human groups overtake model groups under this rule. Read by eye from Figure 2A, the human plain-average line stays below the model one up to 16 members.
- Locally weighted average, groups of 8 (Table 1). Human groups 0.749, model groups 0.701, mixed groups 0.777; with benchmark-picked models, 0.752 alone and 0.813 mixed. Under this rule the paper says small model groups beat human groups and large human groups do better (p. 326). Mixed groups beat both.
- Fixed-weight average, groups of 8 (Table 1). Model groups 0.703, human groups 0.671, mixed groups 0.704.
- Adding models picked by benchmark score beyond the first few lowered accuracy, because later picks resemble the earlier ones and are weaker (p. 326).
- Bias. Every model showed some counterfactual bias, most on ethnicity headlines; all but one showed a significant effect on genuine ethnicity headlines (p. 325). The plain average of models kept those biases, and was significantly biased on altered gender headlines although only a minority of single models were (p. 326). Locally weighted mixed groups showed no significant bias (p. 327).
- Models were less prone than people to framing effects from the headlines but sensitive to the prompt's wording: asking about fake or altered headlines lowered accuracy (pp. 325-326).

## Replication and critique
- No retraction flag on OpenAlex. Crossref lists no update. The 15 citing works on OpenAlex (titles read 2026-12-19) include no comment, reply or replication.
- One data set. The authors say results may differ with other cultural or demographic content, and that model versions change (Limitations, p. 327).
- Classification, not forecasting. Scores are accuracy on labelled headlines, not Brier scores on events yet to happen.
- Leakage is not addressed. The genuine headlines are real news items. The paper does not date them against the models' training, and it does not discuss training cut-offs or memorised headlines (searched: proceedings PDF and arXiv version 1 for cutoff, cut-off, memor, leak, contamin; no hit).
- Member accuracy is not matched. Models averaged 0.61 and people 0.55, so the comparison of gains is between pools of unequal member skill.
- The human side is reused data from the authors' own earlier study. This paper gives no sample size for it.
- The best pooling rule is the authors' own method, and its weights are learned on labelled headlines. This note's caution: a live forecasting setting has no labels in advance to learn such weights from.
- Group results for sizes other than 8 are given only as curves.
- Fits [[kim-2025-correlated-llm-errors]], which also finds model errors strongly correlated, and bears on [[schoenegger-2024-silicon-crowd]], where pooled models gained little from unweighted rules.

## What it changes in the map
It is the nearest published side-by-side of human and model groups at equal size. Error agreement was much higher among models (mean Q of 0.855 against 0.387), and the gain from a plain average was smaller for models. It does not settle the forecasting question: the task is classification, the items are not after training cut-offs, and member accuracy differs between the two pools.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-model-ensembles-share-errors]]`, `[[review]]`.

Earlier plan: Relevant to wisdom of crowds, model ensembles, and the frontier file hypothesis-model-ensembles-share-errors.
