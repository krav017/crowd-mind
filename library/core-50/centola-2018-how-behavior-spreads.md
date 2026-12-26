---
id: centola-2018-how-behavior-spreads
type: source-note
title: "How Behavior Spreads: The Science of Complex Contagions"
authors: ["Centola, Damon"]
year: 2018
venue: "Princeton University Press"
doi_or_url: 10.23943/9781400890095
verified: true
verified_via: https://api.crossref.org/works/10.23943/9781400890095
verified_on: 2026-12-13
unverified_reason:
access: book
tier: D
evidence_type: book
independence_group: centola-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'No page: link-only change; each DOI in the sentence was matched to the doi_or_url field of the linked note.'
  changed:
  - 'Appendix A (absence-triage-T1): study named by DOI now linked to its note; no fact changed.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Link-only change: the five DOIs replaced by links were matched to the doi_or_url of the linked notes; no number or finding changed. Fixed in place: the locator for the Eckles abstract (read at arXiv, not OpenAlex) had been dropped although the sentence says abstracts were opened through OpenAlex unless stated; restored from the old wording.", verdict: minor}
---
## Thesis
Behaviours do not spread like diseases. A virus or a piece of news needs one contact. A costly, risky or contested behaviour often needs confirmation from several contacts before a person adopts it. Centola calls the second kind a complex contagion. The network features that speed up a virus, mainly long weak ties, can slow such behaviour down. Clustered networks with overlapping ties carry it better.

## Method
A book that gathers more than a decade of the author's own work: formal models, simulations and web-based network experiments. The record was confirmed at Crossref. The publisher description was read at https://openlibrary.org/works/OL20186992W.json. The abstracts of two underlying papers were read through OpenAlex: [[centola-2007-complex-contagions]] and [[centola-2010-online-network-experiment]].

## Key findings
- In the 2007 model, long ties can impede spread as adoption thresholds rise. What matters is the width of the bridge between groups, not only its length.
- In the 2010 online experiment, people were much more likely to adopt a health behaviour after signals from several network neighbours. The behaviour travelled farther and faster on clustered lattices than on random networks.
- The book applies this to health, technology, voting and movements, and to the design of networks for diffusion.
- No numbers are recorded here, because none were read on the opened pages.

## Replication and critique
No retraction is flagged for the book or the two papers. The core experiments come from one lab, so they share an independence group. Critiques, with abstracts opened through OpenAlex unless stated: [[eckles-2024-long-ties]] (abstract read at http://export.arxiv.org/abs/1810.03579) shows that a little noise in adoption, meaning occasional adoption below threshold, reverses the result, so random long ties speed up threshold contagion. [[aral-2017-exercise-contagion]] found exercise contagion in about 1.1 million runners that fitted embeddedness and structural diversity theories but not complex contagion. [[ugander-2012-structural-diversity]] argues that the count of adopting contacts is the wrong predictor on Facebook. A 2020 Nature Physics paper by Hébert-Dufresne and colleagues (doi 10.1038/s41567-020-0791-2) claims that interacting simple contagions mimic social reinforcement; its abstract was not available, so this rests on the title only.

## What it changes in the map
It splits contagion into two kinds and makes the analyst ask which kind is in play. The claim that reinforcement from several contacts raises adoption is fairly well supported. The claim that clustering beats long ties is contested.

## Cards that depend on it
Complex contagion. Simple contagion. Wide bridges. Strength of weak ties and its limits. Seeding strategy. Critical mass. Builds on [[granovetter-1978-threshold]] and [[watts-2002-global-cascades]].
