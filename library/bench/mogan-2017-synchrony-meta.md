---
id: mogan-2017-synchrony-meta
type: source-note
title: "To Be in Synchrony or Not? A Meta-Analysis of Synchrony's Effects on Behavior, Perception, Cognition and Affect"
authors: ["Mogan, Reneeta", "Fischer, Ronald", "Bulbulia, Joseph A."]
year: 2017
venue: "Journal of Experimental Social Psychology, 72, 13-20"
doi_or_url: 10.1016/j.jesp.2017.03.009
verified: true
verified_via: https://api.crossref.org/works/10.1016/j.jesp.2017.03.009
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: meta-analysis
independence_group: fischer-bulbulia-ritual
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex, Crossref, PubMed, GOV.UK, Open Library or the publisher page; metadata, numbers and wording compared with the opened record"
    - "added to Replication and critique: Atwood, Schachner and Mehr 2022 expectancy critique (abstract opened at OpenAlex)"
    - "record-only note: abstract still unobtainable (Semantic Scholar and Europe PMC tried again); must not be cited as support"
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0058 (L-A); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1162/opmi_a_00067 (200): Atwood, Schachner and Mehr, abstract read.'
  changed:
  - 'Replication and critique: the name-and-DOI citation of the expectancy critique became a link to its note; the stale no-note clause was cut.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line. Links that replace a DOI or record address: doi_or_url of each linked note matches the DOI removed; the sentences about those studies are otherwise unchanged. Checked: 10.1162/opmi_a_00067; cached OpenAlex abstract read and the two statements about it hold. The cut no-note clause was stale. wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
librarian_twin_r4: {date: 2026-12-27, changed: "rennung-2016 line rewritten from its full text, with the blinded and unblinded results for attitudes and behaviour; deps line lists the citing files"}
skeptic_twin_r4: {date: 2026-12-27, checked: "Whole diff against HEAD: the rennung-2016 lines and the deps line. PMC5137339 opened through NCBI today: overall g = 0.48; Table 5, attitudes 0.31 (0.13 to 0.48, k = 11) blinded and 0.60 unblinded; behaviour 0.07 (-0.19 to 0.33, k = 9) blinded and 0.63 unblinded; the blinded behaviour effect does not differ from zero (p = .58). Same figures in the rennung-2016 note. OpenAlex still holds no abstract for this paper. Deps line equals a grep of the repo. No 7-word run with the full text.", verdict: pass}
---
## Thesis
A meta-analysis of experiments in which people move or vocalise in time with others. It asks what synchrony does to four kinds of outcome: behaviour, perception, cognition and affect.

## Method
Meta-analysis, as stated in the title. The record was confirmed on Crossref and OpenAlex. The publisher withholds the abstract from Crossref, OpenAlex, Semantic Scholar and CORE, and the publisher page blocked access. No abstract or full text was read.

## Key findings
- Record confirmed: volume 72, pages 13 to 20, published online April 2017.
- Number of studies, pooled effect sizes and moderators: not verified.
- Do not cite this note for a number or a direction until someone reads the paper.

## Replication and critique
No retraction on the OpenAlex record. An independent meta-analysis of the same literature is [[rennung-2016-synchrony-prosociality-meta]], whose full text was opened again on 2026-12-27 (PMC5137339). Its overall effect is medium (g = 0.48), but the size depends on whether the experimenter was blinded (Table 5). For attitudes g is 0.60 without blinding and 0.31 (95% CI 0.13 to 0.48, 11 experiments) with it. For behaviour g is 0.63 without blinding and 0.07 (-0.19 to 0.33, 9 experiments) with it, which cannot be told apart from zero. That is a warning for this literature as a whole, and any pooled figure in the present paper needs the same split before it is used. Most synchrony experiments use small groups in laboratories, not crowds. [[atwood-2022-expectancy-synchrony]] argues that experimenter and participant expectancy may explain the synchrony effect. It reports that most published studies do not control for experimenter bias and that several independent replications with added controls did not find the original effects.

## What it changes in the map
Potentially the pooled estimate the claim needs. At present it only confirms that such an estimate exists.

## Cards that depend on it
As of 2026-12-27 these files cite the note: card [[collective-effervescence]]; claim [[collective-effervescence-bonds-ritual-crowds]].
