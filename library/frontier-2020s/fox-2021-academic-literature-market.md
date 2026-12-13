---
id: fox-2021-academic-literature-market
type: source-note
title: "An experimental study of the generation of inequality and unpredictability in an artificial academic literature market"
authors: ["Fox, Nicholas W.", "Grigoryan, Edmond", "Honeycutt, Nathan", "Jussim, Lee J."]
year: 2021
venue: "MetArXiv (OSF Preprints), preprint"
doi_or_url: 10.31222/osf.io/w968j
verified: true
verified_via: https://api.openalex.org/works/doi:10.31222/osf.io/w968j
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
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched by the skeptic at https://api.openalex.org/works/doi:10.31222/osf.io/w968j; title, authors, year, venue, pages and every number compared with the opened abstract; no retraction flag; wording is not close to the abstract"
    - "user counts, Gini values and unpredictability values re-read by the skeptic in the preprint PDF downloaded from https://osf.io/download/w968j/"
    - "evidence_type replication kept: an independent team reuses the Music Lab multiple-worlds design and measures; it is a small unreviewed preprint and must not serve as the replication key for a solid grade"
    - "Red-team pass 2026-12-13: record re-fetched at OpenAlex; PDF re-downloaded from https://osf.io/download/w968j/ and every number found in the text. Crossref search found no journal version. The paper does not call itself a replication; the type is kept as a conceptual replication that reuses the Music Lab design and measures. A loose phrase calling academic papers a cultural product was corrected."
    - "Second red-team pass 2026-12-13: OpenAlex and Crossref re-fetched, PDF re-downloaded from https://osf.io/download/w968j/; all numbers found in the text. evidence_type changed from replication to primary-study: the paper never calls itself a replication, it changes the product and the population, and it is a 215-user unreviewed preprint. The field feeds the solid-grade gate in tools/validate.py, so the stricter type stands. The body now says conceptual extension."
---
## Thesis
Showing download counts makes article downloads more unequal and the winners less predictable, as in the Music Lab.

## Method
A multiple-worlds web experiment with 48 academic papers shown to psychologists. One control world showed no counts and random order. Three identical influence worlds showed true download counts. The tool had 215 unique users over 63 days in 2018: 71 in the control world and 56, 43 and 45 in the influence worlds. They rated 906 abstracts and downloaded 270 full texts. Inequality was the Gini coefficient per world with bootstrapped 95% intervals. Record and abstract opened on OpenAlex; numbers read in the preprint PDF from OSF.

## Key findings
- Gini coefficient 0.38 in the control world against 0.66, 0.66 and 0.60 in the three influence worlds. The control interval excluded all three.
- Unpredictability of success was 0.008 in the control condition and 0.05 in the influence condition, with non-overlapping intervals.
- In an exploratory analysis, abstracts were rated higher when counts were shown.
- The three influence worlds did not differ from each other in inequality.

## Replication and critique
This is a preprint. No journal version turned up in a Crossref search on 2026-12-13, so it is not peer reviewed. The sample is small: 215 users, one control world and three influence worlds, about 50 people per world. The text read does not state a preregistration. The rating analysis is exploratory by the authors' own account. It is an independent team and a different product type from [[salganik-2006-music-lab]], and it agrees in direction with [[epstein-2021-local-trends]]. It does not meet the bar of a large replication.

## What it changes in the map
It is a second small independent multiple-worlds test, a conceptual extension of the Music Lab design run with academic papers in place of songs. It is not typed as a replication. Two small tests in the same direction raise confidence in the pattern but do not replace one large test.

## Cards that depend on it
Cumulative advantage. Unpredictability of cultural markets. Multiple-worlds design.
