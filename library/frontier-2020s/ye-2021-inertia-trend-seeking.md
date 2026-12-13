---
id: ye-2021-inertia-trend-seeking
type: source-note
title: "Collective patterns of social diffusion are shaped by individual inertia and trend-seeking"
authors: ["Ye, Mengbin", "Zino, Lorenzo", "Mlakar, Zan", "Bolderdijk, Jan Willem", "Risselada, Hans", "Fennis, Bob M.", "Cao, Ming"]
year: 2021
venue: "Nature Communications, 12, 5698"
doi_or_url: 10.1038/s41467-021-25953-1
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41467-021-25953-1
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: groningen-social-diffusion
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref and OpenAlex re-fetched: metadata match; no retraction flag."
    - "Full text opened at Europe PMC (PMC8481279): 180 enrolled, 148 played, 20 groups, 12 players with 2, 3 or 4 bots, 16 of 20 diffused, 15 explosive, 3 delayed, 99 players (67%), 36% and 31%, 24 rounds, and the 25% model threshold all found. No preregistration statement found."
---
## Thesis
Two habits of individuals shape how a convention flips. Inertia keeps people on their current choice and delays take-off. Trend-seeking makes people follow a visible shift, so the flip is explosive once it starts.

## Method
Online multi-round coordination game plus an agent-based model fitted to it. 180 people enrolled in 20 groups; 148 played. Each group had 12 players, made up of humans and 2, 3 or 4 computer bots (17%, 25% or 33%). Players chose between two strategies and saw the share choosing each in the last round. A money reward was paid only on full consensus and shrank with time. Bots first helped set a status quo, then held the alternative every round. A game ran until consensus or 24 rounds. Record and abstract opened via OpenAlex; full text opened at Europe PMC (PMC8481279). No preregistration is mentioned in the text I read.

## Key findings
- In 16 of 20 groups the alternative took over completely. In 15 of those the switch was explosive.
- Three groups showed a long delay before a rapid switch. Some groups never switched, including one shown with a 25% bot minority.
- 99 of 148 players (67%) almost never switched. A minority of "explorers" tried the alternative early.
- Choosing a strategy in the previous round raised the chance of choosing it again by 36%. A trend in the rest of the group raised the chance of following it by 31%.
- The breakdown of outcomes by bot share is in the supplement, which I did not open.
- In the fitted model, diffusion is assured above a 25% committed share, and can still happen below it if enough people are trend-sensitive.

## Replication and critique
No retraction in OpenAlex. No replication or critique found. The human sample is small: 20 groups, with humans numbering 8 to 10 per group. The committed players were bots, not people. The paper was built to fit a model, not to estimate a threshold, so it gives no tipping rate per share on the pages I read. It is from a lab unrelated to [[centola-2018-tipping-points]], used real money and a different game, and still saw committed minorities of 17% to 33% flip most groups. [[mlakar-2026-consistent-minorities-tipping]] comes from the same group and should share its independence group. Compare [[andreoni-2021-social-tipping]], where costly deviation blocked change.

## What it changes in the map
It is the first independent human experiment in which committed minorities overturn an established convention. It supports "a committed minority well under half can flip a convention" and shows that the flip is not guaranteed at 25%.

## Cards that depend on it
Committed minorities and tipping. Threshold models. Diffusion curves and take-off.
