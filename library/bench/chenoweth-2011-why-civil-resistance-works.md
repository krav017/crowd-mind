---
id: chenoweth-2011-why-civil-resistance-works
type: source-note
title: "Why Civil Resistance Works: The Strategic Logic of Nonviolent Conflict"
authors: ["Chenoweth, Erica", "Stephan, Maria J."]
year: 2011
venue: "Columbia University Press"
doi_or_url: https://openlibrary.org/works/OL15414502W
verified: true
verified_via: https://openlibrary.org/works/OL15414502W.json
verified_on: 2026-12-13
unverified_reason:
access: book
tier: bench
evidence_type: book
independence_group: navco
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD. Every added sentence against the abstracts of Dworschak 2023 (OpenAlex, 55(4), 639-651), Crabtree and Holbein (OpenAlex 10.31235/osf.io/pbrej, 2026-05-05) and the reply (Crossref 10.2139/ssrn.7357040): direction and hedges match, the line that this is no evidence of backfire included. OpenAlex title searches show preprint records only. Library grep: none of the three has a note. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the abstract of another library source; no fact changed", cross_r5: {date: 2026-12-26, runs: 1, change: "cross-source check (R5): source wording stored in the skeptic_resign_p8 record replaced by a pointer to the note body; body, verdict and date unchanged"}}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0165 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.5129/001041516817037691 (200): Lehoucq, abstract read.'
  changed:
  - 'Replication and critique: one sentence added for the Lehoucq 2016 review essay.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Lehoucq sentence checked against the OpenAlex abstract for doi 10.5129/001041516817037691, fetched 2026-12-26: the note's sentence agrees with the abstract in claim and hedge (source wording not stored here; see the note body, Replication and critique). Reworded Method sentence keeps 1900 to 2006.", verdict: pass}
librarian_twin_r5: {date: 2026-12-27, changed: "three outside items without a note added from their abstracts: Dworschak 2023, the 2026 Crabtree and Holbein preprint and the authors' reply; deps line lists the citing files"}
o3_p8: {date: 2026-12-27, added: [dworschak-2023-civil-resistance-streetlight, crabtree-2026-peaceful-resistance-evidence, chenoweth-2026-evidence-surprisingly-strong], changed: "Key findings: Table 3.1, its data and the raw counts of the 134-campaign sample added as reported by the Dworschak note, not as read in the book. Replication and critique: the three papers are now links to their notes; the Dworschak passage rewritten from the note (coefficients and standard errors reproduce, three of eight printed marks do not for nonviolence alone, the joint-test footnote, the three robustness results, the verdict with its hedges, the limits, the book's own stress test); the preprint is marked abstract only with no data named and its inline date and DOI are gone; the reply is marked abstract only, with equal rates shown as its own reading; the 2016 answer to Lehoucq added as relayed. Cards that depend on it: grep re-run, the two frontier files that cite the note added."}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read, note read whole. Every added sentence against the three new notes, the accepted manuscript of Dworschak 2023, fetched again today from White Rose Research Online (eprint 196441, 34 PDF pages) and read at pp. 2-13 and appendix A.1 to A.5, with Table 1 rendered and read by eye, and the Crossref abstracts of 10.31235/osf.io/pbrej and 10.2139/ssrn.7357040, opened today: Table 3.1, eight models, 323 campaigns, 134 in the two fullest, 29 of 50 and 23 of 84 (58% and 27% recomputed), the three marks with 0.52 (0.43), 0.43 (0.43), 0.43 (0.68), the joint-test footnote, five of eight, one added failure, both bootstrap intervals including zero, 1.620 and 1.339, the verdict with at most no difference, the stress test, the 2016 answer to Lehoucq as relayed; peer review confirmed in the acknowledgements (two anonymous reviewers). The preprint abstract names no data or estimate and does not say equal odds; the reply abstract does, and neither defends the table nor restates the ratio. OpenAlex title searches run today: preprint records only, no journal version of either. All five bullets of the impact file cured; the key finding is marked as reported by the Dworschak note. Deps line equals a fresh grep (five files). Stale-phrase and absence lines of the whole body tried by grep over library/. wording_check offline and cross: 0 hits; a 7-word run test of the added lines against the manuscript and both abstracts: 0 prose runs.", verdict: pass}
---
## Thesis
Nonviolent campaigns beat armed ones because more kinds of people can join them. Wide participation makes a campaign harder to crush, more disruptive, and more likely to pull police, soldiers and officials away from the regime.

## Method
A book that pairs statistics on resistance campaigns, covering 1900 to 2006, with country case studies. The Open Library record was opened and gives authors, publisher, first publication year 2011 and a publisher description. The data come from the same campaign dataset as the 2008 article, [[stephan-2008-why-civil-resistance-works]].

## Key findings
- Per the publisher description, nonviolent campaigns in 1900 to 2006 reached their stated goals more than twice as often as violent ones.
- As reported by [[dworschak-2023-civil-resistance-streetlight]], not as read in the book: the statistical core is Table 3.1, eight regression models on NAVCO 1.1, a dataset of 323 campaigns from 1900 to 2006. The two fullest models use 134 of them. Raw counts in that 134-campaign sample: 29 of 50 nonviolent campaigns succeeded and 23 of 84 violent ones, 58% against 27% by that note's arithmetic.
- Lower barriers to joining are named as the engine: more participants bring resilience, tactical variety and loyalty shifts.
- The 3.5% figure is not in the description that was opened. Chenoweth dates it to her own 2013 analysis of the same data, see [[chenoweth-2020-three-point-five-rule]].

## Replication and critique
No retraction found. The main critique is [[anisin-2020-debunking-nonviolent-myths]]: coding choices, left-out cases and the handling of unarmed violence inflate the nonviolent success rate. [[onken-2021-criticisms-civil-resistance]] replies. [[lehoucq-2016-does-nonviolence-work]], a review essay, argues that civil disobedience fails about as often as violence at toppling authoritarian regimes, and that a dictator's choices shape whether the opposition stays peaceful. The book's first author answered that essay in a 2016 letter to the same journal: as [[dworschak-2023-civil-resistance-streetlight]] relays it (p. 7; the letter was not opened), she granted that some cases were left out and said his inclusion criteria may have differed from the book's.

Two outside re-analyses test the book's numbers directly, and both have notes here.

[[dworschak-2023-civil-resistance-streetlight]] is peer reviewed and was read in full, in the accepted manuscript. It re-runs all eight models of Table 3.1 from the book's own files. The coefficients and standard errors reproduce. The significance marks do not all reproduce. Models 2, 3 and 8 are printed with three stars; for nonviolence alone the files give 0.52 (standard error 0.43), 0.43 (0.43) and 0.43 (0.68), none significant at the 10% level. The book's footnote ties those stars to a joint test of nonviolence with logged participants. Nonviolence alone is significant in five of the eight models. The lead is then not robust. One simulated failed nonviolent campaign added to Model 7 pushes most p-values above 0.1. A plain bootstrap of Model 7 leaves zero inside the 90% and 95% intervals. Without the participation covariate the estimate is larger and significant (1.620 and 1.339 in Models 7 and 8), but open to an unmeasured confounder. His verdict: no robust statistical evidence that civil resistance beat violent resistance, at most no difference. He does not say that violence works better. Limits: the same NAVCO 1.1 files, no new sample, and added failures that are simulated, not found. He also reports the book's own answer to the missing-cases worry: it recast half of the violent campaigns as failed nonviolent ones and violence still did not come out ahead, in a comparison with no covariates.

[[crabtree-2026-peaceful-resistance-evidence]], a SocArXiv preprint of May 2026 read as an abstract only, goes further. Its authors say some results were misreported in the book's favour, that modest changes to the models undo the findings, and that the instrumental-variable estimates are unstable. They see no clear basis for a much higher nonviolent success rate, and they add that this does not show that nonviolence backfires. The abstract names no dataset, sample, model or estimate.

The book's authors replied in [[chenoweth-2026-evidence-surprisingly-strong]], an SSRN preprint of 2026, also read as an abstract only. They hold that the wider evidence favours nonviolence more than the critique allows, above all for democratization. They add that equal success rates would still favour it, because violent campaigns cost far more. Equal rates is their reading of the critics; the critics' abstract does not say it. The reply's abstract neither defends the regression table nor restates the success ratio. Both 2026 items are preprints; an OpenAlex title search on 2026-12-27 found no journal version of either. The author later reported falling success rates in [[chenoweth-2020-future-nonviolent-resistance]]. The data are observational, so campaigns that could stay nonviolent may have faced weaker regimes.

## What it changes in the map
It is the root source for the popular claim that numbers win. The book supports participation as an advantage. It does not state a law that 3.5% always wins.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[political-opportunity]]`; claims: `[[nonviolent-campaigns-succeed-more-often]]`, `[[the-3-5-percent-rule]]`; frontier: `[[review]]`; other notes: `[[chenoweth-2017-structural-conditions]]`, `[[chenoweth-2026-evidence-surprisingly-strong]]`, `[[crabtree-2026-peaceful-resistance-evidence]]`, `[[dworschak-2023-civil-resistance-streetlight]]`, `[[kadivar-2018-unarmed-collective-violence]]`, `[[lehoucq-2016-does-nonviolence-work]]`, `[[stephan-2008-why-civil-resistance-works]]`.
