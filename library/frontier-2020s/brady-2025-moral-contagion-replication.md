---
id: brady-2025-moral-contagion-replication
type: source-note
title: "Estimating the effect size of moral contagion in online networks: A pre-registered replication and meta-analysis"
authors: ["Brady, William J.", "Rathje, Steve", "Globig, Laura K.", "Van Bavel, Jay J."]
year: 2025
venue: "PNAS Nexus, 4(11), pgaf327"
doi_or_url: 10.1093/pnasnexus/pgaf327
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/pnasnexus/pgaf327
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: replication
independence_group: brady-van-bavel-moral-contagion
shares_authors_with: [rathje-2021-outgroup-animosity]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_twin_r8: {date: 2026-12-27, changed: "author rule of 2026-12-27 (DECISIONS.md): link set to rathje-2021, which shares two authors on the same question, and stated in the text; author lists and author IDs opened today at OpenAlex; deps line lists the citing files"}
skeptic_twin_r8: {date: 2026-12-27, checked: "Author lists opened at OpenAlex: Rathje and Van Bavel on both papers, both on which words go with sharing, so the link to rathje-2021 is right by the two-authors, same-question part of the rule. No card or claim states a count that turns false. Dependents list checked by script. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
The moral contagion effect replicates and is smaller than first reported. Each extra moral-emotional word in a post goes with about 13% more shares across all available data.

## Method
Two parts. First, a preregistered direct replication of [[brady-2017-moral-contagion]] with N = 849,266, using the original dictionaries and also large language models to score content. Second, a meta-analysis of all available tests of moral contagion: 27 studies from 5 labs, N = 4,821,006. Record and abstract opened via OpenAlex.

## Key findings
- Pooled incidence rate ratio: 1.13, 95% interval 1.06 to 1.20.
- Preregistered replication: 1.17. Original study: 1.20.
- The moral contagion model substantially outperformed nonsense comparison models of the XYZ type.
- The effect also appeared when content was scored with language models instead of word lists.

## Replication and critique
No retraction (OpenAlex). Evidence type is set to replication; the paper also contains a meta-analysis. It is written by the original authors, so it is a same-lab replication, though the meta-analysis draws on five labs. Rathje and Van Bavel also wrote [[rathje-2021-outgroup-animosity]], on the same question of which words get posts shared, so the two notes are linked and count as one independent unit. Its conclusion on the nonsense-model test contradicts [[burton-2021-reconsidering-moral-contagion]] directly; no third party has adjudicated. All pooled studies are observational. [[candia-2026-moral-saturation]], from a different team, finds that engagement falls when moral words are too densely packed, which limits a simple per-word reading.

## What it changes in the map
Best current estimate of the size of the moral-emotional boost: modest, positive, correlational. Grading note for the skeptic: the replication leg exists but is not independent of the original lab.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[moral-outrage]], [[virality-drivers]]; claims [[identity-first-sorting-by-feeds]], [[moral-outgroup-content-spreads-further]], [[outrage-is-socially-reinforced-online]], [[us-elite-outparty-posts-draw-more-engagement]]; frontier files [[frontier-feeds-and-polarization]], [[hypothesis-hostility-edge-from-ranking]]; other file [[computational-social-science]].
