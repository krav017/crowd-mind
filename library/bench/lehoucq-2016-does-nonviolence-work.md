---
id: lehoucq-2016-does-nonviolence-work
type: source-note
title: "Does Nonviolence Work?"
authors: ["Lehoucq, Fabrice"]
year: 2016
venue: "Comparative Politics, 48(2), 269-287"
doi_or_url: 10.5129/001041516817037691
verified: true
verified_via: https://api.openalex.org/works/doi:10.5129/001041516817037691
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: critique
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD. Both added items against their abstracts: Crabtree and Holbein (OpenAlex 10.31235/osf.io/pbrej, 2026-05-05) and the reply by Chenoweth and Stephan (Crossref 10.2139/ssrn.7357040); direction, hedges and preprint status match. Library grep: neither has a note. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex, Crossref, PubMed, GOV.UK, Open Library or the publisher page; metadata, numbers and wording compared with the opened record"
    - "added to Replication and critique: Dworschak 2023 replication (abstract opened at OpenAlex)"
    - "red-team: reworded the Dworschak sentence, which tracked that abstract's list too closely"
librarian_twin_r5: {date: 2026-12-27, changed: "the 2026 Crabtree and Holbein preprint and the reply added as outside items without a note; deps line lists the citing files"}
o3_p8: {date: 2026-12-27, added: [dworschak-2023-civil-resistance-streetlight, crabtree-2026-peaceful-resistance-evidence, chenoweth-2026-evidence-surprisingly-strong], changed: "Method and Key findings: one re-count now held second-hand, marked as relayed by Dworschak (p. 7) and not read in the essay. Replication and critique: the 2016 answer of the book's first author added as relayed; the three papers are now links to their notes; the Dworschak passage rewritten from the note (coefficients and standard errors reproduce, three of eight printed marks do not for nonviolence alone, lead not robust, verdict with its hedges, same data, simulated cases); the preprint and the reply marked abstract only; inline dates and DOIs gone. Cards that depend on it: grep re-run, the two frontier files that cite the note added."}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read, note read whole. Every added sentence against the three new notes, the accepted manuscript of Dworschak 2023, fetched again today from White Rose Research Online (eprint 196441, 34 PDF pages) and read at pp. 2-13 and appendix A.1 to A.5, with Table 1 rendered and read by eye, and the Crossref abstracts of 10.31235/osf.io/pbrej and 10.2139/ssrn.7357040, opened today: the count of 13, 11 and 3 as relayed (p. 7), the essay cited as 2015 in the reference list, the 2016 letter (48(4), 580-582) and what it granted, coefficients reproduce, three of eight marks do not, lead not robust to one added simulated failure, resampling or an unmeasured confounder, verdict with its hedges; the preprint abstract names no data or estimate and does not say equal odds. The abstract-gives-no-numbers line stays and is true of the abstract. All bullets of the impact file cured. Deps line equals a fresh grep (five files). Stale-phrase and absence lines of the whole body tried by grep over library/. wording_check offline and cross: 0 hits; a 7-word run test of the added lines against the manuscript and both abstracts: 0 prose runs. One fix in place: the bare line that both 2026 items are preprints now carries the date and the search behind it (OpenAlex title searches run by me today: preprint records only).", verdict: minor}
---
## Thesis
Unarmed protest fails to bring down authoritarian regimes about as often as armed struggle does. What dictators choose to do decides whether an opposition stays peaceful or takes up arms.

## Method
A review essay. Lehoucq reads [[chenoweth-2011-why-civil-resistance-works]] alongside several other books on protest, autocracy and regime change. Abstract read on OpenAlex. Full text not read. One of his re-counts is held second-hand and is given under Key findings, marked as relayed; the rest are not recorded here. Crossref dates the issue January 2016; OpenAlex gives an online date of December 2015.

## Key findings
- He credits the book with a new design and a strong defence of it.
- He argues that, for the narrower goal of toppling an authoritarian regime, civil disobedience fails as often as violence.
- Strategy is partly an effect, not a cause: regime choices push oppositions toward or away from arms.
- He calls for joining the study of protest with the study of regime types and regime splits.
- No numbers are given in the abstract.
- One count, relayed by [[dworschak-2023-civil-resistance-streetlight]] (p. 7) and not read in the essay: 13 South American campaigns that, on his argument, met the dataset's inclusion rules are missing from it. Of the 13, 11 were nonviolent, and 3 of those 11 succeeded. Dworschak cites the essay as 2015, its online date.

## Replication and critique
No retraction on the record. The selection argument, that movements choose nonviolence where regimes are already weaker, is shared by [[anisin-2020-debunking-nonviolent-myths]] and answered in part by [[onken-2021-criticisms-civil-resistance]]. The essay does not offer a new dataset, so it weakens the causal reading without replacing the count. The book's first author answered the essay in a 2016 letter to the same journal (Comparative Politics 48(4), 580-582 in Dworschak's reference list; the letter was not opened). As [[dworschak-2023-civil-resistance-streetlight]] relays it (p. 7), she granted that some cases were left out, as is common for a first version of a dataset, and said that his inclusion criteria may have differed from the book's.

[[dworschak-2023-civil-resistance-streetlight]] takes up the missing-cases point and tests it. The note was written from the full text. He re-runs the book's eight main models from the book's own files. The coefficients and standard errors reproduce. Three of the eight printed significance marks do not reproduce for nonviolence alone; the book's footnote ties them to a joint test with logged participants. The nonviolent lead is then not robust to one added simulated failed nonviolent campaign, to resampling or to an unmeasured confounder. His verdict stops at no robust statistical evidence of a lead, at most no difference, and he does not say that violence works better. It is the same data, with simulated cases and no new sample.

A 2026 preprint goes the same way: [[crabtree-2026-peaceful-resistance-evidence]], read as an abstract only. Its authors re-ran the book, report misstated results and unstable estimates, and see no clear basis for a much higher nonviolent success rate. The abstract names no dataset or estimate. The book's authors replied in [[chenoweth-2026-evidence-surprisingly-strong]], a preprint also read as an abstract only. They hold that the wider evidence still favours nonviolence, above all for democratization, and that even equal success rates would favour it, since violent campaigns cost far more. Equal rates is their reading of the critics, not the critics' wording. Both 2026 items are preprints; an OpenAlex title search on 2026-12-27 found no journal version of either.

## What it changes in the map
It is the main political-science objection to the two-to-one success claim: the comparison is not between like cases. Method choice is endogenous to regime behaviour, so a raw success gap cannot be read as the effect of method.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[political-opportunity]]`; claims: `[[nonviolent-campaigns-succeed-more-often]]`, `[[the-3-5-percent-rule]]`; mind: `[[07-failure-modes]]`; methods: `[[forecasting]]`; other notes: `[[chenoweth-2011-why-civil-resistance-works]]`, `[[chenoweth-2026-evidence-surprisingly-strong]]`, `[[crabtree-2026-peaceful-resistance-evidence]]`, `[[dworschak-2023-civil-resistance-streetlight]]`, `[[pinckney-2016-nonviolent-discipline]]`.
