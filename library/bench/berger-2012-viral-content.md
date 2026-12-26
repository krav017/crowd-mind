---
id: berger-2012-viral-content
type: source-note
title: "What Makes Online Content Viral?"
authors: ["Berger, Jonah", "Milkman, Katherine L."]
year: 2012
venue: Journal of Marketing Research
doi_or_url: 10.1509/jmr.10.0353
verified: true
verified_via: https://api.openalex.org/works/doi:10.1509/jmr.10.0353
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group:
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-26
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Method: the SSRN DOI is recorded as held by Crossref (record opened today); Replication and critique: robertson-2023-negativity-news added as an opposite-direction result on clicks; deps line lists citing files"}
---
## Thesis
Emotion drives sharing, and arousal matters more than whether the emotion is pleasant. Content that activates people spreads. Content that deactivates them does not.

## Method
Two parts. First, an observational study of every article the New York Times published during three months, coded for emotion and matched to sharing. Controls covered how surprising, interesting and useful each article was, and how prominently the paper displayed it. Second, experiments that manipulated specific emotions to test cause. Volume 49, issue 2, pages 192 to 205. An SSRN working paper precedes it (DOI 10.2139/ssrn.1528077; OpenAlex merges that DOI into the journal record; Crossref holds it as posted content, issued 2009, with Berger and Milkman as authors, record opened 2026-12-26 at https://api.crossref.org/works/10.2139/ssrn.1528077).

## Key findings
- Positive articles were shared more than negative ones.
- High-arousal emotions raised sharing: awe on the positive side, anger and anxiety on the negative side.
- Sadness, a low-arousal emotion, lowered sharing.
- The experiments supported activation as the causal path. The abstract gives no sample sizes for them.
- The abstract gives no effect sizes. Not verified.

## Replication and critique
- No retraction (OpenAlex record).
- The field data come from one outlet and one sharing channel in one period. Readers of one newspaper are not the public.
- De León and Trilling (2021, DOI 10.1177/20563051211059710) studied political news on Facebook in the 2018 Mexican elections. They found a negativity bias and strong anger. They also found that sadness went with more sharing, against the low-arousal prediction.
- Chen, Pennycook and Rand (2023, DOI 10.51685/jqd.2023.007) ran three studies with 4,786 participants in total. Headlines rated as more evocative drew higher sharing intentions and were less likely to be true. The outcome is stated intention, not observed sharing.
- [[robertson-2023-negativity-news]] analysed randomized headline tests on one news site and found that negative words raised clicks and positive words lowered them. That is the opposite direction to the positivity result here, on a different outcome: clicks, not shares.
- No direct replication of the New York Times analysis was found in an OpenAlex search on 2026-12-13.
- Verdict: arousal raising sharing has some independent support, none of it a direct replication. The positivity advantage and the sadness penalty depend on platform and topic.

## What it changes in the map
It links sharing to physiological activation and gives marketers a testable lever. It also warns that the lever is indifferent to truth. Use the valence findings as context-bound.

## Cards that depend on it
As of 2026-12-26 these files cite the note: card [[virality-drivers]].
