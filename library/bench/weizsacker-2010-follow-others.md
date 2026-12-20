---
id: weizsacker-2010-follow-others
type: source-note
title: "Do We Follow Others when We Should? A Simple Test of Rational Expectations"
authors: ["Weizsäcker, Georg"]
year: 2010
venue: "American Economic Review, 100(5), 2340-2360"
doi_or_url: 10.1257/aer.100.5.2340
verified: true
verified_via: https://api.crossref.org/works/10.1257/aer.100.5.2340
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: meta-analysis
independence_group: weizsacker-social-learning
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'library notes ziegelmeyer-2013-weizsacker-comment (DOIs match the ones named here; statements compared with each note).'
  changed:
  - 'Studies named by DOI or record address are now links to their notes: ziegelmeyer-2013-weizsacker-comment. No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note.", verdict: pass}
---
## Thesis
Laboratory subjects do not herd too much. They herd too little: when the evidence says to follow others against one's own signal, most do not.

## Method
A meta-dataset pooling 13 social learning experiments. For each situation the author computes which action paid best empirically, given everything the player could see, then tests with a regression whether choices match rational expectations. Figures come from the abstract in the Crossref record.

## Key findings
- Where following others against one's own signal was the better choice, players got it wrong in the majority of cases and lost a substantial share of earnings.
- The average player went against the own signal only when the odds that it was wrong exceeded 2:1. Rational expectations imply 1:1.
- The regression test strongly rejects rational expectations.

## Replication and critique
Crossref lists no retraction. A published comment, [[ziegelmeyer-2013-weizsacker-comment]], re-estimates payoffs using the true information parameters. It confirms the violation of rational expectations but finds the deviations significantly smaller than reported here. The pooled studies are small-stakes urn games. [[kubler-2004-limited-depth-reasoning]] shares an author and is not independent. [[goeree-2007-self-correcting-cascades]] independently finds the same overweighting of private signals. [[ziegelmeyer-2010-fragility-cascades]] finds the reverse stickiness for long cascades.

## What it changes in the map
It is the main opposing and limiting source for the claim that rational people herd on thin information. The model is right that following can be optimal; real people under-follow. Crowd herding in the wild therefore needs more than pure Bayesian updating, such as conformity pressure or payoff links.

## Cards that depend on it
Informational cascade. Overweighting of private information. Rational herding.
