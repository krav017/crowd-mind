---
id: banerjee-1992-herd-behavior
type: source-note
title: "A Simple Model of Herd Behavior"
authors: ["Banerjee, Abhijit V."]
year: 1992
venue: "The Quarterly Journal of Economics, 107(3), 797-817"
doi_or_url: 10.2307/2118364
verified: true
verified_via: https://api.crossref.org/works/10.2307/2118364
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: theory
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0052 (L-A); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1257/000282805775014317 (200): Drehmann and colleagues, abstract read; flexible price prevented herding.'
  changed:
  - 'Replication and critique: the Drehmann 2005 study is now linked to its note; the stale no-note clause is cut. No fact changed.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; wording_check offline: 0 prose hits, 0 quote-rule hits. Link-only change: DOI equals doi_or_url of drehmann-2005-herding-contrarian-internet; abstract re-fetched at OpenAlex today: a flexible market price prevents herding.", verdict: pass}
---
## Thesis
People who choose in sequence and can see earlier choices will rationally copy them, because earlier choosers may know something. The result is herding, and the herd wastes information.

## Method
A formal model, no data. Each decision maker has possibly useful private information and observes the decisions, not the information, of those who went before. The paper derives the optimal decision rule and the equilibrium. The summary here follows the abstract read on OpenAlex (https://api.openalex.org/works/doi:10.2307/2118364).

## Key findings
- Optimizing individuals end up doing what others do instead of acting on their own information.
- The equilibrium is inefficient: private information that would help later deciders is never revealed.
- The paper is purely theoretical. It reports no sample and no effect size.

## Replication and critique
Crossref and OpenAlex show no retraction. The model appeared in the same year as [[bikhchandani-1992-informational-cascades]], which reaches the same core result independently and adds the point that such herds are fragile. Laboratory tests followed: [[anderson-1997-cascades-laboratory]] found cascades forming, while [[weizsacker-2010-follow-others]] and [[goeree-2007-self-correcting-cascades]] show that real subjects lean on their own signal more than the model's agents do. Theory proves that herding can be rational; it does not show how often it is. Skeptic addition: the model has fixed costs of acting and no price. An internet experiment with a flexible market price, [[drehmann-2005-herding-contrarian-internet]], found that the price prevented herding.

## What it changes in the map
It is one of the two founding proofs that herding needs no irrationality. It lets the map separate rational copying from conformity pressure and from reputational herding as in [[scharfstein-1990-herd-behavior-investment]].

## Cards that depend on it
Informational cascade. Rational herding. Information loss in sequential choice.
