---
id: state-2015-equal-sign
type: source-note
title: "The Diffusion of Support in an Online Social Movement: Evidence from the Adoption of Equal-Sign Profile Pictures"
authors: ["State, Bogdan", "Adamic, Lada"]
year: 2015
venue: "Proceedings of the 18th ACM Conference on Computer Supported Cooperative Work and Social Computing (CSCW 2015), 1741-1750"
doi_or_url: 10.1145/2675133.2675290
verified: true
verified_via: https://api.openalex.org/works/doi:10.1145/2675133.2675290
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0202 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2312202121 (200): St-Onge, Hebert-Dufresne and Allard, abstract read.'
  changed:
  - 'Replication and critique: method caution added from the model study of varied transmission rates.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. New St-Onge sentences checked against the abstract re-fetched at OpenAlex (doi 10.1073/pnas.2312202121): ignored variation in transmission makes a simple contagion look superlinear; a model and inference study with no reanalysis of these data; this note's Method relates adoption to the count of adopting friends, so the exposure-curve caution applies.", verdict: pass}
---
## Thesis
A public act of political support on Facebook spread like a threshold process. Most people changed their profile picture only after seeing several friends do so.

## Method
Observational study of Facebook data from March 2013, when users switched their profile picture to an equals sign in support of same-sex marriage. The abstract puts the number of adopters at 3 million. The authors related each user's adoption to the number of friends who had already adopted, to demographics and to the user's general habit of changing pictures, then simulated a threshold model. Record and abstract opened via OpenAlex.

## Key findings
- Most adopters had observed several friends change their picture before acting.
- Adoption depended on the number of adopting friends, on demographic traits and on individual propensity to change pictures.
- A simulated model with thresholds that differ between people reproduced the adoption curve.
- The abstract gives no threshold values.

## Replication and critique
No retraction (OpenAlex). The study is independent of the Centola lab and uses a visible, mildly costly political act, which is closer to the claim than hashtag use. It is observational: friends resemble each other, so homophily and shared exposure to news can produce the same pattern without any reinforcement. The analysis relies on Facebook's internal data. Compare [[ugander-2012-structural-diversity]], also on Facebook, where the number of distinct friend groups mattered more than the number of friends. [[st-onge-2023-nonlinear-bias]] adds a method caution: when transmission rates differ between settings and the analysis ignores this, a simple contagion can look complex. Observational exposure curves like the one here are open to that bias. That paper is a model study and did not reanalyse these data.

## What it changes in the map
Field evidence at very large scale that an identity-signalling act needs several adopting contacts. Counts as supporting but confounded evidence.

## Cards that depend on it
Complex contagion. Threshold models. Online movement participation. Visible signals of support.
