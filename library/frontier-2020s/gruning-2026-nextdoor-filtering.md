---
id: gruning-2026-nextdoor-filtering
type: source-note
title: "Filtering Offensive Content Changes Its Visibility but Not User Behavior: Two Randomized Controlled Trials with 200,000 Users on Nextdoor"
authors: ["Grüning, David J.", "Katsaros, Matthew"]
year: 2026
venue: "arXiv preprint 2607.21853 (version 2)"
doi_or_url: https://arxiv.org/abs/2607.21853
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2607.21853
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: minor
  date: 2026-12-13
  checks:
    - "Record re-fetched at the arXiv API: 2607.21853v2, posted 23 July 2026, updated 6 August 2026, cs.HC and cs.SI, two authors, no DOI or journal reference. OpenAlex lists it with is_retracted false."
    - "Every finding checked against the arXiv abstract: two trials of about 100,000 users each; Study 1 (2022) report-triggered comment filter, 12% fewer views, no effect on eleven further measures; Study 2 (2023 to 2024) Perspective API scoring, 95% fewer views, no effect on thirteen further measures; trials differ in content type, mechanism, classifier and country."
    - "Earlier preprints confirmed at Crossref and the OSF API: Katsaros, Grüning and Lou, PsyArXiv nxuqy, 23 January 2024; Grüning and Katsaros, PsyArXiv 5dy97, version 1 13 September 2025, version 2 27 July 2026."
    - "Retraction and comment search: OpenAlex title search; no comment or reply. Preprint, not peer reviewed."
    - "Close wording: no 7-word run shared with the abstract."
  fixes:
    - "Removed an unsourced comparison: the note said, under 'Limits, from the abstract', that Nextdoor carries less political content than X or Facebook. The abstract says only that it is a local platform. Narrowed."
---
## Thesis
On the neighbourhood platform Nextdoor, filtering offensive but rule-compliant content cut how often it was seen, sometimes almost to zero, but did not change how users visited, read or posted.

## Method
Two randomized controlled trials run on the platform, each with about 100,000 users. Study 1 (2022): a filter triggered by user reports, applied to comments in post threads. Study 2 (2023 to 2024): posts and comments were scored by Google Jigsaw's Perspective API when created, and high scorers were filtered from the newsfeed. The abstract says the two trials differed in content type, filtering mechanism, classifier and country.

Sources opened on 2026-12-13. Record and abstract: arXiv API (verified_via), entry 2607.21853v2, first posted 23 July 2026, updated 6 August 2026, categories cs.HC and cs.SI, 9 pages, 3 figures, 7 tables. No DOI or journal reference listed. The full text was not opened, so the countries, outcome definitions, confidence intervals and preregistration status are not verified.

## Key findings
From the abstract only.
- Study 1: views of offensive comments fell by a modest 12%. None of eleven further measures of platform behaviour changed significantly.
- Study 2: views of offensive posts fell by 95%. None of thirteen further measures changed significantly.
- Across both trials, filtering did not alter platform visits, content consumption or content production.

## Replication and critique
Preprint, not peer reviewed as of 2026-12-13. No retraction or reply found (arXiv record; OpenAlex search by title, 2026-12-13). The trials ran inside the platform's own systems, so outsiders cannot re-run them; the authors' affiliations and data-access terms were not read. The same OpenAlex search shows earlier single-trial preprints by the same authors: Katsaros, Grüning and Lou 2024 (PsyArXiv doi 10.31234/osf.io/nxuqy) and Grüning and Katsaros 2025 (PsyArXiv doi 10.31234/osf.io/5dy97_v2), titles and author lists only. They are probably earlier reports of Study 1 and Study 2; not confirmed, and not independent of this paper.

Limits, from the abstract. Nextdoor is a local platform; the abstract does not say how much political content it carries, so any comparison with X or Facebook on that point is untested here. The outcomes are platform behaviour; no attitude, polarization or well-being outcome is reported in the abstract. Null results across many outcomes need confidence intervals, not read here, before they can be called precise.

Tension to note: [[beknazar-yuzbashev-2025-toxic-content-engagement]] found that hiding toxic content on Facebook, Twitter and YouTube lowered engagement. Platform, classifier, threshold, sample and design differ, so the two results do not directly conflict, but they do not agree on whether toxicity drives engagement.

## What it changes in the map
It is the largest field test found of content filtering, and it finds visibility moved without behaviour moving. That weakens the idea that offensive content is a main driver of engagement on every platform. It does not test political attitudes.

## Cards that depend on it
[[engagement-ranking]], [[moral-outrage]].
