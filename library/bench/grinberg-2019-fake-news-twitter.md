---
id: grinberg-2019-fake-news-twitter
type: source-note
title: "Fake news on Twitter during the 2016 U.S. presidential election"
authors: ["Grinberg, Nir", "Joseph, Kenneth A.", "Friedland, Lisa", "Swire-Thompson, Briony", "Lazer, David M. J."]
year: 2019
venue: "Science, 363(6425), 374-378"
doi_or_url: 10.1126/science.aau2706
verified: true
verified_via: https://api.openalex.org/works?search=Fake%20news%20on%20Twitter%20during%20the%202016%20U.S.%20presidential%20election&per-page=1
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: lazer-twitter-voter-panel
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "... nearly 80% of fake news sources shared."
      after: "... nearly 80% of the shares of fake news sources."
    - before: "... news sources were conservative-leaning, older and heavy consumers of political news."
      after: "... news sources were older, conservative-leaning and heavy consumers of political news."
    - before: "- A cluster of fake news sources shared an audience on the"
      after: "- One cluster of fake news sources had a shared audience on"
    - before: "- Across the political spectrum, most political news exposure still came from"
      after: "- Mainstream media still supplied most political news exposure, for people across"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: fail
  checked: "The reworded sentences are faithful: meaning, numbers and links unchanged against the diff. The note is held back for an older line."
  reasons:
    - "Key findings, first bullet (1% and 80%), shares a run of 7 tokens with the abstract. It is older than this batch. The sweep left it out because its label list counts 'of' as a statistic label. The bullet keeps the abstract's subject, verb and figures in the same order, so it is the source's wording, not a number string. The batch reworded the second bullet for the same construction. Reword and resubmit."
librarian_wording_r6b:
  date: 2026-12-19
  agent: librarian
  check: "Each pair rewords one sentence that shared a run of 7 or more tokens with the OpenAlex abstract. No number, name, scope or meaning was changed. Abstract re-fetched from OpenAlex on 2026-12-19 and the run check re-run."
  changed:
    - before: "- 1% of individuals accounted for 80% of exposures to fake news sources."
      after: "- 80% of exposures to fake news sources fell on 1% of individuals."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://api.openalex.org/works?search=Fake%20news%20on%20Twitter%20during%20the%202016%20U.S.%20presidential%20election&per-page=1 (200)"
    - "https://api.openalex.org/works/doi:10.1126/science.aau2706 (200)"
    - "https://api.crossref.org/works/10.1126/science.aau2706 (200)"
  checked:
    - "Record: the verified_via OpenAlex search returns this work first (DOI 10.1126/science.aau2706); OpenAlex by DOI and Crossref match title, five authors, Science 363(6425), 374-378, January 2019; is_retracted false; closed access, so paywalled is right."
    - "Reworded first Key findings line (r6b): 80% of exposures on 1% of individuals, as in the before-line and the abstract. Four reworded r6 lines: same meaning."
    - "Held run from review_wording_r6 (7 tokens in the 1% and 80% bullet) is broken. 7-word run check of the body (quoted spans removed) against the OpenAlex and Crossref abstracts re-fetched today: no run of 7 or more; longest is 6 tokens."
    - "evidence_type primary-study, independence_group lazer-twitter-voter-panel: right."
---
## Thesis
Fake news on Twitter in 2016 was a concentrated phenomenon. A tiny group of accounts saw and shared most of it, while most people's political news came from mainstream outlets.

## Method
Observational study of Twitter accounts matched to registered United States voters during the 2016 election. The authors measured exposure to and sharing of content from fake news sources. Record and abstract opened on OpenAlex. The panel size is not in the abstract.

## Key findings
- 80% of exposures to fake news sources fell on 1% of individuals.
- 0.1% of individuals accounted for nearly 80% of the shares of fake news sources.
- The people most engaged with fake news sources were older, conservative-leaning and heavy consumers of political news.
- One cluster of fake news sources had a shared audience on the extreme right.
- Mainstream media still supplied most political news exposure, for people across the political spectrum.

## Replication and critique
No retraction (OpenAlex). The concentration result was repeated for the 2020 election by an overlapping team in [[baribi-bartov-2024-supersharers]]. Independent teams using other data reach the same conclusion: Facebook sharing in [[guess-2019-fake-news-facebook]], web browsing in [[guess-2020-untrustworthy-websites]] and its 2020 repeat [[moore-2023-untrustworthy-websites-2020]]. Limits: one platform, one election, registered voters only, and fake news defined by source, not by story.

## What it changes in the map
It is the anchor source for concentrated exposure. It supplies the two verified percentages most often quoted.

## Cards that depend on it
Exposure concentration. Heavy-tailed participation online, see also [[vosoughi-2018-true-false-news]].
