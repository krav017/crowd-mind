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
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Method: the SSRN DOI is recorded as held by Crossref (record opened today); Replication and critique: robertson-2023-negativity-news added as an opposite-direction result on clicks; deps line lists citing files"}
redteam_refix_r1: {date: 2026-12-27, changed: "Replication and critique: the no-direct-replication line was wrong and is replaced by Heimbach and Hinz 2016, a replication on a German news magazine that recovered some but not all effects (abstract opened on IDEAS); verdict line changed to match"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Whole diff against 81371a7. Heimbach and Hinz 2016 abstract opened today on IDEAS: a replication on a German news magazine that recovers some of the effects and not all. Berger and Milkman abstract re-opened on OpenAlex; Crossref record 10.2139/ssrn.1528077 opened (2009). No prose run of 7 words.", verdict: pass}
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
- One direct replication exists, and it is partial. Heimbach and Hinz (2016, International Journal of Research in Marketing 33(3), 695-701, DOI 10.1016/j.ijresmar.2016.02.004; abstract opened on 2026-12-27 at https://ideas.repec.org/a/eee/ijrema/v33y2016i3p695-701.html; no note here) repeated the analysis on the most-emailed list of the leading news magazine in Germany and added three other channels. Some of the original effects did not come back. The authors still judge their results in line with this paper in every channel. They also suggest that sharing rises with positivity only up to a point and then falls. The abstract does not say which effects failed. An earlier version of this note said that no direct replication had been found; that was wrong.
- Verdict: arousal raising sharing has some independent support, including one direct replication that recovered some but not all of the effects. The positivity advantage and the sadness penalty depend on platform and topic.

## What it changes in the map
It links sharing to physiological activation and gives marketers a testable lever. It also warns that the lever is indifferent to truth. Use the valence findings as context-bound.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[virality-drivers]]`; other notes: `[[heath-2001-emotional-selection]]`, `[[robertson-2023-negativity-news]]`.
