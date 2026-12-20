---
id: wan-2025-reach-reinforcement
type: source-note
title: "Diffusion of complex contagions is shaped by a trade-off between reach and reinforcement"
authors: ["Wan, Allison", "Riedl, Christoph", "Lazer, David"]
year: 2025
venue: "Proceedings of the National Academy of Sciences, 122(28), e2422892122"
doi_or_url: 10.1073/pnas.2422892122
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.2422892122
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: theory
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref and OpenAlex re-fetched: metadata match; no retraction flag. The 5% margin in 22% of parameter space is in the abstract."
    - "Full text opened at Europe PMC (PMC12280932): limits paragraph matches the note."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'fix-theorist-1-handoffs (Cards line)'
  opened: []
  changed:
  - 'Cards that depend on it: the files that cite the note now are named (checked by grep on 2026-12-20). No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Cards line confirmed by grep today: three cards and the claim complex-contagion cite the note.", verdict: pass}
---
## Thesis
Random ties give reach. Clustered ties give reinforcement. When adoption is probabilistic, reach usually wins, so reinforced behaviours often spread as far or farther on random networks.

## Method
A diffusion model with two tunable parts: a base chance of adopting and a boost from social reinforcement. The authors map, by simulation and by analysis, where clustered networks beat random ones, where the reverse holds and where they tie. Lattices and small-world style networks were covered. No human data. Record and abstract opened via OpenAlex; full text opened at Europe PMC (PMC12280932). Author names, volume and article number cross-checked at https://api.crossref.org/works/10.1073/pnas.2422892122.

## Key findings
- In most of the parameter space, random networks spread behaviour as far or farther than clustered ones, even when reinforcement raises adoption.
- Under the most favourable conditions for clustering, just 22% of the parameter space had clustered networks beating random ones by a 5% margin.
- Clustering helps less when adopters stay influential longer, when people have more neighbours, or when more adopting neighbours are needed before reinforcement starts.
- Clustering mainly helps when adoption is close to deterministic, which the authors call unrepresentative of real social influence.

## Replication and critique
No retraction in OpenAlex. Published July 2025; no critique found. It is a model, so it shows what follows from assumptions, not what people do. The authors list limits: networks with uniform degree, mostly identical agents, no empirical networks. It extends the argument of [[eckles-2024-long-ties]] and directly challenges the network half of [[centola-2007-complex-contagions]] and the reading of [[centola-2010-online-network-experiment]] as a general rule.

## What it changes in the map
Two independent modelling teams now say the clustered-network advantage is a special case. The reinforcement finding and the clustering claim must be graded apart.

## Cards that depend on it
Complex contagion. Weak ties and long ties. Network structure and diffusion. As of 2026-12-20 the cards [[simple-versus-complex-contagion]], [[small-world-networks]] and [[diffusion-of-innovations]] and the ledger claim [[complex-contagion]] cite it.
