---
id: carter-2015-depletion-meta-analysis
type: source-note
title: "A series of meta-analytic tests of the depletion effect: Self-control does not seem to rely on a limited resource"
authors: ["Carter, Evan C.", "Kofler, Lilly M.", "Forster, Daniel E.", "McCullough, Michael E."]
year: 2015
venue: "Journal of Experimental Psychology: General, 144(4), 796-815"
doi_or_url: 10.1037/xge0000083
verified: true
verified_via: https://api.openalex.org/works/doi:10.1037/xge0000083
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added the 2014 precursor reanalysis"
  redteam:
    - "2026-12-13 red-team re-audit: fail, fixed in place; the note omitted the direct published rebuttal of this paper (Cunningham and Baumeister 2016); added from the opened abstract. Metadata, d values in linked notes and the 2014 precursor confirmed"
    - "2026-12-13 red-team re-audit, second pass: two key-findings bullets followed the abstract's wording too closely (runs of 7 and 8 shared words) and were rewritten; the rebuttal's claim that the data show a real effect added from its abstract"
librarian_twin_r1: {date: 2026-12-27, changed: "Replication and critique and map line: Dang and colleagues 2025 added from its abstract and open full text, with its limit for this paper's conclusion; the two near-zero multi-lab projects marked as one unit by shared authors; deps line lists citing files"}
skeptic_twin_r1: {date: 2026-12-27, checked: "git diff HEAD read, each changed sentence against a source opened today. Crossref author lists compared by script: ten names on both the 2016 and 2021 multi-lab papers, none of Carter, Kofler, Forster and McCullough on either. Own abstract (OpenAlex): conclusion limited to the usual laboratory methods. Dang 2025 full text at HAL: 30-40 minute first task, d 0.31 to 0.35, 14 samples, 2,078 people, five samples preregistered (pp. 2, 3, 5, 6); PMC8186735 Discussion also says most of the literature used first tasks under 10 minutes. The reading that the two results are compatible is marked as this note's own. Deps line matches a grep.", verdict: pass}
o3_p8: {date: 2026-12-27, added: [dang-2025-revisiting-ego-depletion], changed: "Replication and critique: the 2025 study is linked as a held note; its two estimates are now given apart, each with its control task and sample count; registration tied to five samples and the long-control contrast; no pooled registered figure in the article text"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read; every changed sentence of Replication and critique against the dang-2025 note and the paper. Dang 2025 full text fetched again today from HAL (hal-05355563v1) and read at p. 2 (first tasks under ten minutes), pp. 3 and 5 (four steps, which were registered), Table 1 (my sums: 815, 800, 463; five registered samples 551 of 1,615; short contrast 482 against 463), Table 2 p. 6 (0.35, 0.31, 0.01, intervals, I2 = 0), Table 3 p. 7 (0.19, 0.81, 0.39, 1.38), p. 7 (no moderation in five samples), p. 9 (visual load); OpenAlex W4415250348 (not retracted, 8 citing works, titles read: no outside repeat of the task pair); Crossref author lists compared by script (eight shared with dang-2021, Zerhouni alone with hagger-2016, none with vohs-2021). Impact bullets cured: link in place of the inline citation; the two estimates given apart with their sample counts; registration tied to five samples and the long-control contrast; no pooled registered figure in the article text. The no-note-yet line on the 2016 rebuttal holds (grep of library for its DOI and first author: this note only; not one of today's 14 papers). Whole file: grade words agree with today's claims. wording_check offline cross: 0 hits. Fixed in place, mechanical: the deps line gains the new claim, which lists this note as opposing.", verdict: minor}
---
## Thesis
When the evidence is tested with methods that guard against selective publication, there is very little sign that the depletion effect is real.

## Method
A set of focused meta-analytic tests of the sequential-task literature, abstract read via OpenAlex. The authors designed the tests to fix limits in earlier appraisals, chiefly [[hagger-2010-ego-depletion-meta-analysis]]. The abstract reports no study counts or effect sizes, so none are recorded here.

## Key findings
- The tests turned up almost no support for a real depletion effect. The authors limit this to the standard laboratory procedures.
- They read this as a serious problem for the limited-resource account of self-control, whether the resource is taken to be mental or bodily.
- Pooled estimates and counts: not verified.

## Replication and critique
A precursor by two of the same authors (Carter and McCullough, 2014, DOI 10.3389/fpsyg.2014.00823, abstract opened at https://api.openalex.org/works/doi:10.3389/fpsyg.2014.00823) applied bias corrections to the 2010 dataset and got an estimate no different from zero. The conclusion was later tested with new data. Two preregistered multi-lab studies found effects near zero: [[hagger-2016-ego-depletion-rrr]] (d = 0.04) and [[vohs-2021-ego-depletion-multisite]] (d = 0.06). The two share ten authors, so they are one independent unit. A third found a small effect of d = 0.10: [[dang-2021-ego-depletion-multilab]]. The same first author later found more: [[dang-2025-revisiting-ego-depletion]]. With a hard first task of 30 to 40 minutes that team reports d = 0.35 against an equally long easy task, in 14 samples with 815 people against 800, and d = 0.31 against a short easy task, in ten samples. Five of the 14 samples were preregistered, and for the first contrast only. The article text prints no pooled figure for those five; the supplement and the OSF files were not opened. This note reads the two results as compatible: the conclusion here covers the usual laboratory methods, and a first task that long is not one of them by the Dang team's account (p. 2). This paper drew a direct rebuttal from defenders of the resource model. Cunningham and Baumeister (2016, Frontiers in Psychology 7, 1639, DOI 10.3389/fpsyg.2016.01639, abstract opened at https://api.openalex.org/works/doi:10.3389/fpsyg.2016.01639, no note yet) object to which studies were excluded, to the reliance on small low-powered sub-analyses, to the lack of coding for study quality, and to the bias-correction estimators, which they call untested. They also claim that the 2015 data, read correctly, show a real effect. Baumeister is the originator of the depletion model, so the rebuttal is not independent. Bias-correction methods are debated more widely too, so this paper alone would not settle the matter; the preregistered data do most of the work. OpenAlex does not flag a retraction.

## What it changes in the map
It is the turning point from a medium pooled effect to an effect near zero. It gives the map an independent first author on the opposing side, separate from the replication consortia. That matters more now that the two consortia count as one unit: no author of this paper is on either list.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[ego-depletion]]`, `[[mental-effort-lowers-later-self-control]]`; methods: `[[evidence-literacy]]`; other notes: `[[baumeister-1998-ego-depletion]]`, `[[dang-2025-revisiting-ego-depletion]]`, `[[hagger-2010-ego-depletion-meta-analysis]]`, `[[hagger-2016-ego-depletion-rrr]]`, `[[vohs-2021-ego-depletion-multisite]]`.
