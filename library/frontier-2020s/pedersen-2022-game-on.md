---
id: pedersen-2022-game-on
type: source-note
title: "Game on: Social networks and markets"
authors: ["Pedersen, Lasse Heje"]
year: 2022
venue: "Journal of Financial Economics, 146(3), 1097-1119"
doi_or_url: 10.1016/j.jfineco.2022.05.002
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.jfineco.2022.05.002
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: theory
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched by the skeptic on OpenAlex; title, authors, year, venue, volume and pages match; is_retracted false; every statement and number in the note is in the abstract; wording is the note's own."
  redteam:
    - "2026-12-13 Phase 5 red-team, from scratch: minor. Crossref and OpenAlex re-fetched; title, author, JFE 146(3) 1097-1119, 2022 and DOI match; is_retracted false; no Crossref update-to; CC BY licence confirms access open. Publisher version opened at the CBS repository (research-api.cbs.dk) to check the model: naive agents update as in DeGroot (1974), fanatics are stubborn. Fixes: two runs of 7 or more words shared with the abstract (the solutions list and the list of market patterns) reworded; 'which of the two wins' overstated the abstract's 'relative importance' and was softened. OpenAlex citing works (260) searched for comment, reply, replication, reanalysis, correction, retraction: nothing on this paper. frontier/review.md line 135 (a model, seen in data only as timing) matches."
librarian_twin_r8: {date: 2026-12-27, changed: "Replication and critique: the order of commitment and price in the GameStop study now follows its full text (PMC8984357, section 2.1, opened today); deps line lists the citing files"}
skeptic_twin_r8: {date: 2026-12-27, checked: "Lucchini full text (PMC8984357) opened, abstract and section 2.1. Fixed in place: the note said flatly that commitment did not come before the first jump; it now gives the abstract's order claim beside the daily counts. Dependents list checked by script. wording_check offline: 0 prose hits", verdict: minor}
---
## Thesis
Prices can be driven by who listens to whom. A formal model puts a social network inside an asset market and derives bubbles, volume bursts, momentum and reversal from it.

## Method
Theory paper. The model is solved exactly, giving formulas for asset prices, holdings and what each investor believes. Four investor types trade over time: naive investors who learn from their network, fanatics who hold fixed views and may spread false news, and rational investors with short and long horizons. The author applies the model to the GameStop episode and to older bubbles. Record and abstract opened via OpenAlex; the published PDF (CC BY) was opened at the CBS repository to confirm that naive investors update by DeGroot-style averaging.

## Key findings
- Over time, the views of fanatics and of rational investors come to dominate naive investors' beliefs.
- How much weight each of the two carries depends on how many influencers follow it.
- In the model, shocks spread along the network, influencers and thought leaders move prices a lot, and markets show bubbles, spikes in trading volume, momentum in prices and fundamentals, and later reversal.
These are model results. The abstract reports no empirical estimates.

## Replication and critique
No retraction (OpenAlex). As theory, it cannot be replicated, only tested. Its fit to GameStop is an illustration chosen after the event. The model treats naive investors as passive averagers of neighbours' views, a strong assumption. Empirical counterparts exist: [[lucchini-2022-reddit-committed-minorities]] finds that the early committed users were central in the network. Its abstract puts the rise in commitment before the first price surge, but its daily counts show the tenfold rise on the same day as the first jump, 14 January 2021, and a clear lead only over the second surge, of 25 and 26 January (that note, Key findings). [[cookson-2023-echo-chambers]] documents selective following among investors. [[bradley-2024-wallstreetbets-research]] shows forum content was informative before the squeeze, which a pure naive-and-fanatic reading would miss. Influence studies outside finance, such as [[bakshy-2011-everyones-influencer]], warn that single influencers are unreliable triggers.

## What it changes in the map
It supplies the formal mechanism for meme stocks: stubborn nodes plus network learning. It also gives a testable variable, the follower share of fanatics versus rational investors. Descriptive; not advice.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[finfluencers]], [[meme-stocks]]; case [[gamestop-2021]]; frontier files [[frontier-retail-investors-and-social-finance]], [[hypothesis-finfluencer-audience-ignores-accuracy]], [[review]].
