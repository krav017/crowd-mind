---
id: grossmann-2023-societal-change-forecasts
type: source-note
title: "Insights into the accuracy of social scientists' forecasts of societal change"
authors: ["The Forecasting Collaborative", "Grossmann, Igor", "Rotella, Amanda", "Hutcherson, Cendri A.", "Sharpinskyi, Konstantyn", "Varnum, Michael E. W.", "Achter, Sebastian", "Dhami, Mandeep K."]
year: 2023
venue: "Nature Human Behaviour, 7(4), 484-501"
doi_or_url: 10.1038/s41562-022-01517-1
verified: true
verified_via: https://api.openalex.org/works?per-page=3&search=Insights%20into%20the%20accuracy%20of%20social%20scientists%27%20forecasts%20of%20societal%20change
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record and abstract re-fetched on OpenAlex by DOI; 86 and 120 teams, 359 and 546 forecasts, 802 lay people and 140 authors all match"
    - "domain list reworded because it followed the abstract's wording too closely"
    - "evidence_type kept: the forecasts were preregistered and the collaboration is large; the abstract does not say the analysis plan was preregistered"
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "Edited reproduction paragraph checked against the I4R report and response PDFs (Zenodo record 24893775, opened 2026-12-13): about 20 hours against 12, file-structure problems, two dat_long.csv versions, broad preregistration match, 101 of 726 (13.9%), response dated 6 December 2025 with the package-update and heuristic-forecast points. All match. Abstract re-fetched: 86/359, 120/546, 802 lay people unchanged."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Social scientists, as a group, do not forecast change in society better than simple statistical rules or lay people do. Being an expert in the field is not enough. What helps is narrow domain expertise, simple models and the use of past data.

## Method
Two forecasting tournaments. Teams of social scientists received historical trend data and filed preregistered monthly forecasts for one year. The series covered political ideology and polarization, life satisfaction, social media sentiment, and bias linked to gender and race. Tournament 1 had 86 teams and 359 forecasts. Tournament 2, six months later with a chance to update on new data, had 120 teams and 546 forecasts. Benchmarks were historical means, random walks, linear regressions, and the pooled forecasts of 802 members of the public. The Crossref record lists 140 authors; the first 8 are given above.

## Key findings
- On average, scientists' forecasts were no more accurate than the simple statistical benchmarks.
- They were also no more accurate than the aggregate of the lay sample.
- Four things went with better team forecasts: expertise in the specific domain, an interdisciplinary team, simpler models, and forecasts grounded in prior data.
- The abstract reports no effect sizes, so none are recorded here.

## Replication and critique
- No retraction flag in OpenAlex or Crossref.
- Computational reproduction, 2026: one Institute for Replication report, archived twice (Zenodo 10.5281/zenodo.24893774 and OSF 10.17605/osf.io/mepbv; the two report PDFs have the same checksum). Read by the librarian on 2026-12-13 from https://zenodo.org/api/records/24893774 and https://api.osf.io/v2/nodes/mepbv/files/osfstorage/. The reproducers could not reproduce the results from the public repository after about 20 hours (planned budget 12), citing unclear file structure, two different versions of one data file and scripts that did not run through. They found the paper broadly matched its preregistration. A planned robustness test stopped because 101 of 726 team-domain-phase sets (13.9%) had constant forecasts. The authors' response (dated 6 December 2025) says every analysis reproduces when the README is followed, attributes one error to a package update, and says constant forecasts were deliberate forecasting rules. Outcome disputed; no third-party check found. Note: [[martinovici-2026-forecasting-collaborative-reproduction]].
- Limit: forecasts were of monthly time series over one year that included the COVID-19 period. The result may not carry to other horizons or question types.
- It does not contradict [[mellers-2015-superforecasters]]: that work selects the best individuals, this one scores the average expert team.

## What it changes in the map
It is the strongest recent evidence that credentials do not predict forecast accuracy, in line with [[tetlock-2005-expert-political-judgment]]. Forecast cards should start from a base-rate or trend benchmark and require any judgment to beat it.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[forecasting-and-calibration]]`, `[[wisdom-of-crowds]]`; claims: `[[forecasting-accuracy-differences-persist]]`, `[[forecasting-skill-is-real-and-trainable]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-model-ensembles-share-errors]]`, `[[review]]`; methods: `[[forecasting]]`; other notes: `[[martinovici-2026-forecasting-collaborative-reproduction]]`.

Forecasting and calibration; expert judgment; base rates.
