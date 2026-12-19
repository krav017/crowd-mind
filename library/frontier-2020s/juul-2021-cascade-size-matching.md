---
id: juul-2021-cascade-size-matching
type: source-note
title: "Comparing information diffusion mechanisms by matching on cascade size"
authors: ["Juul, Jonas L.", "Ugander, Johan"]
year: 2021
venue: "Proceedings of the National Academy of Sciences, 118(46), e2100786118"
doi_or_url: 10.1073/pnas.2100786118
verified: true
verified_via: https://api.openalex.org/works?search=Comparing%20information%20diffusion%20mechanisms%20by%20matching%20on%20cascade%20size&per-page=1
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: critique
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "... with methods that control for joint cascade statistics: the true and false"
      after: "... with methods that apply controls for joint cascade statistics: the true and"
    - before: "- For videos, images, news and petitions, structural differences remain after size"
      after: "- Among videos, images, news and petitions, the structural differences remain after"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
Depth, breadth and speed of a cascade all depend on its size. Compare cascades of equal size, and most of the reported structural gap between false and true news disappears.

## Method
Reanalysis of two published Twitter datasets with methods that apply controls for joint cascade statistics: the true and false news cascades of [[vosoughi-2018-true-false-news]], and the comparison by Goel and colleagues of videos, pictures, news and petitions. The authors also analyse classical diffusion models. Record and abstract opened on OpenAlex.

## Key findings
- For false and true news, the reported structural differences are almost entirely explained by false cascades being larger.
- Among videos, images, news and petitions, the structural differences remain after size is controlled.
- The authors read this as true and false news spreading by similar mechanisms, differing mainly in basic infectiousness.
- The abstract gives no numbers.

## Replication and critique
No retraction (OpenAlex). This is a critique of the interpretation, not of the data. It leaves the size result standing: false fact-checked stories did reach more people. It removes the idea that falsehood travels by a special deeper or faster route. It inherits the sampling limit of the original data, which hold only fact-checked stories; [[drolsbach-2023-community-fact-checked]] shows the direction flips under a different selection of posts.

## What it changes in the map
The claim should be worded as larger cascades among fact-checked rumors, not farther and faster in structure.

## Cards that depend on it
Rumor and misinformation cascades. Cascade structure, see also [[weng-2013-virality-community]].
