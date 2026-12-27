---
id: guess-2020-untrustworthy-websites
type: source-note
title: "Exposure to untrustworthy websites in the 2016 US election"
authors: ["Guess, Andrew M.", "Nyhan, Brendan", "Reifler, Jason"]
year: 2020
venue: "Nature Human Behaviour, 4(5), 472-480"
doi_or_url: 10.1038/s41562-020-0833-x
verified: true
verified_via: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=32123342
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
    - "2026-12-13: concentration figure, diet share and sample size added from the full text (PMC7239673)"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
librarian_twin_r1: {date: 2026-12-27, changed: "Replication and critique: the 2020 repeat is now described by what it measured (share exposed at least once, and who), not as confirming concentration; the tie to the 2016 Twitter panel gives the two measures and why they cannot be set side by side; deps line lists citing files"}
skeptic_twin_r1: {date: 2026-12-27, checked: "git diff HEAD read, each changed sentence against a source opened today. PubMed 37055575: 26.2% in 2020 against 44.3% in 2016, older adults and conservatives still the most exposed, three other authors. PMC7239673: 62% of visits from the 20% with the most conservative news diets, deciles set by diet slant, not by amount. Grinberg abstract (OpenAlex): 1% of people, 80% of exposures. The line that the 2020 paper gives no concentration figure rests on its signed note, which records a search of the preprint text; the preprint link returned 403 today. Deps line matches a grep.", verdict: pass}
---
## Thesis
Visits to dubious news websites in 2016 were a small part of the average person's information diet. A subset of Americans with strong tastes for congenial content did most of the visiting.

## Method
Survey responses combined with web-traffic data from the 2016 United States presidential campaign. The authors measured visits to websites that publish factually dubious content. Record opened on OpenAlex; abstract read on PubMed (PMID 32123342). The sample size is not in the abstract.

## Key findings
- Supporters of Donald Trump were the most likely to visit these websites.
- The websites were often reached through Facebook.
- They made up a small share of information diets on average.
- Consumption was concentrated in a subset of people who strongly prefer pro-attitudinal information.
- The abstract gives no percentages.
- Added by the skeptic from the full text (author manuscript, PMC7239673, opened at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7239673 on 2026-12-13): 62% of visits to untrustworthy websites came from the 20% of people with the most conservative information diets. Untrustworthy sites were about 6% of the online news diet. The information-diet analysis covers 2,016 panel members.

## Replication and critique
No retraction (OpenAlex). The design was repeated for the 2020 election by a different team in [[moore-2023-untrustworthy-websites-2020]]. That paper measures who was exposed at least once: 26.2% of Americans in 2020, against 44.3% in 2016, with older adults and conservatives again the most exposed (abstract re-read on PubMed, 2026-12-27). It gives no figure for how concentrated the visits were (that note records a search of the preprint text), so it does not repeat the 62% result. On concentration, the Twitter panel in [[grinberg-2019-fake-news-twitter]] points the same way with a different measure: 1% of its people took 80% of exposures. The fifth of people here is picked by news diet, not by amount of exposure, so the two figures cannot be compared directly. Limits: website visits only, one election, and a source list that defines untrustworthy.

## What it changes in the map
It extends concentrated exposure from Twitter to web browsing, and links it to selective exposure by motivated partisans.

## Cards that depend on it
As of 2026-12-27 these files cite the note: claims [[fake-news-exposure-is-concentrated]], [[untrustworthy-source-volume-is-concentrated]]; frontier files [[frontier-misinformation-and-correction]], [[hypothesis-superspreader-supply-substitution]]. Related library note: [[guess-2021-online-media-diets]].
