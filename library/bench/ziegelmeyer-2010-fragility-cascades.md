---
id: ziegelmeyer-2010-fragility-cascades
type: source-note
title: "Fragility of information cascades: an experimental study using elicited beliefs"
authors: ["Ziegelmeyer, Anthony", "Koessler, Frédéric", "Bracht, Juergen", "Winter, Eyal"]
year: 2010
venue: "Experimental Economics, 13(2), 121-145"
doi_or_url: 10.1007/s10683-009-9232-x
verified: true
verified_via: https://api.openalex.org/works/doi:10.1007/s10683-009-9232-x
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "red-team 2026-12-13: reworded one finding that tracked the abstract; removed 'short cascades break easily', which the abstract does not support (the overall break rate is one third)"
---
## Thesis
Theory says a cascade should break as soon as a better-informed person holds contrary information. In the laboratory it mostly does not.

## Method
Two laboratory experiments with matched pairs. Low-informed participants guess in sequence which of two states was drawn. High-informed participants then make the same guess after seeing the low-informed guesses. The second experiment also elicits stated beliefs. In equilibrium the high-informed always follow their own signal and so break any cascade that contradicts it. Details are from the abstract returned by OpenAlex.

## Key findings
- Low-informed participants behaved broadly as predicted, and cascades often emerged.
- Their tendency to join grew with the number of identical guesses observed.
- When a better-informed participant held a signal against the cascade, the cascade ended in only about one case in three.
- After five or more identical guesses, the break rate was 15%.
- Stated beliefs moved further toward the favoured state with every extra matching guess, unlike in equilibrium.

## Replication and critique
OpenAlex flags no retraction. The result opposes the fragility half of the claim: long runs of agreement persuade people more than the model allows. It sits in tension with [[goeree-2007-self-correcting-cascades]], where cascades collapsed often, and with the under-following found by [[weizsacker-2010-follow-others]]. The designs differ: here breaking a cascade requires a better-informed outsider, there it comes from noise among equals. No replication of this specific design was found in my searches on 2026-12-13.

## What it changes in the map
It makes cascade fragility conditional on length. Across all lengths about one third of challenged cascades broke; after five or more matching public choices, even better-informed people tend to go along. A forecast of reversal should weaken as visible agreement lengthens.

## Cards that depend on it
Cascade fragility. Informational cascade. Counting heads as evidence.
