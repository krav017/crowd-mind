---
id: isenberg-1986-group-polarization-meta
type: source-note
title: "Group polarization: A critical review and meta-analysis"
authors: ["Isenberg, Daniel J."]
year: 1986
venue: "Journal of Personality and Social Psychology, 50(6), 1141-1151"
doi_or_url: 10.1037/0022-3514.50.6.1141
verified: true
verified_via: https://api.openalex.org/works/doi:10.1037/0022-3514.50.6.1141
verified_on: 2026-12-13
unverified_reason:
access: paywalled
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
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
redteam_fix_r1: {date: 2026-12-26, changed: "map line: support for the laboratory effect is now marked as not read on an opened page; venue carries volume and pages from the OpenAlex record; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Fresh full review: git diff ebc3b01 read and the whole body checked. OpenAlex record and abstract opened: 50(6), 1141-1151, studies 1974 to 1982, two mechanisms, text cut off at 21 pu, so the not-read marks are right. The full abstract was looked for: Crossref has none, Semantic Scholar withholds it, ERIC and Europe PMC hold no record, PsycNET 403 (left alone). Only-meta-analysis line tried with a grep of library: holds. Abstracts opened for Schkade 2010, Gronlund 2015 and Fishkin 2021: directions match. Fixed in place: laboratory groups was stated as a fact and is not in the opened text, now marked not verified. No solid grade rests on the note; both claims already say its result is unread.", verdict: minor}
---
## Thesis
A review and meta-analysis of the two leading explanations of group polarization: people shift to look good next to others (social comparison), and people shift because they hear new arguments for the side they already lean to (persuasive arguments).

## Method
Covers group polarization studies from 1974 to 1982 that address one or both mechanisms. It summarises effect sizes from 21 sources; the OpenAlex abstract is cut off mid-word at that point. Volume 50, issue 6, pages 1141 to 1151 via Crossref. The rest of the abstract and the article text were not read.

## Key findings
- The opened part of the abstract confirms the scope, the two mechanisms and the count of 21.
- The pooled effect sizes are not in the opened text, so none are recorded here.
- Secondary accounts say both mechanisms received support, with persuasive arguments the stronger. That was not read on an opened page.

## Replication and critique
No retraction found. The pool is small and comes from one eight-year period, before publication bias checks were routine. That its groups were laboratory groups is not stated in the opened part of the abstract: not verified. It tests mechanisms more than it tests whether polarization appears outside the laboratory. For field evidence see [[schkade-2010-deliberation-extremism]], which supports the effect, and [[gronlund-2015-enclave-deliberation]] and [[fishkin-2021-america-one-room]], which show it can be absent or reversed under structured deliberation. The earlier narrative review is [[myers-1976-group-polarization]].

## What it changes in the map
The only meta-analysis for the group polarization claim in this library. It is cited as support for the laboratory effect; the result itself was not read on an opened page, because the abstract on OpenAlex is cut off before the findings. The effect size and the mechanism ranking still need a reading of the full text.

## Cards that depend on it
As of 2026-12-26 these files cite the note: card [[group-polarization]]; claims [[group-polarization-in-deliberation]], [[unstructured-like-minded-talk-polarizes]].
