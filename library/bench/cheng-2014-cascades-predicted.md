---
id: cheng-2014-cascades-predicted
type: source-note
title: "Can cascades be predicted?"
authors: ["Cheng, Justin", "Adamic, Lada A.", "Dow, P. Alex", "Kleinberg, Jon Michael", "Leskovec, Jure"]
year: 2014
venue: "Proceedings of the International World Wide Web Conference (WWW 2014), 925-936"
doi_or_url: 10.1145/2566486.2567997
verified: true
verified_via: https://api.openalex.org/works?search=Can%20cascades%20be%20predicted&per-page=2
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched on OpenAlex and Crossref; metadata, numbers and wording compared with the opened abstract; no retraction or update notice"
    - "platform-employee statement tied to the affiliations on the opened OpenAlex record"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text and with the abstract of another library source; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
The future of a reshare cascade is not hopelessly random. Once part of a cascade has been observed, its further growth can be predicted well.

## Method
A prediction framework applied to Facebook photos: a large sample of the reshare cascades they produced. The task is framed as: given the first reshares, will the cascade keep growing? Feature groups cover content, the original poster, timing and tree structure. The authors also compare separate cascades of the same photo. Record and abstract opened on OpenAlex. The abstract gives no sample size or accuracy figure.

## Key findings
- Prediction of continued growth performs strongly.
- Relative growth becomes more predictable as more reshares are observed.
- Timing and structural features are the key predictors of size.
- Early on, breadth predicts a larger cascade better than depth does.
- Several distinct feature groups reach similar performance.
- Timing features also predict the eventual shape of a cascade.
- Among independent cascades of one photo, the largest can be predicted even though sizes vary greatly.

## Replication and critique
No retraction flag on OpenAlex. The result concerns prediction after a cascade has started. It says little about prediction before posting. [[martin-2016-limits-prediction]] tested that harder question on Twitter and could explain under half of the variance in the size of cascades. The two results fit together: early momentum is informative, initial conditions are not. The data are private Facebook logs, so outsiders cannot rerun the analysis. One platform and one content type were studied. Two of the five authors are listed with the platform's parent company on the OpenAlex record.

## What it changes in the map
Structure is a usable early signal. Early breadth, not early depth, marks cascades that become large. That supports the broadcast picture in [[goel-2016-structural-virality]].

## Cards that depend on it
Structural virality. Forecasting methods for cascade size.
