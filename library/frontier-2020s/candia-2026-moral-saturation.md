---
id: candia-2026-moral-saturation
type: source-note
title: "Saturation of moral language predicts lower content engagement on social media"
authors: ["Candia, Cristian", "Atari, Mohammad", "Kteily, Nour", "Uzzi, Brian"]
year: 2026
venue: "Nature Human Behaviour (online first, 2 September 2026)"
doi_or_url: 10.1038/s41562-026-02560-y
verified: true
verified_via: https://www.nature.com/articles/s41562-026-02560-y
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_wording_p8: {date: 2026-12-20, runs: 4, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
Moral language helps a post up to a point. Posts with moral relevance get more engagement, but posts in which moral words are packed too densely get less.

## Method
Observational study covering 13 socio-political topics and three platforms, with 1,621,147 observations in total: Twitter (n = 530,104), Reddit (n = 1,048,653) and 8chan (n = 42,390). Moral content was scored with word embeddings matched against an expert-validated moral dictionary. Two measures were separated. Moral loading is the overall moral relevance of a post. Moral density is how concentrated moral content is across its words. Negative-binomial models related both to engagement. Record confirmed in Crossref and OpenAlex; abstract read on the publisher page.

## Key findings
- In every dataset, engagement rose with moral loading: the association was positive, with coefficients from 1.12 to 9.07.
- Holding loading fixed, engagement fell with moral density: the association was negative, with coefficients from -4.71 to -0.40.
- Engagement peaked at a density of 0.30 and was lower below that point (2.28-fold) and above it (2.78-fold).

## Replication and critique
Published in September 2026; no retraction and no replication yet, so treat it as a single new study. It comes from a team independent of [[brady-2017-moral-contagion]]. It partly supports the claim, since moral relevance goes with engagement, and partly opposes the per-word reading in [[brady-2025-moral-contagion-replication]], since more moral words do not keep adding shares. It is correlational, and the cautions in [[burton-2021-reconsidering-moral-contagion]] apply.

## What it changes in the map
Adds a ceiling to the moral-language effect: an inverted U, not a straight line. A card should not say "more moral words, more spread".

## Cards that depend on it
Moral contagion. Overmoralization penalty. Message design for sharing and how it backfires.
