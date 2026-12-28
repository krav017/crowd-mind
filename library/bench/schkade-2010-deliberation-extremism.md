---
id: schkade-2010-deliberation-extremism
type: source-note
title: "When Deliberation Produces Extremism"
authors: ["Schkade, David", "Sunstein, Cass R.", "Hastie, Reid"]
year: 2010
venue: "Critical Review"
doi_or_url: 10.1080/08913811.2010.508634
verified: true
verified_via: https://api.openalex.org/works/doi:10.1080/08913811.2010.508634
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: sunstein-deliberation
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
    - "added to Replication and critique: Strandberg, Himmelroos and Gronlund 2017 (abstract opened at OpenAlex), polarization under free discussion but not under deliberative norms"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0112 (L-B); L-A twin of X0047; Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1177/0192512117692136 (200): Strandberg, Himmelroos and Gronlund, abstract read.'
  - 'https://api.openalex.org/works/doi:10.1017/S0003055423001211 (200): Hobolt, Lawall and Tilley, abstract read; large preregistered experiment, United Kingdom.'
  - 'library note hobolt-2023-partisan-echo-chambers, Method (724 partisans, 86 groups, from its full-text reading; the PDF was not re-opened today).'
  changed:
  - 'Replication and critique: the 2017 Finnish experiment named by DOI is now a link, marked as sharing an author with the 2015 one; the stale no-note sentence was cut.'
  - 'Replication and critique: sentences added for the preregistered same-party against mixed-group experiment as the closest outside test of free discussion.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note. strandberg-2017 shares Gronlund with gronlund-2015. Hobolt sentences checked against the abstract re-fetched at OpenAlex (doi 10.1017/S0003055423001211: large, preregistered, United Kingdom, same-party groups raise policy and affective polarization against mixed groups) and against the hobolt-2023 note. Fixed in place: that note puts 658 of the 724 partisans in the 86 discussions (66 had none), so 724 partisans in 86 groups became 724 partisans and 86 discussion groups; no number changed.", verdict: minor}
librarian_second_key_p8: {date: 2026-12-26, checked: "Second key on the skeptic's in-place edit. Abstracts re-fetched at OpenAlex today for doi 10.1017/S0003055423001211 (Hobolt, Lawall and Tilley) and doi 10.1080/08913811.2010.508634 (this paper): neither abstract carries a count, so the figures cannot be checked there. They were checked in the open publisher PDF named in the hobolt-2023 note's verified_via (200, 1,254,956 bytes): the text gives 86 small group discussions and 724 participants (p. 1468); Table 1 gives 311 in mixed groups, 347 in same-party groups, 66 in a no-discussion arm, total 724 (p. 1469). 311 plus 347 is 658. The sentence as edited, 724 partisans and 86 discussion groups, matches the text and no longer places all 724 inside the 86 groups. The rest of the Hobolt sentence (United Kingdom, large, preregistered, same-party against mixed groups, policy and affective polarization) matches the abstract. Nothing added or changed in the body.", verdict: pass}
---
## Thesis
When people who share a political outlook deliberate together, they come out more extreme and more alike.

## Method
An experiment built on two deliberative exercises: self-identified liberals discussed in one, self-identified conservatives in the other. Views were recorded before and after discussion, including anonymous private statements. Record and abstract were read via OpenAlex; volume 22, issue 2-3, pages 227 to 252 via Crossref. An earlier version circulated in 2006 as a working paper titled What Happened on Deliberation Day? (doi 10.2139/ssrn.911646, listed on Crossref). The abstract gives no sample size or topics.

## Key findings
- After deliberation, participants held more extreme views than before.
- Agreement inside each group rose.
- Diversity of opinion inside each group fell significantly.
- The shift also showed in anonymous personal statements, so it was not only public conformity.
- No effect sizes are given in the abstract.

## Replication and critique
No retraction found. This is the deliberation experiment described in [[sunstein-2009-going-to-extremes]] and shares an author with it, so the two are one evidence line. No direct independent replication was found. Three outside experiments test the general claim. [[gronlund-2015-enclave-deliberation]] put like-minded citizens in small groups run under deliberative norms and procedures and found no polarization among the anti-immigration side. [[strandberg-2017-like-minded-deliberation-norms]], a second Finnish experiment that shares an author with the first, found that free discussion without rules did polarize like-minded groups and that deliberative norms prevented it. That is partial outside support for this result. The closest test of free talk by a third team is [[hobolt-2023-partisan-echo-chambers]], a large preregistered experiment in the United Kingdom with 724 partisans and 86 discussion groups (figures per that note). Partisans who discussed a government plan with their own side ended further apart on the policy, and cooler toward the other party, than partisans in mixed groups. It compares group composition and does not repeat this design. Groups here were homogeneous by design. Mixed groups behave differently, see [[luskin-2002-considered-opinions]] and [[fishkin-2021-america-one-room]].

## What it changes in the map
Shows the laboratory effect carries to real political topics with adult citizens. The private-statement result argues against a pure conformity reading.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[group-polarization]]`; claims: `[[group-polarization-in-deliberation]]`, `[[unstructured-like-minded-talk-polarizes]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[review]]`; other notes: `[[fishkin-2021-america-one-room]]`, `[[gronlund-2015-enclave-deliberation]]`, `[[hobolt-2023-partisan-echo-chambers]]`, `[[isenberg-1986-group-polarization-meta]]`, `[[luskin-2022-deliberative-distortions]]`, `[[moscovici-1969-group-polarizer]]`, `[[myers-1976-group-polarization]]`, `[[strandberg-2017-like-minded-deliberation-norms]]`, `[[sunstein-2009-going-to-extremes]]`.

Group polarization. Enclave deliberation. Private versus public opinion shift.
