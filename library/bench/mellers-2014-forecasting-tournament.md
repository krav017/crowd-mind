---
id: mellers-2014-forecasting-tournament
type: source-note
title: "Psychological Strategies for Winning a Geopolitical Forecasting Tournament"
authors: ["Mellers, Barbara A.", "Ungar, Lyle", "Baron, Jonathan A.", "Ramos, Jaime", "Gürçay, Burcu", "Fincher, Katrina M.", "Scott, Sydney", "Moore, Don A.", "Atanasov, Pavel Dimitrov", "Swift, Samuel A.", "Murray, Terry", "Stone, Eric M.", "Tetlock, Philip E."]
year: 2014
venue: "Psychological Science, 25(5), 1106-1115"
doi_or_url: 10.1177/0956797614524255
verified: true
verified_via: https://api.openalex.org/works?search=Psychological%20strategies%20for%20winning%20a%20geopolitical%20forecasting%20tournament&per-page=2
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
    - "Red-team re-audit 2026-12-13: OpenAlex and Europe PMC records re-fetched; metadata, the top 2% figure and all findings match the abstract. Minor fix: 'randomly assigned' is not in the abstract and the open copy could not be fetched, so the Method now says only what the opened pages support. Hauenstein 2024 abstract re-fetched; the critique is stated fairly."
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "Edit checked: independence_group tetlock-forecasting. Crossref author list re-fetched: 13 authors ending with Tetlock. Shared author confirmed."
librarian_fix_r7:
  date: '2026-12-20'
  agent: librarian
  opened:
  - 'https://api.openalex.org/works/doi:10.1177/0956797614524255 (200): title, 13 authors, 2014, is_retracted false; abstract rebuilt and read.'
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200, 120,192 bytes): Katsagounos 2021 full text; section 4.3 with Fig. 3 and Fig. 5, and section 5, re-read.'
  changed:
  - location: Replication and critique, last sentence
    old_gist: 'An outside team found supporting evidence in a small pool (katsagounos-2021), placed right after the training sentences, so it read as support for training.'
    new_gist: 'Limited to identification. Training: equal superforecaster count (one per arm), top 10% and 25% band gains not significant on all four metrics (section 4.3, Fig. 3); only whole-distribution tests favour the trained arm (section 4.3, Fig. 5); section 5 calls it inconclusive. Matches the katsagounos-2021 librarian_fix_r7.'
  - location: Method, second sentence
    old_gist: 'Pre-existing wording shared a run of 7 or more words with the source text.'
    new_gist: 'Same facts reworded; no meaning or number changed.'
  run_check: 'Whole body (frontmatter excluded) against the Mellers OpenAlex abstract and the PMC7333631 full text, both fetched 2026-12-20, lowercase word tokens: no shared run of 7 or more words.'
recheck_r7:
  date: '2026-12-20'
  agent: skeptic
  verdict: pass
  scope: librarian_fix_r7 (Replication and critique last sentences, Method sentence 2) and the whole note
  opened:
  - 'https://api.openalex.org/works/doi:10.1177/0956797614524255 (200): 13 authors, 2014, is_retracted false; abstract rebuilt.'
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200): Katsagounos sections 4.3 and 5.'
  checked:
  - 'Method and Key findings against the abstract: five groups, 2-year tournament, training, teaming and tracking of the year-1 top 2%, calibration and resolution, best forecasts both years with statistical aggregation. Match; no assignment or sample claim beyond the abstract.'
  - 'Katsagounos sentences: one superforecaster per arm, 10% and 25% band gaps not significant on any of four metrics (section 4.3, Fig. 3), whole-distribution tests only (Fig. 5), inconclusive (section 5). Match the full text and the twins.'
  - 'Copied-run check, body against the Mellers abstract and the Katsagounos full text: no shared run of 7 words.'
  - 'Strict YAML loader: no duplicate keys.'
  fixes: []
---
## Thesis
Forecast accuracy on world events can be raised by three behavioural steps: train people in probability, put them in teams, and group the best performers together.

## Method
Field experiment inside a 2-year geopolitical forecasting tournament in which five university groups competed. This group tested training and teaming conditions as experimental manipulations and, in year 2, moved the year-1 top 2% into elite teams. Accuracy was scored on calibration and resolution. Record and abstract opened on OpenAlex. The number of forecasters and the assignment procedure are not in the abstract. Whether assignment was random was not verified on an opened page.

## Key findings
- Probability training, team collaboration and tracking each improved calibration and resolution.
- Training taught reference classes and averaging of estimates.
- Combined with statistical aggregation, these methods gave the best forecasts in both years.
- No effect sizes appear in the abstract.

## Replication and critique
No retraction (OpenAlex). The main critique is [[hauenstein-2024-teams-training]], a reanalysis of the same data. With an item response model and controls for extraneous variables, the training and teaming effects shrank, vanished or reversed. The training effect was re-estimated over four years by the same lab in [[chang-2016-forecasting-training]]. An outside team, working with a small pool over 9 months, backs only the identification side: consistently accurate forecasters could be found ([[katsagounos-2021-superforecasting-reality-check]]). It does not back the training effect at the level of top forecasters. Its extra-training arm yielded the same count of superforecasters (one per arm), and its larger counts in the top 10% and 25% bands were not statistically significant on any of four scoring metrics (section 4.3, Fig. 3). Only tests on the whole score distribution favoured the trained arm (section 4.3, Fig. 5), and section 5 calls the training analysis inconclusive.

## What it changes in the map
It is the primary experimental source for the claim that forecasting is trainable. After the 2024 reanalysis, the trainable part must be held more loosely than the stable-skill part.

## Cards that depend on it
Forecasting skill and calibration, see [[tetlock-2015-superforecasting]]. Team aggregation, see also [[surowiecki-2004-wisdom-of-crowds]].
