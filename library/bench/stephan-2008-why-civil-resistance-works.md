---
id: stephan-2008-why-civil-resistance-works
type: source-note
title: "Why Civil Resistance Works: The Strategic Logic of Nonviolent Conflict"
authors: ["Stephan, Maria J.", "Chenoweth, Erica"]
year: 2008
venue: "International Security"
doi_or_url: 10.1162/isec.2008.33.1.7
verified: true
verified_via: https://api.openalex.org/works/doi:10.1162/isec.2008.33.1.7
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: navco
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Dworschak 2023 and the Crabtree and Holbein preprint opened at OpenAlex, the authors' 2026 reply at Crossref: names, years, status as preprint and direction of each result match the new sentences, which stay at the level of abstracts. This paper's record at OpenAlex: not retracted. Deps line equals a fresh grep. wording_check offline and a 7-word run test against those abstracts: 0 hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the abstract of another library source; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
librarian_twin_r6: {date: 2026-12-27, changed: "Replication and critique: the two outside re-analyses (Dworschak 2023; Crabtree and Holbein 2026 preprint) and the authors' 2026 reply added from their abstracts, opened today; deps line lists the citing files"}
o3_p8: {date: 2026-12-27, added: [dworschak-2023-civil-resistance-streetlight, crabtree-2026-peaceful-resistance-evidence, chenoweth-2026-evidence-surprisingly-strong], changed: "Replication and critique: the three papers are now links to their notes; both re-analyses are said to test the 2011 book, with this article touched because it shares the data and is cited once by Dworschak (p. 2); the Dworschak passage rewritten from the note (coefficients and standard errors reproduce, three of eight printed marks do not for nonviolence alone, lead not robust, verdict with its hedges, same data); the preprint and the reply marked abstract only; inline dates and DOIs gone. Cards that depend on it: grep re-run, no change."}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read, note read whole. Every added sentence against the three new notes, the accepted manuscript of Dworschak 2023, fetched again today from White Rose Research Online (eprint 196441, 34 PDF pages) and read at pp. 2-13 and appendix A.1 to A.5, with Table 1 rendered and read by eye, and the Crossref abstracts of 10.31235/osf.io/pbrej and 10.2139/ssrn.7357040, opened today: the article is cited once (p. 2, beside the book; reference list checked), both re-analyses test the book, coefficients reproduce, the lead fails one added simulated failure and a plain bootstrap, the larger estimates are open to a confounder, verdict with its hedges; the preprint abstract names the book and no data; equal rates is the reply's reading. All bullets of the impact file cured. Deps line equals a fresh grep (two claims). Stale-phrase and absence lines of the whole body tried by grep over library/. wording_check offline and cross: 0 hits; a 7-word run test of the added lines against the manuscript and both abstracts: 0 prose runs. One fix in place: the count of marks that fail now reads three of the eight printed significance marks, all printed with three stars (the book prints six three-star marks and two one-star marks in Table 1, not eight three-star marks).", verdict: minor}
---
## Thesis
The journal article that preceded the book. It claims that nonviolent campaigns reach their final goals more often than armed ones, even against similar opponents and under repression.

## Method
The authors built a dataset of all known major resistance campaigns, violent and nonviolent, in the years 1900 to 2006 and compared outcomes. They added case studies from Southeast Asia, where some struggles used both methods at different times. Record and abstract were read at the OpenAlex URL above. The design is observational.

## Key findings
- Nonviolent campaigns succeeded more often than violent ones in the dataset. The abstract gives no percentages, so none are recorded here.
- Proposed reasons: nonviolent campaigns gain legitimacy, draw wider support at home and abroad, and prompt defections among the regime's backers.
- Armed campaigns rely on few active participants and hand the regime a reason to hit back.

## Replication and critique
No retraction found. This is the same dataset as [[chenoweth-2011-why-civil-resistance-works]], so the two count as one line of evidence. [[anisin-2020-debunking-nonviolent-myths]] re-coded and extended the cases and got a much lower nonviolent success rate. Two outside re-analyses also question the numbers. Both test the 2011 book, not this article; the article is touched because it rests on the same data. [[dworschak-2023-civil-resistance-streetlight]], peer reviewed and read in full, re-runs the eight models of the book's Table 3.1 on NAVCO 1.1. It cites this article once, in its introduction (p. 2), beside the book, as the origin of the finding. The coefficients and standard errors reproduce. Three of the eight printed significance marks, all three printed with three stars, do not reproduce for nonviolence alone; the book's footnote ties them to a joint test with logged participants. The lead is then not statistically robust. It does not survive one added simulated failed nonviolent campaign or a plain bootstrap, and the larger estimates obtained without the participation covariate are open to an unmeasured confounder. He concludes that the book gives no robust statistical evidence of a nonviolent lead, at most no difference, and he does not say that violence does better. It is the same data, with simulated cases and no new sample. [[crabtree-2026-peaceful-resistance-evidence]], a May 2026 preprint read as an abstract only, says that some results were misreported in favour of civil resistance and that modest changes to the models undo the finding. Its authors see no clear basis for a much higher nonviolent success rate. They add that this is no sign that nonviolence backfires. The abstract names the book and gives no dataset or estimate. The book's authors replied in [[chenoweth-2026-evidence-surprisingly-strong]], a 2026 preprint also read as an abstract only. They hold that the evidence as a whole favours nonviolence more than the critique allows, above all for democratization, and that equal success rates would still favour it, because violent campaigns cost far more. Equal rates is their reading of the critics; the critics' abstract does not say it. [[chenoweth-2011-why-civil-resistance-works]] sets out the wider debate. Campaign choice of method is not random, which limits causal reading.

## What it changes in the map
First peer-reviewed statement of the nonviolent advantage. It is evidence that participation matters. It contains no participation threshold.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[nonviolent-campaigns-succeed-more-often]]`, `[[the-3-5-percent-rule]]`; other notes: `[[chenoweth-2011-why-civil-resistance-works]]`, `[[chenoweth-2015-violent-flanks]]`, `[[chenoweth-2023-role-of-violence]]`, `[[chenoweth-2026-evidence-surprisingly-strong]]`, `[[dworschak-2023-civil-resistance-streetlight]]`, `[[kadivar-2018-unarmed-collective-violence]]`, `[[pinckney-2016-nonviolent-discipline]]`.
