---
id: becker-2019-wisdom-partisan-crowds
type: source-note
title: "The wisdom of partisan crowds"
authors: ["Becker, Joshua", "Porter, Ethan", "Centola, Damon"]
year: 2019
venue: "Proceedings of the National Academy of Sciences, 116(22), 10717-10722"
doi_or_url: 10.1073/pnas.1817195116
verified: true
verified_via: https://pmc.ncbi.nlm.nih.gov/articles/PMC6561169/
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: large-preregistered
independence_group: centola-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref and OpenAlex re-fetched: metadata match; no retraction flag."
    - "Full text read at PubMed Central (PMC6561169): preregistered design stated for experiment 1 (no registry named), 1,120 subjects, 24 networks and 8 control groups of 35, four neighbours, 35% and 31% falls in error of the mean, 33% and 7% individual error, 4% non-significant rise in the experiment 2 control, same-direction bias, and experiment 2 described as a replication."
    - "evidence_type large-preregistered confirmed, with the limit that the lab is the same as Becker 2017 (independence_group centola-lab)."
---
## Thesis
Exchanging estimates makes groups more accurate even on politically charged facts and even when everyone in the network votes the same way. Echo chambers of estimates did not amplify bias here.

## Method
Two web experiments with a preregistered design, using US participants from Amazon Mechanical Turk. Each trial had 35 people, all Republicans or all Democrats. They answered four factual questions chosen to draw partisan bias, such as the unemployment rate at the end of the Obama administration. Round 1 was an independent answer. In the social condition each person then saw the average answer of four network neighbours, twice, and could revise. Networks were random and evenly connected. Controls answered three times with no social information. Pay depended on final accuracy. Experiment 1 had 12 networks and 4 control groups per party, 1,120 people in total. Experiment 2 repeated the whole design with questions tied to hot policy topics and stronger partisan cues. Full text opened at PubMed Central; record cross-checked at https://api.crossref.org/works/10.1073/pnas.1817195116.

## Key findings
- Experiment 1: the error of the group mean fell from round 1 to round 3 in every one of the 24 networks, by 35% on average.
- Individual error fell 33% in networks and 7% in control groups.
- Experiment 2: the error of the mean fell 31% in networks. Control error rose 4%, a change that was not significant. The conditions differed.
- Spread of answers shrank in networks, and the gap between the two parties' beliefs did not widen.

## Replication and critique
No retraction in OpenAlex or Crossref. Experiment 2 is the authors' own replication of Experiment 1. No outside replication of this exact design was found. It comes from the same lab as [[becker-2017-network-dynamics-wisdom]], so the two share an independence group. The authors note that both parties erred in the same direction on these questions, so the test is of shared numeric bias, not of opposed errors. Influence was the anonymous average of four peers; no talk, no identities, no central voice. A pooled reanalysis, [[almaatouq-2022-initial-estimates]], finds that the benefit of evenly spread influence depends on how first estimates are distributed. Compare [[lorenz-2011-social-influence-wisdom]], which reported no accuracy gain.

## What it changes in the map
This is preregistered, internally replicated evidence that numeric exchange after an independent first answer lowers crowd error in evenly connected networks. It contradicts "accurate only when independent" and narrows the harm of influence to other structures.

## Cards that depend on it
Wisdom of crowds. Network structure of influence. Polarization and factual beliefs.
