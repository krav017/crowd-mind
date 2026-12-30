---
id: valgardsson-2025-crisis-political-trust
type: source-note
title: "A Crisis of Political Trust? Global Trends in Institutional Trust from 1958 to 2019"
authors: ["Valgarðsson, Viktor Orri", "Jennings, Will", "Stoker, Gerry", "Bunting, Hannah", "Devine, Daniel", "McKay, Lawrence", "Klassen, Andrew"]
year: 2025
venue: "British Journal of Political Science"
doi_or_url: 10.1017/s0007123424000498
verified: true
verified_via: https://api.openalex.org/works/doi:10.1017/s0007123424000498
verified_on: 2026-12-26
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- For implementing institutions, trust has been stable or rising."
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; one shared run of 10 tokens remains in Method: counts of projects and countries and two years (number string, borderline). Reported to the orchestrator."
librarian_wording_r6b:
  date: 2026-12-19
  agent: librarian
  check: "Each pair rewords one sentence that shared a run of 7 or more tokens with the OpenAlex abstract. No number, name, scope or meaning was changed. Abstract re-fetched from OpenAlex on 2026-12-19 and the run check re-run."
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "It combines 3,377 surveys from 50 survey projects. They cover 143 countries and the years 1958 to 2019."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: minor
  opened:
    - "https://api.openalex.org/works/doi:10.1017/s0007123424000498 (200)"
    - "https://api.crossref.org/works/10.1017/s0007123424000498 (200)"
  checked:
    - "Record: OpenAlex (verified_via) and Crossref match title, seven authors, British Journal of Political Science 55, e15, online 12 February 2025; is_retracted false; CC BY 4.0."
    - "Reworded Method line (r6b): 3,377 surveys, 50 projects, 143 countries, 1958 to 2019, as in the before-line and the abstract. Reworded Key findings line (r6): same meaning."
    - "Held run from review_wording_r6 (10 tokens of counts and years in Method) is broken. 7-word run check of the body (quoted spans removed) against the OpenAlex and Crossref abstracts re-fetched today: no run of 7 or more; longest is 6 tokens in the first Key findings bullet."
    - "evidence_type primary-study, access open: right."
  fixes:
    - "What it changes in the map named parliaments, parties and governments as the falling institutions. The abstract names no institutions, and Key findings says so. Narrowed to 'trust in representative institutions is falling; trust in implementing institutions is not'."
redteam_fix_r1: {date: 2026-12-26, changed: "The scope word for the global trend is narrowed to the 89 democracies of the pooled models, and the six institutions and the size of the trends are filled in from the full text, opened today at the publisher page; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. Cambridge full-text PDF opened: country trends on the whole dataset; regional and global trends on 2,799 surveys in 89 countries, each a democracy (liberal or electoral) for most of the period on the Varieties of Democracy measure; six institutions split as the note has them; multi-level models 1990 to 2019: parliament -8.4 points, government -7.3, police +12.5, civil service +5.2; Stimson's algorithm: parliament about 18 points lower, police about 15 higher. All match. The legal system, which the paper calls broadly trendless worldwide, fits stable or rising. OpenAlex and Crossref records re-opened. Dependents line compared with grep.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "in the skeptic record of 2026-12-27 one clause is reworded, because it shared a run of words with the paper, and its closing statement on shared runs is removed; Replication and critique links the held series for 2018 to 2025; after the second key, the country count for its government item is set to 88 and the interval is added, from the ireland-2026 note"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "first pass failed the country count in the ireland-2026 sentence; the corrected one matches that note, Key findings: up 3.6 points (1.4 to 5.7), government item asked in 88 of the 95 same-mode countries, unreviewed preprint. The edit to the record of 2026-12-27 rewords one copied run and drops the untrue closing sentence on shared runs; no figure or verdict changed", verdict: pass}
---
## Thesis
Whether trust is falling depends on which institution, which country and which years are examined. The authors argue that the quarrel between a crisis of trust and trendless fluctuation comes from mixing these up.

## Method
A pooled analysis of survey data in volume 55, article e15. It combines 3,377 surveys from 50 survey projects. They cover 143 countries and the years 1958 to 2019. Bayesian dynamic latent trait models estimate the underlying trend in trust for six institutions. Abstract read on OpenAlex. The full text was opened at Cambridge Core on 2026-12-26 (https://doi.org/10.1017/s0007123424000498 resolved to the article page). Country trends use the whole dataset. The regional and global trends use a subset: 2,799 surveys in 89 countries that counted as democracies, liberal or electoral, for most of the period under the Varieties of Democracy classification. So the global result is a result for democracies. It pools thousands of surveys but is not an effect-size meta-analysis, so it is filed as a primary study.

## Key findings
- Trust in representative institutions has generally declined in recent decades across the 89 democracies in the pooled global models.
- For implementing institutions, trust has been stable or rising.
- Countries and regions differ a great deal.
- The six institutions (full text): parliament, government and political parties, treated as representative; the civil service, the legal system and the police, treated as implementing.
- Size, from the sensitivity analysis with multi-level regression models over 1990 to 2019 (full text): trust in parliament is predicted to fall about 8.4 percentage points and trust in government about 7.3; trust in the police is predicted to rise about 12.5 points and in the civil service about 5.2. A second method, Stimson's algorithm, gives larger moves: parliament about 18 points lower in 2019 than in 1990, police about 15 points higher. The abstract gives no sizes.

## Replication and critique
- No retraction on the OpenAlex record.
- The series ends in 2019. It says nothing about the pandemic years or after. For 2018 to 2025 see [[ireland-2026-science-versus-scientists-trust]], an unreviewed preprint with another trust question; in the average of the 88 same-mode countries where the item was asked, strong trust in the national government rose by 3.6 points (1.4 to 5.7).
- It confirms the United States pattern in [[brady-2022-declining-confidence-institutions]] for elected bodies, and contradicts any claim of a general collapse of institutional trust.
- Survey questions differ between projects. The latent-trait model smooths over that, which adds model dependence.
- A separate global survey finds trust in scientists is moderately high: [[cologna-2025-trust-scientists-68-countries]].

## What it changes in the map
It is the strongest single source for grading the trust claim. The claim as popularly stated is too broad. The supported version is narrower: trust in representative institutions is falling; trust in implementing institutions is not. The paper has no measure of trust in peers or in-groups, so the migration half stays untested.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[trust-migration-from-institutions-to-in-groups]]`; frontier: `[[hypothesis-science-trust-fall-is-partisan]]`; other notes: `[[brady-2022-declining-confidence-institutions]]`, `[[gallup-2026-confidence-institutions]]`, `[[pew-2025-public-trust-government]]`.
