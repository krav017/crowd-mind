---
id: katsagounos-2021-superforecasting-reality-check
type: source-note
title: "Superforecasting reality check: Evidence from a small pool of experts and expedited identification"
authors: ["Katsagounos, Ilias", "Thomakos, Dimitrios D.", "Litsiou, Konstantia", "Nikolopoulos, Konstantinos I."]
year: 2021
venue: "European Journal of Operational Research, 289(1), 107-117"
doi_or_url: 10.1016/j.ejor.2020.06.042
verified: true
verified_via: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1016%2Fj.ejor.2020.06.042%22&format=json&resultType=core
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: replication
independence_group: 
status: draft
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
    - "added to Replication and critique: the replication label is conceptual, not direct"
    - "2026-12-13: sample, question counts and confirmed-forecaster counts added from the full text (PMC7333631); replication type kept as conceptual"
redteam_r7:
  verdict: fail
  date: '2026-12-20'
  reviewer: skeptic
  opened:
  - 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1016%2Fj.ejor.2020.06.042%22&format=json&resultType=core (200): title, four authors, EJOR 289(1) 107-117, PMC7333631; abstract read.'
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200, 120,192 bytes): full text read, sections 3, 4.1, 4.3 and 5.'
  - 'https://api.openalex.org/works/doi:10.1016/j.ejor.2020.06.042 (200) and https://api.crossref.org/works/10.1016/j.ejor.2020.06.042 (200): is_retracted false; no update-to or relation; updates filter empty; 28 citing works, none a reply.'
  reasons:
  - 'Key findings, second bullet: ''A 20-minute training session was associated with more superforecasters being identified. The authors call this evidence preliminary.'' The full text the note cites says otherwise (section 4.3, Fig. 3 and the text after it): each group had the same number of superforecasters, one; group B, with the extra training, had more top forecasters in the 10% bin (9 against 7) and the 25% bin (24 against 14), but the authors state these differences are not statistically significant, for all four metrics, and conclude that more training does not necessarily lead to more top forecasters. Only the stochastic-dominance tests on the whole score distribution favour group B, and section 5 says the RQ2 evidence was sufficient only for the whole distribution. The bullet repeats the abstract''s framing against the body of the paper. Fix: state the equal superforecaster count, the non-significant bin differences and the distribution-level result, each at its section.'
  - 'Copied wording. Method: ''The abstract reports a starting pool of 314 experts and an identification phase of 9 months.'' It shares the 9-word run ''pool of 314 experts and an identification phase of'' with the abstract. Fix: rewrite in own words.'
  - 'Twins that repeat the training reading and need the same fix: library/bench/chang-2016-forecasting-training.md line 46 (''reports a positive training signal from a different team, labelled preliminary''); map/5-judgment-uncertainty/forecasting-mimesis/forecasting-and-calibration.md line 61; ledger/claims/forecasting-skill-is-real-and-trainable.md line 14 (grade_history reason).'
  checked: '195 of 314 fully engaged (64%), 86 and 109 by group, 14 questions (6 and 8), Brier scoring, 2 confirmed in the top 2% and 8, 16 and 38 in the 5%, 10% and 25% bands, more than 5,000 participants and 260 superforecasters: all match the full text. No preregistration found.'
  not_changed: Body not edited.
---
## Thesis
The superforecaster result should hold in ordinary organisations, with few experts and little time, or it has little practical use. This study tests that and reports that it holds.

## Method
A forecasting experiment run by a team outside the original project. The abstract reports a starting pool of 314 experts and an identification phase of 9 months. Some participants received about 20 minutes of extra training. Record opened on OpenAlex, which dates online publication to July 2020; abstract read on Europe PMC.

## Key findings
- Consistently accurate forecasters could be identified in a small pool and in a short period.
- A 20-minute training session was associated with more superforecasters being identified. The authors call this evidence preliminary.
- The abstract gives no accuracy scores.
- Added by the skeptic from the full text (PMC7333631, opened at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 on 2026-12-13): 195 of the 314 registered experts stayed fully engaged. There were 14 questions, 6 to identify top forecasters and 8 to confirm them, scored with Brier scores. 2 forecasters were confirmed in the top 2% band. 8, 16 and 38 were confirmed in the top 5%, 10% and 25% bands. No significance test of persistence was found in the text and no preregistration is stated. The elite result rests on 2 people; the 25% band is the broader evidence that early rank carried over.
- The abstract describes the original project as having more than 5,000 participants and 260 superforecasters.

## Replication and critique
No retraction (OpenAlex). This is the only independent test of the superforecasting hypothesis found in this search. Limits: one study, a small pool, 9 months, and no accuracy numbers in the abstract. It was not checked whether the questions and scoring match the original tournament in [[mellers-2015-superforecasters]]. The training result is weaker than the identification result and faces the critique in [[hauenstein-2024-teams-training]]. Added by the skeptic: the replication label is kept because an outside team ran a new test of the same hypothesis. It is a conceptual replication in a different setting, not a direct one, and the abstract shows no accuracy scores. A search of works citing [[hauenstein-2024-teams-training]] on OpenAlex found no reply that bears on this study.

## What it changes in the map
It lets the claim rest on more than one lab. The existence of consistent forecasters now has an outside confirmation; trainability has only a preliminary one.

## Cards that depend on it
Forecasting skill and calibration, see [[tetlock-2015-superforecasting]].
