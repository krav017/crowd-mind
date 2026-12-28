---
id: chenoweth-2023-role-of-violence
type: source-note
title: "The Role of Violence in Nonviolent Resistance"
authors: ["Chenoweth, Erica"]
year: 2023
venue: "Annual Review of Political Science, 26, 55-77"
doi_or_url: 10.1146/annurev-polisci-051421-124128
verified: true
verified_via: https://api.openalex.org/works/doi:10.1146/annurev-polisci-051421-124128
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: review
independence_group: navco
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD. The two 2026 items against their abstracts (OpenAlex 10.31235/osf.io/pbrej; Crossref 10.2139/ssrn.7357040): direction, hedges, dates and preprint status match. The map line no longer calls a 2023 review the latest word, which the 2026 exchange makes right. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex, Crossref, PubMed, GOV.UK, Open Library or the publisher page; metadata, numbers and wording compared with the opened record"
    - "added to Replication and critique: Dworschak 2023 replication (abstract opened at OpenAlex)"
redteam_fix_r1: {date: 2026-12-26, changed: "The abstract's own term for unarmed violence replaces a word the abstract does not use, in the Thesis and the map section; the riot example is now attributed to a held note; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. Abstract re-read at Crossref and OpenAlex: it says unarmed collective violence and does not name riots. The abstract of Kadivar and Ketchley 2018 confirms riots as its subject. Dworschak 2023 abstract re-read at OpenAlex; still no note on it in the library. Dependents line compared with grep. No run of 7 or more words shared with the abstracts.", verdict: pass}
librarian_twin_r5: {date: 2026-12-27, changed: "the 2026 Crabtree and Holbein preprint and the reply added as outside items without a note; the review no longer called the latest word; deps line lists the citing files"}
o3_p8: {date: 2026-12-27, added: [dworschak-2023-civil-resistance-streetlight, crabtree-2026-peaceful-resistance-evidence, chenoweth-2026-evidence-surprisingly-strong], changed: "Replication and critique: the three papers on the success-rate finding are now links to their notes; the Dworschak sentence rewritten from the note (coefficients and standard errors reproduce, three of eight printed marks do not for nonviolence alone, lead not robust, verdict with its hedges, same data, simulated cases); the preprint and the reply marked abstract only; inline dates and DOIs gone. Cards that depend on it: grep re-run, the frontier review added."}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read, note read whole. Every added sentence against the three new notes, the accepted manuscript of Dworschak 2023, fetched again today from White Rose Research Online (eprint 196441, 34 PDF pages) and read at pp. 2-13 and appendix A.1 to A.5, with Table 1 rendered and read by eye, and the Crossref abstracts of 10.31235/osf.io/pbrej and 10.2139/ssrn.7357040, opened today: eight models from the book's files, coefficients and standard errors reproduce, three of eight printed marks do not, lead not robust to one added simulated failure, resampling or an unmeasured confounder, verdict of no robust evidence and at most no difference, same data with simulated cases; the preprint abstract names no dataset or estimate; the reply defends the advantage most for democratization and argues from cost. The impact bullet is cured: three links, no inline date or DOI, no no-note line. Deps line equals a fresh grep (claim, two frontier files). Stale-phrase and absence lines of the whole body tried by grep over library/. wording_check offline and cross: 0 hits; a 7-word run test of the added lines against the manuscript and both abstracts: 0 prose runs.", verdict: pass}
---
## Thesis
Movements that rely mainly on protests, strikes and boycotts often contain some violence. Organised armed violence seems to lower their chances. Unarmed collective violence has unclear effects. The abstract gives no example of it; riots are the usual one, and they are the subject of [[kadivar-2018-unarmed-collective-violence]].

## Method
A narrative review of two decades of studies on violent flanks and movement outcomes, by the lead author of the original success-rate finding. It also covers the direction of cause between violence and outcomes. Abstract read on OpenAlex. No pooled estimate is reported there.

## Key findings
- The balance of evidence: organised armed action alongside a nonviolent movement reduces its odds of success.
- Unarmed collective violence: findings point both ways.
- Studies differ in unit of analysis, scope, intensity of violence and how media frame it. The review asks for more precision on each.

## Replication and critique
No retraction on the record. This is a review by an interested party, so it should not be counted as independent support for [[stephan-2008-why-civil-resistance-works]]. It does concede ground to critics such as [[kadivar-2018-unarmed-collective-violence]] and [[anisin-2020-debunking-nonviolent-myths]] on unarmed violence. It is not a meta-analysis. On the underlying success-rate finding, three held notes carry the dispute on. [[dworschak-2023-civil-resistance-streetlight]], peer reviewed and read in full, re-runs the eight main models of the 2011 book from the book's own files. The coefficients and standard errors reproduce. Three of the eight printed significance marks do not reproduce for nonviolence alone. The lead is not robust to one added simulated failed nonviolent campaign, to resampling or to an unmeasured confounder. Its verdict is no robust statistical evidence of a nonviolent lead, at most no difference; it is the same data, with simulated cases. Two 2026 preprints follow, both read as abstracts only. [[crabtree-2026-peaceful-resistance-evidence]] re-ran the 2011 book, reports misstated results and unstable estimates, and sees no clear basis for a large nonviolent advantage; its abstract names no dataset or estimate. [[chenoweth-2026-evidence-surprisingly-strong]] is the reply by the book's authors: they defend the advantage, above all for democratization, and say that equal success rates would still favour nonviolence on cost. This review came out before both preprints and answers neither.

## What it changes in the map
The lead author's 2023 account of where the debate stood. It narrows the defensible claim: armed flanks hurt; the effect of unarmed collective violence is an open question. Read with [[chenoweth-2020-future-nonviolent-resistance]] on falling success rates.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[nonviolent-campaigns-succeed-more-often]]`; frontier: `[[frontier-movements-and-mobilization]]`, `[[review]]`; other notes: `[[chenoweth-2015-violent-flanks]]`, `[[chenoweth-2026-evidence-surprisingly-strong]]`, `[[crabtree-2026-peaceful-resistance-evidence]]`, `[[kadivar-2018-unarmed-collective-violence]]`.
