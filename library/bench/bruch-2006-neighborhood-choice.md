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
last_checked: 2026-12-27
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7. Reply full text (PMC4214614, eutils XML) opened: Introduction and Conclusion read against every changed sentence (code error found while preparing the software; findings on continuous functions wrong; strong enough response to racial mix segregates; Detroit-based functions consistent with high segregation; change from 2006 conclusion; mild and strong preference results; rejection of the higher-segregation claim): all hold. arXiv 0801.0719v1 abstract and the OpenAlex records of the 2006 paper, the comment (withdrawal notice) and the reply (no abstract) opened. Fix in place: deps line now also names schelling-tipping, which cites the note since 26 December. wording_check offline 0 hits; own 7-token check against the reply text 0 runs.", verdict: minor}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record and abstract re-fetched on OpenAlex; metadata and all four findings match."
    - "Fix: the 2009 comment by van de Rijt, Siegel and Macy was described as unread. Its preprint abstract (arXiv 0801.0719v1) was opened and its content added: the rebuilt model reversed the result for strong preferences."
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique now reports the authors' 2009 reply from the opened PMC full text (code error, three findings withdrawn, narrower claim kept); Thesis, Method, Key findings and map lines point to it; OpenAlex abstract line corrected; deps line lists citing files"}
---
## Thesis
The Schelling result depends on the shape of the preference rule fed into the simulation. Feed it the preferences people actually report, and race preferences alone may not produce the segregation seen in American cities. That is the 2006 thesis. In 2009 the authors withdrew its second half after finding an error in their code (see Replication and critique).

## Method
Two parts. First, agent-based simulations of household moves under different preference functions: a step (threshold) rule versus rules that respond smoothly to the racial mix of a neighbourhood. Second, survey vignette data on how respondents rate neighbourhoods of varying composition, used to see which rule real people follow. Record and abstract read on OpenAlex. Sample sizes were not on the opened page. The authors' 2009 reply was read in full in the PubMed Central author manuscript (PMC4214614, opened 2026-12-26).

## Key findings
These are the results as published in 2006. The authors corrected bullets 1, 2 and 4 in 2009; see Replication and critique.
- In the authors' simulations, high segregation appears only under threshold-shaped preferences.
- When agents make fine-grained distinctions between neighbourhoods, preferences alone do not segregate the simulated city.
- The vignette data show smooth, continuous responses to racial composition, not a threshold.
- Conclusion: race preferences by themselves may be too weak an explanation for observed segregation levels.

## Replication and critique
No retraction (OpenAlex). The simulation result was challenged in the same journal by van de Rijt, Siegel and Macy (2009, doi 10.1086/588795), and the authors answered (2009, doi 10.1086/597599). The reply's OpenAlex record has no abstract; the comment's abstract field holds an arXiv withdrawal notice. The comment's preprint abstract was opened at https://export.arxiv.org/abs/0801.0719v1. The commenters rebuilt the model and report that the published results for linear and empirical preferences were incorrect. In their runs, smooth preferences gave integration only when ethnic preference was weak relative to chance. With strong preferences, linear rules gave more segregation than threshold rules, the reverse of the finding above. The reply is open as an author manuscript (PMC4214614; full text opened 2026-12-26 at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4214614&retmode=xml). In it Bruch and Mare report that they found an error in their simulation code while preparing it for release. They state that their 2006 results for continuous preference functions were wrong, and they give corrected runs. They agree with the commenters on two points: a continuous function with a strong enough response to racial mix produces segregation, and the preference functions estimated from the Detroit survey data are consistent with high segregation. Their conclusion accepts that realistic preferences can lead to high segregation and calls this a change from 2006. They keep a narrower claim: the shape of the preference function still affects segregation dynamics. With mild preferences a threshold rule segregates more than a continuous one. With strong preferences both segregate, and the continuous rule gets there faster. They reject the commenters' report that continuous rules end more segregated than threshold rules. So Key findings bullets 1, 2 and 4 are withdrawn by their own authors, not merely disputed. Bullet 3, the vignette result, is not withdrawn. Do not cite this paper as evidence that smooth or measured preferences prevent segregation. Field tests of tipping are also split: see [[card-2008-tipping-segregation]] and [[easterly-2009-racial-tipping-point]].

## What it changes in the map
It is the standard example of confronting an agent-based model with data on its micro rule. The lesson for the map: a simulation outcome can hinge on one functional form, so the rule must be measured, not assumed. The 2009 correction adds a second lesson: one coding error produced a published result, and it came to light when another team rebuilt the model and the authors prepared their code for release. It tests [[schelling-1971-dynamic-models-segregation]]; after the correction it no longer counts against it.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[agent-based-models]]`, `[[schelling-tipping]]`; methods: `[[simulation]]`; other notes: `[[schelling-1971-dynamic-models-segregation]]`, `[[schelling-1978-micromotives]]`.
