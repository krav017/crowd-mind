---
id: khiani-2026-correlated-minds-prereg
type: source-note
title: "Correlated Minds: State-Dependent Error Correlation Across Large Language Models in Financial Forecasting, Benchmarked Against Human Professional Forecasters"
authors: ["Khiani, Rajan"]
year: 2026
venue: "OSF Registries (OSF Preregistration), registered 29 August 2026"
doi_or_url: 10.17605/osf.io/x6kqg
verified: true
verified_via: https://api.osf.io/v2/registrations/x6kqg/
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: report
independence_group:
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-13
---
## Thesis
Banks and funds rely on a few vendors' language models. If those models make the same errors, a panel of them is worth far fewer than its head count. The study plans to measure this, and to compare it with human professional forecasters.

## Method
This is a preregistration, not a results paper. OpenAlex labels it a preprint; the OSF API returns it as a registration with the "OSF Preregistration" template, registered 29 August 2026. Crossref has no record for the DOI. Design as registered:

- Panel: nine models from six vendor families (36 pairs, three within-family), plus one secondary model. All queried daily at temperature 0 with one prompt.
- Questions: financial and macro questions with no answer yet (statistical releases, company filings, Kalshi settlements), resolving 3 to 120 days after being asked.
- Collection: daily from 29 August 2026, about 15 weeks, data freeze fixed at 11 December 2026. Target about 23,600 model-question observations on about 400 resolved questions.
- Primary outcome: "diversification headroom", the effective number of independent forecasters minus one, computed from the correlation of errors (not of forecasts). A model-free version, the ratio of average individual squared error to the squared error of the panel mean, is co-primary because simple correlation misses a bias shared by all models.
- Hypotheses include: error correlation rises under market stress and question ambiguity; models converge on base rates when questions are ambiguous; within-family pairs share more errors; humans have more headroom than models.
- Human benchmark: individual forecasts from the Philadelphia Fed Survey of Professional Forecasters, 2000 to 2026.

## Key findings
No results on the model side are in the record. The registration states the AI comparison cannot be computed until collection ends. The human side was analysed before registration, and the registration flags this as retrospective for that hypothesis. Values registered in advance (read in the OSF registration responses):
- Human forecast errors were highly correlated: mean pairwise error correlation 0.9961 for unemployment at the nowcast horizon.
- Human headroom at three quarters ahead: 0.126 (unemployment) and 0.086 (CPI) on 7-forecaster panels.

## Replication and critique
- Single author; no peer review; no results posted as of 2026-12-13 (the registration lists no attached papers or data). The OSF API record shows a modification date a few days before the creation date, a metadata oddity of no clear meaning.
- The human values were computed before registration, so the human-versus-machine comparison is only partly prospective, as the author states.
- Measures the premise of [[kim-2025-correlated-llm-errors]] on real forecasting questions. If results appear they will bear on [[schoenegger-2024-silicon-crowd]].

## What it changes in the map
Nothing yet. It shows the planned test already exists, so a new test of the same claim must say what it adds. Recheck for results after the December 2026 freeze.

## Cards that depend on it
Frontier file hypothesis-model-ensembles-share-errors.
