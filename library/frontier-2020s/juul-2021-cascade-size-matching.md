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
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "... with methods that apply controls for joint cascade statistics: the true and"
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- Among videos, images, news and petitions, the structural differences remain after"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_twin_r7: {date: 2026-12-27, changed: "Replication: the line on the sampling limit now says that the original authors also tested stories no fact-checker had chosen, and that the abstract does not say whether those were size-matched; deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Abstract opened, and p. 1150 of the 2018 paper for the 13,240 cascades; match. The full text was not opened, as the note says. wording_check offline: 0 prose hits", verdict: pass}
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
No retraction (OpenAlex). This is a critique of the interpretation, not of the data. It leaves the size result standing: false fact-checked stories did reach more people. It removes the idea that falsehood travels by a special deeper or faster route. It inherits the sampling limit of the data it reuses, which the abstract describes as the cascades verified as true or false. The original authors also ran a check on 13,240 cascades that no fact-checker had covered and found nearly the same differences ([[vosoughi-2018-true-false-news]], p. 1150 of that paper). The abstract here does not say whether those were matched on size too; the full text was not opened (2026-12-27: PubMed Central serves scripts the front matter only, and its web page shows a bot check). [[drolsbach-2023-community-fact-checked]] shows the direction flips under a different selection of posts.

## What it changes in the map
The claim should be worded as larger cascades among fact-checked rumors, not farther and faster in structure.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[misinformation-spread]], [[narrative-economics]], [[structural-virality]]; claim [[false-news-spreads-faster-than-true]]; frontier files [[frontier-misinformation-and-correction]], [[hypothesis-fact-check-selection-spread-gap]], [[review]]; other files `methods/computational-social-science.md`, `methods/networks.md`. On cascade structure see also [[weng-2013-virality-community]].
