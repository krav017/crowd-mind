---
id: barrie-2025-llm-data-leakage
type: source-note
title: "Emergent LLM behaviors are observationally equivalent to data leakage"
authors: ["Barrie, Christopher", "Törnberg, Petter"]
year: 2025
venue: "arXiv preprint 2505.23796 (cs.CL)"
doi_or_url: 10.48550/arXiv.2505.23796
verified: true
verified_via: https://export.arxiv.org/api/query?id_list=2505.23796
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: critique
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: minor
  date: 2026-12-14
  scope: "first sign-off of a new note written for the gate 5 red-team round 2 fix of ashery-2025-llm-conventions"
  checked:
    - "arXiv API (verified_via) re-opened: title, Barrie and Törnberg, v1 2025-05-26, cs.CL primary, no journal_ref. OpenAlex W4414855135: 2025, is_retracted false, cited_by_count 23."
    - "arXiv PDF v1 (8 pages) checked at each locator: 14 models in footnote 2 (p. 3); prompt and ten queries per model (pp. 3 to 4); worked gpt-4.1 example and 'not explicitly a naming game' (pp. 4 to 5); GPT-4.1 annotation with manual checks of every snippet (p. 5); Figure 1 (p. 6); defence judged insufficient (p. 3); obfuscation doubted, novel game, sparse autoencoders and perplexity as open options (pp. 5 to 6); extension to all generative ABMs (p. 5)."
    - "Absence claims carry searches; re-run: no reply by the original authors in the 22 citing works returned, and no leakage terms in the Passaro PDF v1 text."
    - "Larooij and Törnberg 2025 and Quadri 2026 records opened on OpenAlex; descriptions match."
    - "evidence_type critique is right; independence_group empty is right (different authors from the Baronchelli group)."
    - "7-word scan against the abstract and full text: no shared run outside the title. One two-word quote, from the title."
    - "No retraction, correction or published critique of this reply found."
  fixes:
    - "Key findings: 'memory rule' corrected to the inventory-pruning rule the reply describes (pp. 1 to 2); the agents' 5-round memory is a different thing."
    - "Citing-works count corrected: cited_by_count 23, 22 returned by the cites filter."
redteam_r6:
  date: 2026-12-19
  auditor: skeptic
  part: gate 5 red-team round 6, part B
  verdict: minor
  opened:
  - 'arXiv API https://export.arxiv.org/api/query?id_list=2505.23796 (HTTP 200): title, Barrie and Törnberg, version 1 only, 26 May 2025, cs.CL. OpenAlex W4414855135: preprint, is_retracted false, cited_by_count 31.'
  - 'arXiv PDF v1, all 8 pages, no near-empty page: every locator in Method and Key findings checked (footnote 2 p. 3; pp. 3-4; pp. 4-5; p. 5; Figure 1 p. 6; pp. 1-2; p. 3; pp. 5-6). All match.'
  - '30 citing works returned by the OpenAlex cites filter, authors listed: none by Ashery, Aiello or Baronchelli. Crossref record of the original paper (10.1126/sciadv.adu9368): no update or relation. Passaro arXiv PDF v1 (35 pages; three low-text pages read by eye) searched for leak, contamin, memoris, Barrie and training data: none.'
  - No 7-word run shared with the abstract or the PDF text.
  - 'Citing files read: ashery-2025-llm-conventions, passaro-2026 note, frontier-generative-ai-and-synthetic-crowds, hypothesis files and review.md mentions. No false citing sentence, with one wording point reported outside this unit.'
  fixes:
  - verified_via pointed at http://export.arxiv.org, which now answers HTTP 301. Changed to the https address, which returns the record.
  - Reply search re-run and dated 2026-12-19 in Replication and critique.
  advisory:
  - A later audit that cites this reply, PIMMUR (arXiv 2509.18052, abstract at OpenAlex), reports that frontier models named the underlying experiment in 65.2% of cases. No note; a librarian request.
  - library/frontier-2020s/ashery-2025-llm-conventions.md line 67 calls this 'a published reply'; it is a preprint with no journal version.
---
## Thesis
A direct reply to [[ashery-2025-llm-conventions]]. The authors argue that the naming-game conventions reported there are better explained by data leakage than by emergence. The models have met coordination games in their training data, recognise the set-up, and know how such games end. Their in-game behaviour therefore cannot be told apart from recall of that knowledge.

## Method
The authors reused the original paper's payoff description and asked 14 language models, ten times each, three things: which known model the set-up resembled, what to do after a match, and how play would end across the population (arXiv PDF v1, pp. 3 to 4; model list in footnote 2, p. 3). A second model, GPT-4.1, coded each answer on those three points, and the authors checked every coding by hand against a quoted snippet (p. 5). They also read the original simulation code (p. 2). No new naming-game runs.

Records opened 2026-12-14: arXiv API (verified_via), OpenAlex (https://api.openalex.org/works/doi:10.48550/arxiv.2505.23796: two authors, 2025, not retracted, 23 citing works) and the arXiv PDF v1 (https://arxiv.org/pdf/2505.23796v1). The record lists no journal version.

## Key findings
- Most of the 14 models named the set-up a coordination game and said the best move after a match is to repeat it. Fewer predicted global convergence, but many did (p. 5; Figure 1, p. 6).
- In the worked example the model did not call it a naming game; it recognised the general structure of a repeated coordination game (p. 5).
- The authors argue that an inventory-pruning rule in the simulation code, which narrows an agent's word list to the last matched name, makes repeating that name likely by construction, so that part of the convergence is mechanical (pp. 1 to 2).
- They judge the original authors' defence, that no winning strategy is fixed in advance, insufficient (p. 3).
- They doubt that hiding the game, for example with unusual tokens, would stop recognition. They suggest a truly novel game, sparse-autoencoder probes or perplexity tests as possible checks, and say none is settled (pp. 5 to 6).
- They extend the point to all generative agent-based models that try to reproduce known results about human systems.

## Replication and critique
- No retraction (OpenAlex, 2026-12-14). A preprint; no peer-reviewed version found in the OpenAlex record.
- Main limit: the test asks the models a separate question outside the game. It shows the relevant knowledge is available. It does not show that this knowledge drives the choices made inside the game. The authors' own word is "observationally equivalent", a claim of non-identification, not proof of recall.
- The critique addresses convergence. It does not test the collective-bias or committed-minority results of the original paper separately.
- No reply from the original authors was found (searched 2026-12-14: OpenAlex works citing W4414855135, cited_by_count 23 with 22 returned by the cites filter; OpenAlex search "Baronchelli Aiello Flint naming game memorization reply", 2025 to 2026; re-run 2026-12-19: cited_by_count 31, 30 returned by the cites filter, none with Ashery, Aiello or Baronchelli among its authors; arXiv still lists version 1 only). The same group's later network study, [[passaro-2026-network-llm-tipping]], does not mention leakage, contamination or memorisation (searched its arXiv PDF v1 text).
- A Zenodo deposit, Quadri 2026 (doi 10.5281/zenodo.22111945; abstract read at OpenAlex; no note), describes contamination probes aimed at this critique. Not peer reviewed; results not read.
- One author, Tornberg, also co-wrote a review arguing that validation is the central problem for LLM social simulation (Larooij and Tornberg 2025, Artificial Intelligence Review, doi 10.1007/s10462-025-11412-6; title seen in the OpenAlex citing list only; no note).

## What it changes in the map
Every claim that LLM populations form conventions "spontaneously" or "emergently" must carry this caveat. The observed convergence stands as behaviour of those models under that prompt. Its cause, local coordination or recalled knowledge, is not identified. This lowers the weight of machine-population results as evidence about human convention dynamics. It does not touch the human experiments.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[committed-minorities]]`, `[[synthetic-consensus]]`; claims: `[[committed-minorities-flip-conventions]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-model-ensembles-share-errors]]`, `[[review]]`; other notes: `[[ashery-2025-llm-conventions]]`, `[[mehdizadeh-2026-llm-naming-topology]]`, `[[passaro-2026-network-llm-tipping]]`.

[[committed-minorities]] (machine evidence line). [[synthetic-consensus]]. Any frontier note that cites [[ashery-2025-llm-conventions]].
