---
id: allcott-2011-social-norms-energy
type: source-note
title: "Social norms and energy conservation"
authors: ["Allcott, Hunt"]
year: 2011
venue: "Journal of Public Economics"
doi_or_url: 10.1016/j.jpubeco.2011.03.003
verified: true
verified_via: https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.jpubeco.2011.03.003?fields=title,year,venue,abstract,authors
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: opower
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD. Map line against this paper's abstract (Semantic Scholar: 600,000 households, 2.0%, 6.3% and 0.3%) and the 2015 abstract (OpenAlex 10.1093/qje/qjv015: 111 trials, 8.6 million households, first 10 sites overstate the next 101, efficacy drops as the programme expands): match. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
librarian_twin_r5: {date: 2026-12-27, changed: "map line no longer calls this the largest such test: the 2015 note covers 111 trials of the same programme; deps line lists the citing files"}
---
## Thesis
Letters that compare a household's electricity use with its neighbours' cut consumption by a small, reliable amount, at low cost.

## Method
Evaluation of Opower Home Energy Report programmes run as randomised natural field experiments across the United States. Treatment and control together cover about 600,000 households. A regression discontinuity design tests the injunctive categories printed on the letters. The record was confirmed on Crossref and OpenAlex. The abstract was read in the Semantic Scholar record above, which may carry the working-paper wording.

## Key findings
- The average programme reduced energy use by 2.0%.
- That equals the effect of a short-run price rise of 11% to 20%.
- The top tenth of prior users cut 6.3%. The bottom tenth cut 0.3%.
- The injunctive categories had no significant role in stopping low users from increasing use.

## Replication and critique
No retraction found. Persistence was studied in [[allcott-2014-short-long-run]]. The same author later showed that these early sites overstate what later sites achieve, see [[allcott-2015-site-selection-bias]]. All three papers use Opower data, so they are one evidence line. The letters are described elsewhere as bundling the comparison with energy-saving tips. That detail was not read on an opened page. If right, the norm comparison is not isolated. The effect is real but about two percent.

## What it changes in the map
A very large randomised test of a social comparison message, with about 600,000 households. It is not the largest: [[allcott-2015-site-selection-bias]] covers 111 trials of the same programme and 8.6 million households, and there the first 10 sites overstate what the next 101 achieved. It anchors the honest effect size: about 2% on average, concentrated among heavy users, and probably less where the programme spread later.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[descriptive-and-injunctive-norms]], [[social-proof]]; claims [[nudges-reliably-change-behaviour]], [[social-proof-messaging-effects]].
