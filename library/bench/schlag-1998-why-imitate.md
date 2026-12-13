---
id: schlag-1998-why-imitate
type: source-note
title: "Why Imitate, and If So, How? A Boundedly Rational Approach to Multi-armed Bandits"
authors: ["Schlag, Karl H."]
year: 1998
venue: "Journal of Economic Theory, 78(1), 130-156"
doi_or_url: 10.1006/jeth.1997.2347
verified: true
verified_via: https://ideas.repec.org/a/eee/jetheo/v78y1998i1p130-156.html
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: theory
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Crossref record re-fetched: 78(1), 130-156, 1998. Crossref holds the short title; the subtitle is confirmed on the RePEc page. Abstract re-read on RePEc, which marks it as taken from another version of the paper."
    - "Both findings are in that abstract. No numbers. evidence_type theory is honest."
    - "Wording follows the order of the abstract but shares no 5-word run with it. Passed."
    - "Mesoudi 2011 record re-fetched on Crossref; title matches. No abstract served, so the note rightly cites the title only."
---
## Thesis
If you can remember little and can watch one other person, the best rule is to copy that person only when they did better than you, and to do so with a probability that grows in step with how much better they did.

## Method
Mathematical theory. A finite population repeatedly chooses among actions with uncertain payoffs. Between choices each person sees how one other person fared. The paper searches among limited-memory rules for those that raise expected payoffs whatever the payoff distribution is. The Crossref record confirmed the bibliographic data. The abstract was read on the RePEc page, which marks it as borrowed from another version of the same paper.

## Key findings
- One rule beats all others with the required property: imitate a better performer with probability proportional to the payoff gap.
- When everyone uses this rule, the population as a whole behaves approximately like the replicator dynamic.
- These are proofs, not measurements. No empirical numbers.

## Replication and critique
No retraction flag on OpenAlex. A proof is not replicated, but its assumptions can fail. The rule needs observed payoffs to be visible and comparable. It assumes a single observed model and minimal memory. Experiments show people depart from it: in [[mcelreath-2008-payoff-frequency-strategies]] most participants mixed payoff information with frequency information, and in [[molleman-2014-learning-strategy-differences]] a share of people ignored payoffs altogether. The title of Mesoudi (2011), Evolution and Human Behavior 32(5), 334-342, DOI 10.1016/j.evolhumbehav.2010.12.001, states that payoff-biased learning is adaptive but underused; only its record was opened. Watson and colleagues (2021), Games 12(4), 89, DOI 10.3390/g12040089, abstract opened on OpenAlex, reports payoff bias in an online social dilemma game but calls the effect small.

## What it changes in the map
It gives payoff-biased learning a formal founding source from economics, independent of the cultural-evolution school of [[richerson-2004-not-by-genes-alone]]. It also explains why payoff copying matters at crowd scale: it makes better options spread the way fitter types spread under selection.

## Cards that depend on it
Payoff-biased learning (founding source, mechanism).
