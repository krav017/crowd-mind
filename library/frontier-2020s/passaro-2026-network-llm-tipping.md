---
id: passaro-2026-network-llm-tipping
type: source-note
title: "Network topology shapes consensus and vulnerability in LLM populations"
authors: ["Passaro, Roberto", "Flint, Ariel", "Pastor-Satorras, Romualdo", "Baronchelli, Andrea", "Aiello, Luca Maria"]
year: 2026
venue: "arXiv preprint 2610.31165 (physics.soc-ph)"
doi_or_url: 10.48550/arXiv.2610.31165
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2610.31165
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: baronchelli-naming-game
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-14
---
## Thesis
Who interacts with whom changes how populations of LLM-driven agents reach a convention and how easily a committed minority overturns it. On networks, committed agents placed on hubs tip the population with far fewer members than committed agents placed at random or on poorly connected nodes. Estimates from fully mixed populations can therefore overstate how robust a machine convention is.

## Method
A simulation study of the two-name naming game. Agents do not query live models. Each agent follows a choice rule, conditioned on its memory of recent rounds, that an earlier paper by the same group extracted from four models: Llama 3.1 70B Instruct, GPT-4o, QwQ-32B and Phi-4 (arXiv PDF v1, section 2.1, p. 3). That earlier paper, Flint and colleagues 2026 in PNAS, is cited there and was not opened. Populations of 1,000 to 100,000 agents were placed on a fully connected network, a random regular network and two heterogeneous networks. The authors measured time to consensus and the smallest committed share that flipped a name the population already shared, with committed agents placed on hubs, at random or on low-degree nodes (abstract; section 3.2). Memory was fixed at 5 rounds and the pool at 2 names (p. 13). Eleven word pairs came from a stereotype benchmark (p. 3).

Records opened 2026-12-14: arXiv API (verified_via), OpenAlex (https://api.openalex.org/works/doi:10.48550/arxiv.2610.31165: 2026, not retracted) and the arXiv PDF v1 (https://arxiv.org/pdf/2610.31165v1).

## Key findings
- The sparsest networks slowed consensus by up to about twelve times. In some cases they restored consensus that failed in a fully mixed population (abstract).
- Critical shares followed the order hubs, then random placement, then low-degree nodes, across models and conditions (abstract; section 3.2.1, p. 10).
- On the most heterogeneous network the median critical shares were 3% (hubs), 16% (random) and 35% (low-degree nodes). Putting the committed block on hubs cut the number required to about a sixth of what random placement took (abstract).
- For most models, networked populations tipped more easily than fully mixed ones (abstract). Medians by model and network under random placement are in Table 4 (p. 11).
- In 15 conditions, all with one model, the starting convention collapsed with no committed agents; in 7 conditions it flipped only when every agent was committed (p. 11).

## Replication and critique
- Not independent of [[ashery-2025-llm-conventions]]: Flint (the same person as Ashery, Ariel Flint), Aiello and Baronchelli are on both. Same independence group.
- Results depend on the model; the Llama policy departed from the main pattern on several measures, and the authors say more models are needed (p. 13).
- The agents are extracted choice rules, not live models. The authors say the extracted rules were validated against direct model runs in the earlier paper (p. 3); that validation was not read here.
- The text does not address the data-leakage critique in [[barrie-2025-llm-data-leakage]] (searched the arXiv PDF v1 text for "leak", "contamin", "memori" and "Barrie", 2026-12-14). If the extracted rules encode recalled game knowledge, the network effects describe that encoded behaviour.
- A preprint; no peer-reviewed version and no retraction in the records opened. No independent re-run found (searched 2026-12-14: OpenAlex record, 1 citing work).
- The placement result matches earlier theory on the classic naming game, which the authors cite (p. 13).

## What it changes in the map
It gives the first measured, position-dependent critical shares for machine populations, with a wide spread from 3% to 35% on one network. For detection and defence, it points to central positions as where a small coordinated block of agents does most damage. It is machine-only, single-group and simulation-based, so it stays at hypothesis level and says nothing directly about people.

## Cards that depend on it
[[committed-minorities]] (machine evidence line). [[synthetic-consensus]] (detection).
