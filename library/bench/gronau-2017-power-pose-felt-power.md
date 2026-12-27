---
id: gronau-2017-power-pose-felt-power
type: source-note
title: "A Bayesian model-averaged meta-analysis of the power pose effect with informed and default priors: the case of felt power"
authors: ["Gronau, Quentin F.", "Van Erp, Sara", "Heck, Daniel W.", "Cesario, Joseph", "Jonas, Kai J.", "Wagenmakers, Eric-Jan"]
year: 2017
venue: "Comprehensive Results in Social Psychology, 2(1), 123-138"
doi_or_url: 10.1080/23743603.2017.1326760
verified: true
verified_via: https://api.openalex.org/works/doi:10.1080/23743603.2017.1326760
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: meta-analysis
independence_group: crsp-power-pose-special-issue
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "none; record re-fetched and abstract compared with the note"
librarian_wording_p8: {date: 2026-12-20, runs: 3, change: "reworded runs shared with the source text; no fact changed"}
redteam_fix_r1: {date: 2026-12-26, changed: "deps line: the stale planned-claim line replaced by the claim that cites the note today"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full fresh review; git diff ebc3b01 read line by line. OpenAlex and Crossref records opened today: title, six authors, 2(1) 123-138, no retraction flag or update notice. Abstract: six preregistered studies from one special issue, outcome felt power, averaging over fixed and random effects, default and informed priors, very strong evidence overall and only moderate among participants unfamiliar with the effect. The three reworded sentences keep these facts. Editorial (doi 10.1080/23743603.2017.1342447) opened on OpenAlex: 28 authors, Carney among them, stub abstract. The linked ranehill, simmons and cuddy notes agree with what is said of them. evidence_type and group are right. Deps line checked by grep. No run of 6 or more words shared with the abstract.", verdict: pass}
---
## Thesis
Across preregistered studies, expansive poses do make people report feeling more powerful. The evidence is weaker among people who have not heard of power posing.

## Method
A Bayesian meta-analysis. It pools six studies, all preregistered and all from one journal special issue. Abstract read via OpenAlex. Using only preregistered studies removes publication bias as a worry. The outcome was self-reported felt power only. The model averaged over fixed-effect and random-effects versions, with default and informed priors. The abstract gives no pooled effect size or participant count.

## Key findings
- The evidence that posing affects felt power is very strong.
- Among participants who did not already know of the effect, the evidence is only moderate.
- The paper does not analyse hormones or behaviour.

## Replication and critique
The special issue's closing editorial (Jonas and 27 co-authors, 2017, DOI 10.1080/23743603.2017.1342447, Crossref record opened) includes the first original author, Carney. Its abstract is a stub, so its summary of the hormone and behaviour results is not recorded here. The felt-power result fits the defence in [[cuddy-2018-postural-feedback-p-curve]]. It does not rescue the claims tested and rejected in [[ranehill-2015-power-posing-robustness]] and [[simmons-2017-power-posing-p-curve]]. The drop to moderate evidence among naive participants leaves room for a demand effect: people who know the idea may report what they think they should feel. OpenAlex does not flag a retraction.

## What it changes in the map
It marks the surviving part of power posing: a self-report shift, possibly inflated by expectation. The map should separate this from the dead hormone and risk claims.

## Cards that depend on it
As of 2026-12-26 these files cite the note: claim [[power-posing]]. No card cites it.
