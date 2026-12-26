---
id: eckles-2024-long-ties
type: source-note
title: "Long ties accelerate noisy threshold-based contagions"
authors: ["Eckles, Dean", "Mossel, Elchanan", "Rahimian, M. Amin", "Sen, Subhabrata"]
year: 2024
venue: "Nature Human Behaviour, 8(6), 1057-1064"
doi_or_url: 10.1038/s41562-024-01865-0
verified: true
verified_via: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=38649461
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: theory
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
The result that clustered networks beat random ones for threshold contagions is fragile. If people sometimes adopt below their threshold, even rarely, long ties speed spread again, as they do for diseases.

## Method
Mathematical analysis and simulation. The authors study spread over ring lattices with rewired edges, under a threshold model in which a node below its threshold can still adopt, with small probability. They check the result in simulations on empirical networks and under variations: partial rewiring, reversible adoption and higher-dimensional lattices. No human experiment. Record confirmed in Crossref; abstract read on PubMed (PMID 38649461).

## Key findings
- Letting nodes adopt below threshold with only a small probability is enough for random rewiring to speed up a threshold contagion.
- The conclusion held in simulations on empirical networks.
- It also held with partial but frequent enough rewiring, with adoption that is reversible but rarely reversed, and in high-dimensional lattices.
- The abstract gives no numerical thresholds.

## Replication and critique
No retraction (OpenAlex). This is the strongest theoretical challenge to [[centola-2007-complex-contagions]]. It does not dispute that reinforcement raises adoption. It disputes the network conclusion, which is the second half of the claim. Whether real behaviours, such as the one in [[centola-2010-online-network-experiment]], show enough single-exposure adoption to meet this condition is the key open question. The paper offers no new behavioural data, so it cannot settle that question itself.

## What it changes in the map
The statement "clustered networks spread costly behaviour better" holds only when adoption after one exposure is close to zero. With any meaningful single-exposure adoption, shortcuts help.

## Cards that depend on it
Complex contagion. Noisy thresholds. Weak ties. Network interventions and seeding.
