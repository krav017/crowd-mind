---
id: schroeder-2026-ai-swarms
type: source-note
title: "How malicious AI swarms can threaten democracy"
authors: ["Schroeder, Daniel Thilo", "Cha, Meeyoung", "Baronchelli, Andrea", "Bostrom, Nick", "Christakis, Nicholas A.", "Garcia, David", "Goldenberg, Amit", "Kyrychenko, Yara", "Leyton-Brown, Kevin", "Lutz, Nina", "Marcus, Gary", "Menczer, Filippo", "Pennycook, Gordon", "Rand, David G.", "Ressa, Maria", "Schweitzer, Frank", "Song, Dawn", "Summerfield, Christopher", "Tang, Audrey", "Van Bavel, Jay J.", "van der Linden, Sander", "Kunst, Jonas R."]
year: 2026
venue: "Science, 391(6783), 354-357"
doi_or_url: 10.1126/science.adz1697
verified: true
verified_via: https://api.crossref.org/works/10.1126/science.adz1697
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: G
evidence_type: theory
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Diff against 81371a7. Crossref and OpenAlex records opened (Science 391(6783), 354-357, 22 authors, no update, not retracted); arXiv abstracts of 2506.06299, 2610.11930 and 2612.12012 opened. The two carried-in studies compared with their held notes and their opened abstracts: go-2026 (1,000 adults; +0.27, +0.29 and +0.02; p = .781; d = +0.17, p = .028; variance down 11.9%) and costello-2026 (arXiv preprint). The line that platform-scale impact is untested was tried with a library grep and three OpenAlex searches; no field test of AI swarms found. Dependents line matches grep.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "The line on untested crowd-scale impact is narrowed to field tests at platform scale, with its search; the one held laboratory test of a coordinated campaign and a held preprint on one-to-one persuasion toward a conspiracy theory are carried in from their notes, with figures and limits; dependents line regenerated."}
---
## Thesis
Language models joined to autonomous agents make a new kind of influence operation possible: many coordinated AI agents that pose as people, adapt to their audience and work together. The authors argue these swarms can fake consensus inside communities and so damage democratic opinion formation.

## Method
A policy forum article by 22 authors, published in Science on 22 January 2026. The arXiv version (2506.06299, first posted 18 May 2025, v4 open at https://arxiv.org/abs/2506.06299) is the author copy. It is a threat analysis plus policy proposals built on prior studies. It reports no new experiment and no measured swarm attack.

## Key findings
From the arXiv abstract opened via the arXiv API:
- More propaganda no longer means worse propaganda. Machine-written false text costs little, and the authors cite ratings in which it seemed more human than text written by people.
- Prompting methods built to sharpen a model's reasoning work just as well for making lies persuasive.
- The new threat is a group of agents that work together without a human operator, join communities and make a view look widely shared.
- The authors trace the harm to product design, business incentives and weak governance. They want practical, binding measures at several points in the system, not voluntary promises.
No effect sizes are given in the abstract.

## Replication and critique
No retraction or correction appears in Crossref or OpenAlex (checked 2026-12-13). The claims are forecasts, not observations. A later arXiv paper led by the same first author (10.48550/arxiv.2610.11930, abstract opened via OpenAlex) states that there is currently no clear evidence of fully autonomous swarms running influence operations at scale. A Delphi study by Kunst, Schroeder and others (10.48550/arxiv.2612.12012, abstract opened via OpenAlex) reports that experts expect swarms to degrade the information environment, and rate swayed elections as the most severe but least likely threat. Both follow-ups share authors with this paper, so they are not independent checks on it. Evidence that AI persuasion works at the individual level comes from studies such as [[costello-2024-ai-conspiracy-dialogues]]. A preprint from the same lab, [[costello-2026-llm-bunking-conspiracies]], shows that the same one-to-one persuasion also works for a conspiracy theory when the model is told to argue for it.

Impact at platform scale has not been tested in the field (searched: library grep for swarm, coordinated and multi-agent, 2026-12-26). The library holds one laboratory test of a coordinated campaign, [[go-2026-coordinated-llm-comments]], an online experiment in which 1,000 adults in the United States read news articles with comment threads. A coordinated multi-agent campaign moved the average reader no more than the same number of independent AI comments (+0.27 against +0.29 on a 7-point agreement scale, p = .781); both moved readers more than human comments did (+0.02). Among readers who started opposed, the coordinated campaign did better than independent AI comments (d = +0.17, p = .028). It was the only condition that narrowed the spread of opinion (variance down 11.9%). Its authors present it as early evidence for the risk set out here. Limits from that note: one study, one exposure session, an imitation interface, no preregistration found, and it measured agreement, not what readers thought the majority believed.

## What it changes in the map
It names the main post-2020 threat to social proof: consensus cues can be synthesized at scale. Any card that treats visible agreement as a signal of real agreement must now add an authenticity check. In this repository the tactic is described only for detection and defense.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[synthetic-consensus]]`; claims: `[[troll-farms-shift-opinion]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; other notes: `[[costello-2024-ai-conspiracy-dialogues]]`, `[[costello-2026-llm-bunking-conspiracies]]`, `[[go-2026-coordinated-llm-comments]]`, `[[simon-2023-misinformation-reloaded]]`.
