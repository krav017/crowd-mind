---
id: cologna-2025-trust-scientists-68-countries
type: source-note
title: "Trust in scientists and their role in society across 68 countries"
authors: ["Cologna, Viktoria", "Mede, Niels G.", "Berger, Sebastian", "Besley, John C.", "Brick, Cameron", "Joubert, Marina", "Maibach, Edward W.", "Mihelj, Sabina", "Oreskes, Naomi", "Schäfer, Mike S."]
year: 2025
venue: "Nature Human Behaviour"
doi_or_url: 10.1038/s41562-024-02090-5
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41562-024-02090-5
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
critscan_fix:
  date: 2026-12-14
  found: "Reanalysis preprint by Yang and Ma, 'Reconsidering Global Comparisons of Scientist Trustworthiness' (PsyArXiv, doi 10.31234/osf.io/xc6t7_v2, 2026), abstract read at https://api.openalex.org/works/doi:10.31234/osf.io/xc6t7_v2. Using the shared data, it finds no scalar invariance, country ranks that change for 62 of 68 countries under alignment, and non-robust links with populist attitudes and social dominance orientation."
  changed: "Added the reanalysis to Replication and critique; qualified the between-country finding in Key findings and the map paragraph; absence claims given searched lists. Status lowered to draft for skeptic re-check."
  resolved: "2026-12-14, skeptic, verdict minor. Yang and Ma abstract re-opened at OpenAlex (W7125588728, preprint, PsyArXiv, posted 2026-01-24, two authors, not retracted); every reanalysis statement in the note matches it (metric and scalar invariance not met, weighted observed means, four paths, competence and openness admissible on the pooled weighted path, 62 of 68 ranks changed, populism and SDO links near zero or non-robust, attitudes toward science held). Weight check: the preprint is labelled unreviewed, and the original 2025 article itself states only configural invariance (Results, the section on trust in scientists worldwide; full text opened at nature.com), so the caution on country ranks now rests first on the peer-reviewed article and only second on the preprint. No reply found (OpenAlex title search; one citing work, a same-lab scale paper). Fixed in place: added the original article's own invariance caveat; map paragraph re-weighted toward it; two runs shared with the 2025 abstract reworded; retraction line given a searched list."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
Public worry about a collapse of trust in science is not matched by survey data. In most of the countries surveyed, a majority trusts scientists and wants them to play a larger part in society and policy.

## Method
A preregistered survey of 71,922 respondents in 68 countries, published in volume 9, issue 4, pages 713 to 730. Trust in scientists and views on their public role were measured, then related to individual and country factors, including political orientation. Abstract read on OpenAlex. The author list has many more names than the ten recorded here; the OpenAlex record was read for the first ten.

## Key findings
- In most countries a majority trusts scientists.
- Most respondents want scientists to take a bigger part in public life and in making policy.
- Trust varies between and within countries, partly with political orientation. The between-country part rests on averaged observed scores; see the 2026 reanalysis under Replication and critique.
- The authors find no widespread lack of trust, but warn that a distrustful minority can still affect policy.
- Trust scores by country are not in the abstract. Not verified.

## Replication and critique
- No retraction or correction (searched: OpenAlex `is_retracted` field, Crossref update relations, and the article page at nature.com for correction or Matters Arising notices, 2026-12-14).
- A reanalysis by another team, Yang and Ma 2026 (PsyArXiv preprint, version 2, doi 10.31234/osf.io/xc6t7_v2, abstract read at OpenAlex), used the shared data. The original article does state the caveat itself: its factor analyses support only configural invariance, not metric or scalar (Results, section on trust in scientists across the world; full text opened at nature.com by the skeptic, 2026-12-14). The reanalysis's main points: the original paper itself reported that the trust scale lacked metric and scalar invariance across countries, yet compared countries on weighted means of observed scores. With alignment methods, only two of the four trust dimensions, competence and openness, gave usable solutions in the path closest to the original. On those aligned scores, the ranks of 62 of the 68 countries changed. Links between trust and science-related populism or social dominance orientation became near zero or fragile; the link with attitudes toward science held. It is an unreviewed preprint. No reply from the original authors was found (searched: OpenAlex for the reanalysis title and for the original title with reply, 2026-12-14).
- What survives: the abstract-level claim that majorities trust scientists in most countries is a within-country level, which the reanalysis does not dispute in its abstract. Country-by-country ranks and cross-national correlates are the parts now in doubt.
- The study is one cross-section. It cannot show a trend up or down.
- In the United States a repeated survey does show a fall after 2020: [[kennedy-2023-trust-scientists-decline]]. A high level and a recent decline can both be true.
- Many national samples came from online panels, which may over-represent educated respondents.

## What it changes in the map
It is the main opposing source for the trust-migration claim. One major institution, science, still holds majority trust across the world. Do not use it to rank countries or to tie trust to populism across countries. The article itself reports only configural invariance across countries, and the 2026 reanalysis, an unreviewed preprint, finds that ranks and the populism link shift once that is handled. Hold that limit until peer-reviewed work settles it. Any statement that people have moved their trust from institutions to peers must exclude science or show a trend this study cannot show.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[trust-migration-from-institutions-to-in-groups]]`; frontier: `[[frontier-pandemic-collective-behaviour]]`, `[[hypothesis-science-trust-fall-is-partisan]]`, `[[review]]`; other notes: `[[gallup-2019-wellcome-global-monitor]]`, `[[ireland-2026-science-versus-scientists-trust]]`, `[[kennedy-2023-trust-scientists-decline]]`, `[[valgardsson-2025-crisis-political-trust]]`.

Institutional trust; trust in science; expert authority; trust migration.
