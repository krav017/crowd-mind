---
id: ashery-2025-llm-conventions
type: source-note
title: "Emergent social conventions and collective bias in LLM populations"
authors: ["Ashery, Ariel Flint", "Aiello, Luca Maria", "Baronchelli, Andrea"]
year: 2025
venue: "Science Advances, 11(20), eadu9368"
doi_or_url: 10.1126/sciadv.adu9368
verified: true
verified_via: https://api.crossref.org/works/10.1126/sciadv.adu9368
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: baronchelli-naming-game
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: minor
  date: 2026-12-14
  scope: "re-sign after the librarian fix of the gate 5 red-team round 2 fail"
  checked:
    - "Crossref and OpenAlex re-opened: title, three authors, Science Advances 11(20) eadu9368, 2025-05-16, no update-to, is_retracted false. Europe PMC full text PMC12077490 re-opened: is-retracted no."
    - "Full text checked at each stated place: N = 24, W = 10, H = 5 default (Results opening); four models; 40/40/27/20 runs (Fig. 2 caption); W = 2, N = 24 (48 for Llama-3-70B-Instruct) (Fig. 3 caption); 2% and 67%, 'no longer a minority', Llama-3.1 spontaneous switch, stronger name needs a larger block (Tipping points and critical mass, paragraph after Fig. 3); robustness to prompt, labels and non-fine-tuned models (Results). Passaro 2026 p. 2 independently restates the 2% to 67% range."
    - "Barrie and Tornberg arXiv PDF v1 checked: 14 models (footnote 2, p. 3), ten queries each (p. 4), GPT-4.1 coding with hand checks (p. 5), Figure 1 (p. 6), defence judged insufficient (p. 3). Passaro PDF v1 and Mehdizadeh PDF v1 checked for every figure cited here; neither mentions leakage, contamination, memorisation or Barrie."
    - "Absence claim (reply by the original authors) re-run: OpenAlex cites filter on W4414855135 (22 works) and the stated OpenAlex search; no reply by Flint, Aiello or Baronchelli."
    - "7-word scan against the abstract, the Europe PMC full text and the three arXiv texts: only shared runs are model-name lists. One quote limit respected."
    - "independence_group baronchelli-naming-game matches passaro-2026-network-llm-tipping."
  fixes:
    - "Key findings bullet 2 narrowed to the full text: no single-agent lean in the two-name test for all four models (Fig. 2B), mixed with ten names (Llama-3 and Llama-3.1 agents did lean)."
    - "Barrie critique bullet: 'memory rule' corrected to the inventory-pruning rule Barrie and Tornberg describe (pp. 1 to 2)."
    - "Reply-search count corrected: cited_by_count 23, 22 works returned by the cites filter."
    - "What it changes in the map: 'has not been answered in print' narrowed to 'no published reply from the original authors', since the Quadri 2026 Zenodo deposit is an (unreviewed) attempted answer."
  history:
    - verdict: pass
      date: 2026-12-13
      fixes:
        - "record re-fetched at https://api.crossref.org/works/10.1126/sciadv.adu9368 and https://api.openalex.org/works/doi:10.1126/sciadv.adu9368; metadata and findings match the opened abstract; first author 'Ashery, Ariel Flint' per Crossref; no retraction flag"
        - "three Key findings bullets tracked the abstract sentence by sentence and were reworded"
        - "search for an independent re-run or critique (OpenAlex) found none; the note already says so"
redteam_round2:
  date: 2026-12-14
  verdict: fail
  auditor: skeptic
  resolved: "2026-12-14, skeptic: all three reasons resolved by the librarian fix. (1) Barrie and Tornberg 2025 recorded with its own note, its limits stated, and the Thesis and map section qualified. (2) The 'no independent re-run' sentence is gone; Mehdizadeh and Hilbert 2026 (independent) and Passaro 2026 (same group) recorded with notes, and the one remaining absence claim carries its search. (3) The critical-mass sentence is gone; the 2% to 67% range was confirmed in the Europe PMC full text at the stated section. Re-signed with three minor fixes (see review)."
  checked:
    - "Crossref (10.1126/sciadv.adu9368): Ashery, Ariel Flint; Aiello; Baronchelli; Science Advances 11(20) eadu9368, 2025-05-16, no update-to. OpenAlex: is_retracted false, 375 citing works. Bibliographic fields, evidence_type primary-study and the three abstract-based findings match the opened abstract. No 7-word run shared with the abstract."
  reasons:
    - "Missed published critique. Barrie and Tornberg 2025, arXiv 2505.23796 (abstract opened at https://api.openalex.org/works/doi:10.48550/arxiv.2505.23796), is a direct reply to this paper: it argues the conventions are better explained by data leakage, since the models recognise the naming game and recall its outcomes from pre-training, so the behaviour is not shown to be emergent. Replication and critique says no critique or re-run was found, and the Thesis and What it changes in the map read the conventions as emergent without this caveat. Record the critique and qualify the Thesis and map sentences."
    - "Absence claim too wide: 'No independent re-run was found in this search.' Mehdizadeh and Hilbert 2026, arXiv 2606.04197 (abstract opened at OpenAlex), an unrelated group, ran 432 networked naming-game simulations with LLM agents on 16-agent topologies and found fragmented plateaus in centralised networks. The same group's follow-up, Passaro and colleagues 2026, arXiv 2610.31165 (abstract opened; shares Flint, Aiello and Baronchelli), measured critical masses of committed agents by network position (medians 3%, 16% and 35% on the most heterogeneous topology). Record both, the second as same-group."
    - "Thesis overstates: 'The critical-mass pattern seen with people also appears with machines.' The opened abstract says committed adversarial minorities can impose a convention and, as the note itself says, gives no threshold. A critical mass is not shown on an opened page; say that a committed minority could flip the convention."
  requests:
    - "Librarian (not blocking the hypothesis files; blocking this note): rewrite Replication and critique and the Thesis with the three points above; consider short notes for Barrie and Tornberg 2025 and Passaro 2026. After the fix, the frontier/review.md section 6 Suspected bullet that cites this note should be re-checked."
librarian_fix:
  date: 2026-12-14
  changes:
    - "Thesis rewritten: the convergence is reported as observed model behaviour under one prompt, with the Barrie and Tornberg data-leakage reading stated beside the authors' emergence reading. The unsupported 'critical-mass pattern' sentence is removed."
    - "Key findings: abstract findings kept; full-text thresholds added with their location (Europe PMC full text, Results, section 'Tipping points and critical mass', paragraph after Fig. 3)."
    - "Replication and critique rewritten: Barrie and Tornberg 2025, Passaro et al. 2026 (same group) and Mehdizadeh and Hilbert 2026 (independent) recorded with notes; De Marzo et al. 2026 and one Zenodo deposit recorded without notes; absence claims narrowed with (searched: ...)."
    - "What it changes in the map rewritten with the leakage caveat and the model-dependent range of critical shares."
    - "verified_via now the Crossref record re-opened 2026-12-14. reviewer_agent cleared: the rewritten text has not been reviewed."
librarian_fix_r6:
  date: 2026-12-19
  answers: redteam_r6 advisory on the barrie-2025 note
  opened:
    - "https://export.arxiv.org/api/query?id_list=2505.23796 (HTTP 200): one entry, version 1, 26 May 2025, cs.CL, no journal reference; https://arxiv.org/abs/2505.23796v2 answers HTTP 404, so no second version exists."
  changes:
    - "Thesis: 'A published reply' corrected to a reply posted as an arXiv preprint, version 1 only, with no journal version. No other body sentence calls the reply published; the map section's 'no published reply from the original authors' is about a different thing and stands."
review_r6_fix:
  date: 2026-12-19
  reviewer: skeptic
  verdict: pass
  answers: "librarian_fix_r6"
  opened:
    - "https://export.arxiv.org/api/query?id_list=2505.23796 (HTTP 200): one entry, id 2505.23796v1, published and updated 26 May 2025, primary category cs.CL, no journal reference and no DOI field."
    - "https://arxiv.org/abs/2505.23796v2 (HTTP 404) and https://arxiv.org/abs/2505.23796v1 (HTTP 200)."
    - "https://arxiv.org/pdf/2505.23796v1 (HTTP 200, 8 pages): pp. 1 to 6 read."
    - "OpenAlex title search and Crossref bibliographic search for the reply title (both HTTP 200): no journal version found."
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12077490 (HTTP 200): full text of this paper, PMC12077490, Results and figure captions."
    - "https://api.crossref.org/works/10.1126/sciadv.adu9368 and https://api.openalex.org/works/doi:10.1126/sciadv.adu9368 (both HTTP 200): three authors, Science Advances 11(20), no update-to, not retracted."
    - "https://export.arxiv.org/api/query?id_list=2606.04197,2610.31165 (HTTP 200) and both first-version PDFs (HTTP 200); OpenAlex records for 10.1126/sciadv.aea6091 and 10.5281/zenodo.22111945 (HTTP 200)."
    - "OpenAlex cites filter for W4410358178 (426 works) and for W4414855135 (30 works), both HTTP 200."
  checked:
    - "Thesis wording on the reply: an arXiv preprint, version 1 only, no journal version. Matches the arXiv record, and no published version turned up in the two searches. The body sentence that the reply has no published answer from the original authors is a different statement and stands: none of the 30 works that now cite the reply has Flint, Aiello or Baronchelli as an author."
    - "Rest of the body against the full text: W = 10, H = 5, N = 24; four models; 40, 40, 27 and 20 runs; Fig. 2B P values 0.068, 0.116, 0.757, 0.849; ten-name single-agent result mixed; Fig. 3, N = 24 and 48, W = 2; 2% and 67%; the switch with no committed agents; the stronger name needs a larger block; robustness to prompt, labels and models without fine-tuning. All match."
    - "Reply PDF: 14 models (footnote 2, p. 3); ten queries each (p. 4); the pruning rule (pp. 1 to 2); the worked example names a coordination game, not a naming game (p. 5); Figure 1 on p. 6; the supplement argument judged insufficient (p. 3). Passaro abstract: 1,000 to 100,000 agents; 3%, 16%, 35%; three shared authors. Mehdizadeh: 432 runs, eight 16-agent networks, Gemini 2.0 Flash in the PDF. Neither PDF contains leakage, contamination, memorisation or Barrie. De Marzo and Quadri abstracts as described."
    - "Wording: the only 7-token run shared with any source is the list of four model names. No quote of a source sentence."
    - "Critique check: Crossref update-to empty; OpenAlex not retracted; 426 citing titles screened; the direct reply is the Barrie preprint already recorded; no correction."
  fixes: []
  advisory:
    - "The count in the reply-search bullet (23 and 22) is dated 2026-12-14; the cites filter returns 30 on 2026-12-19, with the same result."
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "the settling-time result of the independent network study is given by memory length from its version 2, with the dependence on the model"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "arXiv 2606.04197v2 PDF: abstract, paragraphs 3.16 and 3.17, Table 4. All six settling times match by group and memory; at most 24% of centralised runs end on one convention; two of three other models uncertain or absent. Version 2 searched for leak, contamin and memoris: no hit; wording_check --offline --cross: 0 prose hits", verdict: pass}
---
## Thesis
In a naming game played only by language-model agents, each population settled on one shared name with no central control. The population as a whole also favoured some names that single agents, tested alone, did not favour. A block of agents that never switched could then move the population to a new name. The authors read this as emergent convention formation. A reply posted as an arXiv preprint, version 1 only and with no journal version ([[barrie-2025-llm-data-leakage]]), argues that the same output is what one would see if the models were recalling known results about coordination games from their training data, so emergence is not shown. Read the results as the observed behaviour of these models under this prompt, not as proof that machine conventions form the way human ones do.

## Method
Populations of LLM agents played pairwise rounds of the naming game. Each agent saw a short record of its own recent rounds and picked a name. A match scored points for both players and a mismatch cost points. The study had three stages: conventions forming from empty memory, a test for collective bias, and the addition of committed agents that always pushed an alternative name. No human participants.

Design details read in the full text (Europe PMC, PMC12077490, Results and figure captions): 24 agents per population by default, a pool of 10 names, a memory of the last 5 rounds, and four models (Claude-3.5-Sonnet, Llama-3.1-70B-Instruct, Llama-3-70B-Instruct and Llama-2-70b-Chat). The bias figure rests on 40 runs for each Llama-3 model, 27 for the Claude model and 20 for Llama-2. The committed-minority runs used a pool of 2 names and 24 agents (48 for Llama-3-70B-Instruct), with every agent starting in agreement on one name (Fig. 3 caption).

Records opened 2026-12-14: Crossref (https://api.crossref.org/works/10.1126/sciadv.adu9368), OpenAlex for the abstract, and the Europe PMC full text (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12077490/fullTextXML).

## Key findings
- With no central control, every agent in a population ended up using the same name (abstract; Results, section on spontaneous emergence, Fig. 1).
- Populations leaned toward some names as a group, although agents tested one at a time showed no such lean (abstract; Fig. 2). The single-agent result holds in the two-name test for all four models (Fig. 2B caption). With ten names it is mixed: Llama-2 and Claude agents showed no lean, while Llama-3 and Llama-3.1 agents did (Results, collective-bias section).
- A block of adversarial agents that never switched could move the rest of the population onto its own name (abstract).
- The abstract states no threshold. The full text does (Results, section "Tipping points and critical mass", paragraph after Fig. 3). Above a model-specific share the whole population switched; below it the population stayed mixed. The share needed ran from 2% of agents for Llama-3-70B-Instruct to 67% for Llama-2-70b-Chat, which the authors note is no longer a minority. With Llama-3.1-70B-Instruct as the model, a population holding the weaker name moved to the stronger name with no committed agents at all.
- The name a population was more likely to pick from empty memory took a larger committed block to overturn than the other name (same section).
- So the paper gives no single machine critical mass to set beside the roughly 25% seen with people in [[centola-2018-tipping-points]]. It reports a range that depends on the model and on which name is held.

## Replication and critique
- **Retraction.** None found. Crossref shows no update notice, OpenAlex marks it not retracted, and the Europe PMC record marks it not retracted (all opened 2026-12-14).
- **Direct critique: data leakage.** Barrie and Tornberg 2025 ([[barrie-2025-llm-data-leakage]]), an arXiv preprint, reply to this paper by name. They argue the conventions are better explained by recall: the models recognise a coordination game and already know how such games end, so the convergence is not shown to be emergent. Their test gave 14 models the original payoff text and asked, ten times per model, what known model it resembled, what to do after a match, and how play would end. Most models, including some used in the original paper, named a coordination game and the right move after a match, and many predicted global convergence (arXiv PDF v1, pp. 3 to 5; Figure 1 on p. 6). They also argue that an inventory-pruning rule in the simulation code, which narrows an agent's word list after a match, makes repeating a matched name likely by construction (pp. 1 to 2).
- **Limits of that critique.** It asks the models a separate question outside the game. That shows the knowledge is available to them; it does not show that the knowledge drives their choices inside the game. The authors' own claim is observational equivalence, not proof of recall. In their worked example the model called the set-up a coordination game, not a naming game (p. 5). The critique tests convergence; it does not test the collective-bias or committed-minority results separately.
- **The authors' earlier defence.** The full text says the results hold across prompt wording, name labels, and also in models that were not fine-tuned (Results, Supplementary Text cited there). Barrie and Tornberg answer the supplement's argument that no winning strategy is fixed in advance and judge it insufficient (p. 3).
- **Reply by the original authors.** None found (searched 2026-12-14: OpenAlex works citing Barrie and Tornberg, W4414855135, cited_by_count 23 with 22 returned by the cites filter; OpenAlex search "Baronchelli Aiello Flint naming game memorization reply", 2025 to 2026).
- **Same-group follow-up.** Passaro and colleagues 2026 ([[passaro-2026-network-llm-tipping]]), an arXiv preprint, shares Flint (the same person as Ashery, Ariel Flint), Aiello and Baronchelli. It does not query live models: it runs simulations of 1,000 to 100,000 agents driven by choice rules extracted from four LLMs. On the most heterogeneous network, the median committed share needed to overturn a convention was 3% when committed agents sat on hubs, 16% when placed at random and 35% when placed on low-degree nodes (abstract). It is not independent of this paper, and its text does not mention leakage, contamination or memorisation (searched the arXiv PDF v1 text for those words, 2026-12-14).
- **Independent groups.** Mehdizadeh and Hilbert 2026 ([[mehdizadeh-2026-llm-naming-topology]]), an arXiv preprint from an unrelated group, ran 432 networked naming-game simulations with Gemini 2.0 Flash agents on eight fixed 16-agent networks. Most runs on centralised networks settled onto a split state, not full agreement (arXiv PDF v2, 3.16). They settled sooner than decentralised ones only with longer memory: 284 rounds against 482 at memory 5 and 190 against 615 at memory 10, but 926 against 419 at memory 2 (v2, 3.17 and Table 4). In two of the three other models tried, the speed-up was uncertain or absent (v2, abstract). It extends the design to networks and memory length; it is not a direct re-run, and its text does not mention leakage (searched the arXiv PDF v1 text, 2026-12-14). De Marzo, Castellano and Garcia 2026 (Science Advances, doi 10.1126/sciadv.aea6091; abstract read at OpenAlex; no note, not cited as support) used a two-option majority-following task, not a naming game; they report that coordination fails above a critical group size that grows with model capability.
- **Unreviewed rebuttal attempt.** A Zenodo deposit, Quadri 2026 (doi 10.5281/zenodo.22111945; abstract read at OpenAlex; no note), describes contamination probes aimed at the leakage critique in small open-weight models. It is not peer reviewed and its results were not read; not cited as support.
- **Independence from the human work.** This is not a human replication of [[centola-2018-tipping-points]]. It shares an author, Baronchelli, with that paper and with [[iacopini-2022-critical-mass-groups]], so it is not independent of that group.
- **Transfer to people.** LLM agents face no social cost, identity or sanction, which are the conditions [[andreoni-2021-social-tipping]] found decisive for people. Results depend on the models and prompts used, as the 2% to 67% range shows.
- (searched 2026-12-14: arXiv API id_list 2505.23796, 2606.04197 and 2610.31165; OpenAlex search "Barrie Tornberg data leakage emergent"; OpenAlex works citing W4414855135; Europe PMC search DOI:10.1126/sciadv.adu9368.)

## What it changes in the map
It adds a machine-only case to the committed-minority mechanism, at hypothesis level and with a standing caveat. The runs show that, for these models under this prompt, a block of agents that never switches can move a population to a new name. They do not show that machine conventions arise the way human ones do: the leakage reading in [[barrie-2025-llm-data-leakage]] fits the same data and has no published reply from the original authors (an unreviewed third-party deposit, Quadri 2026, attempts one). They also give no single critical share: the full text reports 2% to 67% across four models. The same group's network simulations add that placement matters, with hub placement tipping at the smallest share ([[passaro-2026-network-llm-tipping]]). The manipulation route, a coordinated block of agents that never yields, matters for detection and defence, not for use.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[committed-minorities]]`, `[[critical-mass]]`, `[[synthetic-consensus]]`; claims: `[[committed-minorities-flip-conventions]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-model-ensembles-share-errors]]`, `[[review]]`; synthesis: `[[unified-model]]`; other notes: `[[barrie-2025-llm-data-leakage]]`, `[[iacopini-2022-critical-mass-groups]]`, `[[lucchini-2022-reddit-committed-minorities]]`, `[[mehdizadeh-2026-llm-naming-topology]]`, `[[passaro-2026-network-llm-tipping]]`.

[[committed-minorities]] (machine evidence line and detection line). [[synthetic-consensus]]. Frontier notes on machine crowds and model ensembles. Each must carry the leakage caveat and must not cite this paper for a critical-mass threshold without the model-dependent range.
