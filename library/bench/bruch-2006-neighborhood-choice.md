---
id: bruch-2006-neighborhood-choice
type: source-note
title: "Neighborhood Choice and Neighborhood Change"
authors: ["Bruch, Elizabeth E.", "Mare, Robert D."]
year: 2006
venue: "American Journal of Sociology, 112(3), 667-709"
doi_or_url: 10.1086/507856
verified: true
verified_via: https://api.openalex.org/works/doi:10.1086/507856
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
  notes:
    - "Record and abstract re-fetched on OpenAlex; metadata and all four findings match."
    - "Fix: the 2009 comment by van de Rijt, Siegel and Macy was described as unread. Its preprint abstract (arXiv 0801.0719v1) was opened and its content added: the rebuilt model reversed the result for strong preferences."
---
## Thesis
The Schelling result depends on the shape of the preference rule fed into the simulation. Feed it the preferences people actually report, and race preferences alone may not produce the segregation seen in American cities.

## Method
Two parts. First, agent-based simulations of household moves under different preference functions: a step (threshold) rule versus rules that respond smoothly to the racial mix of a neighbourhood. Second, survey vignette data on how respondents rate neighbourhoods of varying composition, used to see which rule real people follow. Record and abstract read on OpenAlex. Sample sizes were not on the opened page.

## Key findings
- In the authors' simulations, high segregation appears only under threshold-shaped preferences.
- When agents make fine-grained distinctions between neighbourhoods, preferences alone do not segregate the simulated city.
- The vignette data show smooth, continuous responses to racial composition, not a threshold.
- Conclusion: race preferences by themselves may be too weak an explanation for observed segregation levels.

## Replication and critique
No retraction (OpenAlex). The simulation result was challenged in the same journal by van de Rijt, Siegel and Macy (2009, doi 10.1086/588795), and the authors answered (2009, doi 10.1086/597599). Neither record carries an abstract on OpenAlex. The comment's preprint abstract was opened at https://export.arxiv.org/abs/0801.0719v1. The commenters rebuilt the model and report that the published results for linear and empirical preferences were incorrect. In their runs, smooth preferences gave integration only when ethnic preference was weak relative to chance. With strong preferences, linear rules gave more segregation than threshold rules, the reverse of the finding above. The reply was not read. Treat the claim that smooth preferences prevent segregation as disputed, and do not cite this paper against Schelling without the comment. Field tests of tipping are also split: see [[card-2008-tipping-segregation]] and [[easterly-2009-racial-tipping-point]].

## What it changes in the map
It is the standard example of confronting an agent-based model with data on its micro rule. The lesson for the map: a simulation outcome can hinge on one functional form, so the rule must be measured, not assumed. It tests [[schelling-1971-dynamic-models-segregation]].

## Cards that depend on it
Agent-based models. Schelling tipping. Micro-macro inference errors.
