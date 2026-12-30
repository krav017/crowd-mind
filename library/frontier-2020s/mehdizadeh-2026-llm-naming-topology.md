---
id: mehdizadeh-2026-llm-naming-topology
type: source-note
title: "Exploring the Topology and Memory of Consensus: How LLM Agents Agree, Fragment, or Settle When Forming Conventions"
authors: ["Mehdizadeh, Aliakbar", "Hilbert, Martin"]
year: 2026
venue: "arXiv preprint 2606.04197 (version 2, cs.MA); submitted to the Journal of Artificial Societies and Social Simulation"
doi_or_url: 10.48550/arXiv.2606.04197
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2606.04197
verified_on: 2026-12-30
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: minor
  date: 2026-12-14
  scope: "first sign-off of a new note written for the gate 5 red-team round 2 fix of ashery-2025-llm-conventions"
  checked:
    - "arXiv API (verified_via) re-opened: title, Mehdizadeh and Hilbert, v1 2026-06-02, cs.MA primary, comment 'Submitted to the Journal of Artificial Societies and Social Simulation (JASSS)', no journal_ref. OpenAlex W7163547849: 2026, is_retracted false."
    - "arXiv PDF v1 (22 pages) checked: eight Mason-Watts 16-node topologies, memory M in {2, 5, 10}, 18 runs per cell giving 432 (section 2.1); Gemini 2.0 Flash, decoding settings at default (section 2.2); 240 sampled decisions, Claude Haiku 4.5 95.4% (229/240) and GPT-4o-mini 94.2% (226/240), chance 10% (section 3.6 and appendix); introduction cites Ashery et al. as well-mixed early evidence. All four Key findings match the abstract."
    - "Absence claim carries its search; the PDF text has no 'leak', 'contamin', 'memoriz' or 'Barrie'."
    - "evidence_type primary-study is right; independence_group empty is right (no author shared with the Baronchelli group)."
    - "7-word scan against abstract and full text: no shared run outside the title and venue name. No quotes."
    - "No retraction, correction or critique found."
  fixes:
    - "Replication and critique: added the page locator (Passaro p. 2) for the 'only earlier networked study' statement."
    - "Method: memory depth is counted in each agent's own past interactions, not in global rounds (one round is one edge interaction); wording corrected (section 2.1)."
redteam_fix_r2: {date: 2026-12-30, changed: "brought in line with arXiv version 2 (18 December 2026), read in full where cited: settling, agreement and diversity figures; clustering benefit small once betweenness is controlled; learning rules as benchmarks of fit; three further models; agreement check on 210 decisions with the inertia caveat; leakage search repeated on version 2"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "arXiv v2 PDF (27 pages) opened and every paragraph cited in the note read: 419, 615, 926 and 190 rounds; 97% and at most 24%; r = -0.72 and +0.16; 10 and 15 runs per cell; 94.8%, 93.3%, 95.4% and 94.2%; 210, 240 and 574; 97.1%; chance 11.1%; learning rules as benchmarks only. Word search on v2 repeated, 0 hits. v1 PDF: no complete runs with other models. The edit to the review record of 2026-12-14 rewords one clause; no fact or verdict changed", verdict: pass}
---
## Thesis
How much an LLM agent remembers and how agents are connected interact when a group forms a convention. In the main runs, longer memory made centralised networks settle sooner and decentralised ones later. Settling is not agreement: most of those centralised runs ended with several names still in use, whatever the memory.

## Method
A networked naming game with live model agents, run by a group unrelated to [[ashery-2025-llm-conventions]]. This note follows version 2 of the preprint, dated 18 December 2026; numbers in brackets are its paragraph numbers.

- **Main runs.** 432 runs on eight fixed network shapes of 16 agents each, four decentralised and four centralised. Memory covers each agent's last 2, 5 or 10 interactions. 18 runs per combination, 1,601 rounds each, nine letters to choose from (2.3 to 2.9). The model was Gemini 2.0 Flash, decoding settings at default (2.13).
- **Unit of test.** Comparisons between network types rest on eight units, the networks; single runs do not count as units. The authors say these tests have low power (2.26).
- **Other models.** GPT-4o-mini and Gemini 2.5 Flash-Lite (10 runs per combination) and Claude Haiku 5.5 (15 runs per combination, memory 2 and 10 only), each on one decentralised and one centralised network. For Haiku the hypothesis, the test and the rule for a verdict were set before the runs, and the letters were screened for bias (3.23).
- **Agreement check.** 210 sampled decisions from the analysed runs were replayed to two models. Claude Haiku 4.5 made the original choice in 94.8% of cases, GPT-4o-mini in 93.3% (3.24). On all 240 sampled decisions, drawn from the 574 runs launched, the figures are 95.4% and 94.2% (Appendix D). Chance is 11.1%.

Records opened 2026-12-30: arXiv API (verified_via) and the arXiv PDF v2 (https://arxiv.org/pdf/2606.04197v2, 27 pages). OpenAlex was opened on 2026-12-14 (https://api.openalex.org/works/doi:10.48550/arxiv.2606.04197: 2026, not retracted).

## Key findings
- **Settling time.** From memory 2 to memory 10, the mean rose from 419 to 615 rounds in decentralised networks and fell from 926 to 190 in centralised ones. One decentralised network does not follow the pattern (3.17). At memory 2 the centralised networks were the slowest of all. The authors treat the times as lower bounds (3.18).
- **Agreement.** With memory 2, 97% of decentralised runs ended on one name. No memory setting brought more than 24% of centralised runs there (3.16).
- **Diversity.** All eight networks kept more names in use at memory 10 than at memory 2, and centralised networks kept more names than decentralised ones at every memory setting (3.16).
- **Position.** Agents in bridging positions (high betweenness) coordinated less successfully than their peers in every network (3.21). Local clustering helps little once betweenness is held constant. The two are closely tied (r = -0.72), and the clustering slope is significant only at memory 10 (+0.16), and not there either when only the second half of each run counts (3.22).
- **Learning rules.** Fictitious play, which tracks what partners chose, fits the choices better than a rule that tracks the agent's own mean payoff, but the order flips when untried names are given another starting value. The authors use both only as yardsticks of fit and say the comparison does not show how the model learns (2.19, 3.7).
- **Other models.** The interaction of memory and network type came back in all three. Only Claude Haiku 5.5 showed the full reversal of sign. The centralised network did not settle faster with longer memory in GPT-4o-mini, and in Gemini 2.5 Flash-Lite the data leave it open. Agreement also varied by model: with memory 2, all GPT-4o-mini runs ended on one name, in the centralised network too (3.23).

## Replication and critique
- An independent extension, not a direct re-run of [[ashery-2025-llm-conventions]]: different model, 16-agent networks rather than mixed populations, and no committed-minority test. Its introduction cites Ashery and colleagues as early evidence from well-mixed populations.
- It does not address the data-leakage critique in [[barrie-2025-llm-data-leakage]] (searched: the arXiv PDF v2 text for "leak", "contamin", "memoriz" and "Barrie", 2026-12-30, 0 hits). The agreement check says little on this point. A rule that just sticks with an agent's previous letter gets 97.1% of these decisions right, so the authors read the check mainly as a sign of shared inertia (3.24). It does not separate local coordination from recalled game knowledge.
- Small networks, and one model on all eight of them; the three others ran on two networks only. What shape the effect takes may differ by model (4.10). Path length, clustering and modularity rise and fall together in this set of networks, which leaves open which of them matters (4.10). A preprint under review; no retraction in the records opened.
- Version 1 (June 2026) had no runs with other models and gave more weight to local clustering and to fictitious play.
- [[passaro-2026-network-llm-tipping]] cites it as the only earlier networked LLM naming-game study it knew of (Passaro arXiv PDF v1, p. 2).

## What it changes in the map
It is the first note in the library from an independent group that ran LLM agents in a naming game. It shows that full agreement is not guaranteed: network shape can leave a machine population split. That narrows any reading of [[ashery-2025-llm-conventions]] as "LLM populations always converge" to well-mixed settings.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[synthetic-consensus]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[frontier-generative-ai-and-synthetic-crowds]]`; other notes: `[[ashery-2025-llm-conventions]]`.

[[committed-minorities]] (machine evidence line, as context). [[synthetic-consensus]].
