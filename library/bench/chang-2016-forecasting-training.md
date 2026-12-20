---
id: chang-2016-forecasting-training
type: source-note
title: "Developing expert political judgment: The impact of training and practice on judgmental accuracy in geopolitical forecasting tournaments"
authors: ["Chang, Welton", "Chen, Eva", "Mellers, Barbara A.", "Tetlock, Philip E."]
year: 2016
venue: "Judgment and Decision Making, 11(5), 509-526"
doi_or_url: 10.1017/s1930297500004599
verified: true
verified_via: https://api.openalex.org/works?search=Developing%20expert%20political%20judgment%3A%20The%20impact%20of%20training%20and%20practice%20on%20judgmental%20accuracy%20in%20geopolitical%20forecasting%20tournaments&per-page=2
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: tetlock-forecasting
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "Edit checked: independence_group tetlock-forecasting. Crossref author list re-fetched: Chang, Chen, Mellers, Tetlock. Shared author confirmed."
librarian_fix_r7:
  date: '2026-12-20'
  agent: librarian
  opened:
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200): Katsagounos full text, sections 3, 3.1, 4.3 and 5, re-read for this twin.'
  changed:
  - location: Replication and critique, last sentence
    old_gist: 'Katsagounos reports a positive training signal from a different team, labelled preliminary.'
    new_gist: 'Katsagounos randomly allocated experts to two arms; extra 20-minute training gave no significant gain in superforecaster or top-forecaster counts; only whole-distribution tests favoured the trained arm; authors call it inconclusive. Matches the fixed Katsagounos note.'
recheck_r7:
  date: '2026-12-20'
  agent: skeptic
  verdict: pass
  scope: librarian_fix_r7 (Replication and critique, Katsagounos sentence) and the whole note
  opened:
  - 'https://api.openalex.org/works/doi:10.1017/s1930297500004599 (200): abstract rebuilt; is_retracted false.'
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200, 120,192 bytes): Katsagounos sections 3, 4.3 and 5.'
  checked:
  - 'Key findings against the abstract: under one hour, 6 to 11% Brier gain over control, four years, ability and practice largely independent, lower-bound reading, components not isolated. Match.'
  - 'Katsagounos sentence against the full text: random allocation (section 3), no significant gain in superforecaster or top-forecaster counts (section 4.3, Fig. 3), only the whole-distribution tests favour the trained arm (section 4.3, Fig. 5), inconclusive (section 5). Matches; agrees with the katsagounos note, the mellers-2014 note, the card and exam Q99.'
  - 'Copied-run check, body against the Chang abstract and the Katsagounos full text: no shared run of 7 words.'
  - 'Strict YAML loader: no duplicate keys.'
  fixes: []
---
## Thesis
A short debiasing tutorial makes geopolitical forecasts measurably more accurate, and the gain repeats year after year.

## Method
Analysis of a 4-year series of forecasting tournaments sponsored by the United States intelligence community. Forecasters who took a training module lasting under one hour were compared with a control condition on Brier scores. Record and abstract opened on OpenAlex. Sample size is not in the abstract.

## Key findings
- Training improved Brier-score accuracy by 6 to 11% over control, consistently across the years.
- Cognitive ability and practice each added to accuracy, largely independently of training.
- The authors treat the gain as a lower bound, given how brief the training was.
- Which part of the module did the work was not isolated.

## Replication and critique
No retraction (OpenAlex). Same lab and tournament as [[mellers-2014-forecasting-tournament]], so it is a within-project repeat, not an independent replication. [[hauenstein-2024-teams-training]] reanalysed the first 2 years and found the training effect weakened or reversed once extraneous variables were controlled. [[katsagounos-2021-superforecasting-reality-check]], a different team that randomly allocated experts to two training arms, found that about 20 minutes of extra training gave no significant gain in the number of superforecasters or top forecasters; only tests on the whole score distribution favoured the trained arm, and the authors call the training analysis inconclusive.

## What it changes in the map
It gives the only verified effect size for forecasting training in the library. The size is modest. Read it with the 2024 reanalysis beside it.

## Cards that depend on it
Forecasting skill and calibration, see [[tetlock-2015-superforecasting]]. Debiasing interventions.
