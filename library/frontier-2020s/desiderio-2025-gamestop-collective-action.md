---
id: desiderio-2025-gamestop-collective-action
type: source-note
title: "The dynamics of the Reddit collective action leading to the GameStop short squeeze"
authors: ["Desiderio, Antonio", "Aiello, Luca Maria", "Cimini, Giulio", "Alessandretti, Laura"]
year: 2025
venue: "npj Complexity, 2(1), 5"
doi_or_url: 10.1038/s44260-025-00029-z
verified: true
verified_via: https://api.openalex.org/works?per-page=4&search=The%20role%20of%20Reddit%20in%20the%20GameStop%20short%20squeeze
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: reddit-gamestop-shared-authors
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
librarian_change: "2026-12-13: removed the claim that lucchini-2022 is an independent comparison; it shares Aiello and Alessandretti; status lowered from verified to reviewed until the skeptic re-checks the change."
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Re-check of the independence wording. Crossref record re-opened: authors Desiderio, Aiello, Cimini, Alessandretti; npj Complexity 2, 5, February 2025. verified_via OpenAlex search re-run and returns this record. Abstract re-read: anticipation of volume, abrupt onset a few weeks before, waning with Twitter visibility, positions tracking market cap, GameStop then AMC, Nokia and BlackBerry. All match. Author overlap with both other notes correct."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "- The effect appeared abruptly a few weeks before the event."
      after: "- A few weeks before the event, the effect appeared abruptly."
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
Reddit discussion led GameStop trading volume for a few weeks before the January 2021 peak. That lead faded once the forum became widely visible through Twitter.

## Method
The authors apply high-resolution statistical time-series tools to Reddit activity, Twitter visibility and market data. They also track posts in which users show their own positions and treat the total as the community's collective stake. Only the abstract was read, at OpenAlex. Metadata were checked at Crossref.

## Key findings
- Rising Reddit discussion anticipated high trading volume.
- A few weeks before the event, the effect appeared abruptly.
- It weakened after the community gained wide visibility on Twitter.
- The community's posted positions closely tracked the stock's market capitalisation.
- The paper covers GameStop first, then AMC, Nokia and BlackBerry.
- The abstract gives no sample sizes or effect sizes, so none are given here.

## Replication and critique
No retraction flag at OpenAlex. Lead and lag in time series do not prove that Reddit caused the trading. Posted positions are self-selected and may be untrue. The paper keeps the short squeeze label that [[sec-2021-gamestop-staff-report]] disputes as the main driver. It shares authors with [[mancini-2022-gamestop-consensus]] (Desiderio and Cimini) and with [[lucchini-2022-reddit-committed-minorities]] (Aiello and Alessandretti). It is independent of neither, so the three notes carry one independence group. Only Mancini 2022 and Lucchini 2022 share no author. An unrelated team's study of the same forum is [[bradley-2024-wallstreetbets-research]], which tests post content against returns rather than timing.

## What it changes in the map
It answers who moved first: the forum led, and the wider public followed after the story spread. A forum's predictive lead ends when the crowd outside it joins.

## Cards that depend on it
Retail attention cascades; committed minorities; leading indicators from social data. Case: GameStop 2021.
