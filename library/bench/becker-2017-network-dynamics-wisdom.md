---
id: becker-2017-network-dynamics-wisdom
type: source-note
title: "Network dynamics of social influence in the wisdom of crowds"
authors: ["Becker, Joshua", "Brackbill, Devon", "Centola, Damon"]
year: 2017
venue: "Proceedings of the National Academy of Sciences, 114(26), E5070-E5076"
doi_or_url: 10.1073/pnas.1615978114
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.1615978114
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: centola-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "wording moved further from the abstract: first key finding"
    - "wording moved further from the abstract: third key finding"
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0085 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1287/mnsc.2021.4127 (200): Becker, Guilbeault and Smith, abstract read.'
  changed:
  - 'Replication and critique: sentences added for the Becker 2021 reanalysis (yes/no votes can worsen while the mean estimate improves), marked as same-lab.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; wording_check offline: 0 prose hits, 0 quote-rule hits. New sentences checked against the abstract of doi 10.1287/mnsc.2021.4127 re-fetched at OpenAlex today (influence grows the majority vote share; initially inaccurate groups become more inaccurate; the vote can worsen while the mean estimate improves) and against the note becker-2021-crowd-classification (three reanalysed sets: Lorenz 2011, Gurcay 2015 and this paper; thresholds set after the fact; split rests on the reanalysis). Becker is first author of both.", verdict: pass}
---
## Thesis
Social influence does not always damage crowd accuracy. In networks where everyone has equal influence, exchanging estimates makes the group more accurate even as opinions converge. Damage comes from centralised networks.

## Method
Theoretical model plus online experiment. Participants made numeric estimates, saw the estimates of their network neighbours and revised. Networks were either decentralised, with equal connectivity, or centralised around highly connected individuals. Record and abstract opened via OpenAlex. Participant numbers are not in the abstract and are not verified here.

## Key findings
- In decentralised networks, the group's estimate improved after people exchanged estimates.
- This happened while individual beliefs grew more similar, so loss of diversity did not by itself reduce accuracy.
- In centralised networks, where a few well-connected people dominate, the group's error tended to grow.
- The authors present the result as contradicting the reading of [[lorenz-2011-social-influence-wisdom]].

## Replication and critique
No retraction (OpenAlex). This is the main qualifying source for the claim, and it comes from one lab. Support from other teams: [[jayles-2017-social-information]] finds social information improves collective accuracy in experiments in France and Japan, and [[navajas-2018-debates]] finds small-group deliberation beats the independent crowd. On the other side, [[frey-2021-sequential-wisdom]] shows that sequential public voting lets early errors cascade. The debate started with [[farrell-2011-social-influence-letter]]. A later paper by the same first author, [[becker-2021-crowd-classification]], reanalysed these data with two other sets and marks a limit. When the numeric answers are turned into yes/no votes, exchange tends to enlarge whichever side led at the start, so a group that begins wrong becomes more wrong, even where its mean estimate improves. Same lab, not independent; per that note the split rests on the reanalysis alone, with vote thresholds set after the fact. The findings fit one rule: influence helps when it is spread evenly and follows an independent first judgment; it hurts when a few voices or early movers dominate.

## What it changes in the map
Changes the claim from "independence is required" to "the structure of influence decides". Centralisation and ordering matter more than whether people talk at all.

## Cards that depend on it
Wisdom of crowds. Network centralisation. Social influence and accuracy. Design of forecasting groups.
