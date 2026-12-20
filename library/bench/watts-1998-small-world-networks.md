---
id: watts-1998-small-world-networks
type: source-note
title: "Collective dynamics of 'small-world' networks"
authors: ["Watts, Duncan J.", "Strogatz, Steven H."]
year: 1998
venue: "Nature, 393(6684), 440-442"
doi_or_url: 10.1038/30918
verified: true
verified_via: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=9623998&rettype=abstract&retmode=text
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: theory
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched by the skeptic at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=9623998&rettype=abstract&retmode=text; title, authors, year, venue, pages and every number compared with the opened abstract; no retraction flag; wording is not close to the abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
Real networks are neither regular grids nor random graphs. A network can keep tight local clusters and still have short paths between any two nodes. A few random long-range links are enough.

## Method
Model plus three empirical checks. The authors start from a regular lattice and rewire links at random, step by step, to move between order and randomness. They track two measures: clustering (how often a node's neighbours are linked to each other) and characteristic path length. They then measure three real networks: the film-actor collaboration graph, the western United States power grid, and the nervous system of the worm C. elegans. PubMed record and abstract opened. The abstract gives no numeric values, so none are recorded.

## Key findings
- A middle zone exists with lattice-like clustering and random-graph-like path lengths.
- All three real networks fall in this zone.
- Dynamics on such networks are faster: signals travel quicker and synchrony is easier.
- Infectious disease spreads more easily on a small-world network than on a regular lattice.

## Replication and critique
No retraction flag on OpenAlex. PubMed lists a 2018 Nature commentary on the paper. The key limit for crowd work: the speed-up from long links is shown for simple, one-contact spread. [[centola-2007-complex-contagions]] argues that behaviours needing several sources can be slowed by the same rewiring, and [[eckles-2024-long-ties]] disputes that in turn. The model also has an even degree distribution, so it has no hubs; compare [[barabasi-1999-emergence-scaling]].

## What it changes in the map
It supplies the two core measures, clustering and path length, and the reason a local rumour or infection can go global fast.

## Cards that depend on it
Clustering and weak ties. Small-world networks. Simple versus complex contagion.
