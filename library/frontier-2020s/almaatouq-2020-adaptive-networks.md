---
id: almaatouq-2020-adaptive-networks
type: source-note
title: "Adaptive social networks promote the wisdom of crowds"
authors: ["Almaatouq, Abdullah", "Noriega-Campero, Alejandro", "Alotaibi, Abdulrahman", "Krafft, P. M.", "Moussaid, Mehdi", "Pentland, Alex"]
year: 2020
venue: "Proceedings of the National Academy of Sciences, 117(21), 11379-11386"
doi_or_url: 10.1073/pnas.1917687117
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.1917687117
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
  checks:
    - "Crossref and OpenAlex re-fetched: metadata match; no retraction flag."
    - "Full text opened at Europe PMC (PMC7260971): 719 and 702 participants, groups of 12, three neighbours, 20 rounds, change at round 11, and 17%, 18%, 36% and 40% error reductions all found."
---
## Thesis
Crowds get wiser when people can choose whom to listen to and can see who has been right. The network rewires toward accurate members, and accurate members hold their ground.

## Method
Two web experiments and a simulation. Participants from Amazon Mechanical Turk (719 in experiment 1, 702 in experiment 2) worked in groups of 12 on 20 rounds of estimating the correlation in a scatter plot, with pay tied to accuracy. Each round began with an independent guess. Experiment 1 compared working alone, a fixed network with three neighbours each, and a dynamic network in which people could pick up to three others to follow. Experiment 2 kept the dynamic network and varied performance feedback: none, own only, or everyone's. Signal quality was reshuffled at round 11. Record and abstract opened via OpenAlex; full text opened at Europe PMC (PMC7260971).

## Key findings
- Compared with fixed networks, dynamic networks had on average 17% lower individual error and 18% lower group error.
- In the rounds after the network had adapted, the reductions were 36% for individuals and 40% for groups.
- With rewiring and feedback, collective estimates beat the group's best member.
- Two mechanisms: ties shifted toward high performers, and accurate people resisted influence more.

## Replication and critique
No retraction in OpenAlex. Experiment 2 extends experiment 1 within the paper; no outside replication found. The task is one stylized estimate with fast, exact feedback, which most real crowds lack. The finding concerns earned, shifting centrality. It therefore complicates the plain "central voices hurt" reading of [[becker-2017-network-dynamics-wisdom]]: concentration on people who have proved accurate helped. See [[almaatouq-2022-initial-estimates]] for the same group's pooled analysis.

## What it changes in the map
Influence that follows proven accuracy improves the crowd. The harmful kind is influence that follows order, status or loudness.

## Cards that depend on it
Wisdom of crowds. Network structure of influence. Feedback and forecaster selection.
