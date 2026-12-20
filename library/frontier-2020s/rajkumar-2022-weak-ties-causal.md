---
id: rajkumar-2022-weak-ties-causal
type: source-note
title: "A causal test of the strength of weak ties"
authors: ["Rajkumar, Karthik", "Saint-Jacques, Guillaume", "Bojinov, Iavor", "Brynjolfsson, Erik", "Aral, Sinan"]
year: 2022
venue: "Science, 377(6612), 1304-1310"
doi_or_url: 10.1126/science.abl4476
verified: true
verified_via: https://api.openalex.org/works?search=A%20causal%20test%20of%20the%20strength%20of%20weak%20ties&per-page=2
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
Randomly adding weak ties to people's professional networks raises job mobility. The effect is real and causal, but it is not linear and it depends on industry.

## Method
Analysis of several large randomized experiments on LinkedIn's connection-recommendation algorithm. The experiments varied how many weak ties people were shown. The abstract reports more than 20 million people over 5 years; about 2 billion new ties were formed in that time, and 600,000 new jobs. Tie strength was measured in two ways: interaction intensity and number of mutual connections. Record and abstract opened on OpenAlex. Whether the analysis was preregistered was not stated in the abstract, so the note is filed as a primary study.

## Key findings
- Weaker ties increased job transmission, up to a point. Beyond it, returns to weakness diminished: an inverted U.
- The most job moves came from ties that were moderately weak when measured by mutual connections, and from the weakest ties when measured by interaction intensity.
- Weak ties helped more in more digital industries. Strong ties helped more in less digital industries.
- The abstract gives no effect sizes.

## Replication and critique
No retraction (OpenAlex). This is the first large experimental test of [[granovetter-1973-weak-ties]]. It conflicts in part with the observational Facebook results in [[gee-2017-strong-ties-job-finding]], where a single strong tie was worth more than a single weak tie. The two can be reconciled: different platforms, different outcome measures, and randomization here against correlation there. The evidence comes from one platform and one algorithm, which limits generalisation. No independent replication was found.

## What it changes in the map
It moves the weak-tie claim from theory plus correlation to causal evidence, with two qualifiers: moderately weak beats weakest, and the effect varies by industry.

## Cards that depend on it
Weak ties and bridging. Job information diffusion. Platform algorithms as network shapers.
