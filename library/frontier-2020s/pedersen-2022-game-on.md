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
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched by the skeptic on OpenAlex; title, authors, year, venue, volume and pages match; is_retracted false; every statement and number in the note is in the abstract; wording is the note's own."
  redteam:
    - "2026-12-13 Phase 5 red-team, from scratch: minor. Crossref and OpenAlex re-fetched; title, author, JFE 146(3) 1097-1119, 2022 and DOI match; is_retracted false; no Crossref update-to; CC BY licence confirms access open. Publisher version opened at the CBS repository (research-api.cbs.dk) to check the model: naive agents update as in DeGroot (1974), fanatics are stubborn. Fixes: two runs of 7 or more words shared with the abstract (the solutions list and the list of market patterns) reworded; 'which of the two wins' overstated the abstract's 'relative importance' and was softened. OpenAlex citing works (260) searched for comment, reply, replication, reanalysis, correction, retraction: nothing on this paper. frontier/review.md line 135 (a model, seen in data only as timing) matches."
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
No retraction (OpenAlex). As theory, it cannot be replicated, only tested. Its fit to GameStop is an illustration chosen after the event. The model treats naive investors as passive averagers of neighbours' views, a strong assumption. Empirical counterparts exist: [[lucchini-2022-reddit-committed-minorities]] finds committed, central users preceded the price surge, and [[cookson-2023-echo-chambers]] documents selective following among investors. [[bradley-2024-wallstreetbets-research]] shows forum content was informative before the squeeze, which a pure naive-and-fanatic reading would miss. Influence studies outside finance, such as [[bakshy-2011-everyones-influencer]], warn that single influencers are unreliable triggers.

## What it changes in the map
It supplies the formal mechanism for meme stocks: stubborn nodes plus network learning. It also gives a testable variable, the follower share of fanatics versus rational investors. Descriptive; not advice.

## Cards that depend on it
Meme stocks. Finfluencers. Bubbles and network learning.
