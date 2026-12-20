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
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "- Trust in implementing institutions has been stable or rising."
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
    - before: "It combines 3,377 surveys run by 50 projects in 143 countries between 1958 and 2019."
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
---
## Thesis
Whether trust is falling depends on which institution, which country and which years are examined. The authors argue that the quarrel between a crisis of trust and trendless fluctuation comes from mixing these up.

## Method
A pooled analysis of survey data in volume 55, article e15. It combines 3,377 surveys from 50 survey projects. They cover 143 countries and the years 1958 to 2019. Bayesian dynamic latent trait models estimate the underlying trend in trust for six institutions. Abstract read on OpenAlex. It pools thousands of surveys but is not an effect-size meta-analysis, so it is filed as a primary study.

## Key findings
- Trust in representative institutions has generally declined in recent decades worldwide.
- For implementing institutions, trust has been stable or rising.
- Countries and regions differ a great deal.
- The abstract does not list the six institutions or the size of the decline. Not verified.

## Replication and critique
- No retraction on the OpenAlex record.
- The series ends in 2019. It says nothing about the pandemic years or after.
- It confirms the United States pattern in [[brady-2022-declining-confidence-institutions]] for elected bodies, and contradicts any claim of a general collapse of institutional trust.
- Survey questions differ between projects. The latent-trait model smooths over that, which adds model dependence.
- A separate global survey finds trust in scientists is moderately high: [[cologna-2025-trust-scientists-68-countries]].

## What it changes in the map
It is the strongest single source for grading the trust claim. The claim as popularly stated is too broad. The supported version is narrower: trust in representative institutions is falling; trust in implementing institutions is not. The paper has no measure of trust in peers or in-groups, so the migration half stays untested.

## Cards that depend on it
Institutional trust; legitimacy; trust migration; crisis-of-democracy narrative.
