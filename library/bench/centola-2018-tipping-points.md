---
id: centola-2018-tipping-points
type: source-note
title: "Experimental evidence for tipping points in social convention"
authors: ["Centola, Damon", "Becker, Joshua", "Brackbill, Devon", "Baronchelli, Andrea"]
year: 2018
venue: "Science, 360(6393), 1116-1119"
doi_or_url: 10.1126/science.aas8827
verified: true
verified_via: https://openaccess.city.ac.uk/id/eprint/20031/1/CM_CRO_Version.pdf
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: centola-lab
shares_authors_with: [ashery-2025-llm-conventions, iacopini-2022-critical-mass-groups, passaro-2026-network-llm-tipping, lucchini-2022-reddit-committed-minorities]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added an independent 2026 group experiment on consistent minorities (Mlakar et al.), abstract opened via OpenAlex"
librarian_fix_l4:
  date: 2026-12-20
  agent: librarian
  answers: "Sweep g3 finding F6-2, with the F6-1 twin on this note (work/gate5/sweep-r6-g3.md, file 6): add group sizes, counts and pages from the open accepted manuscript; set verified_via to the repository copy; correct the Mlakar 2026 sentence."
  opened:
    - "https://openaccess.city.ac.uk/id/eprint/20031/1/CM_CRO_Version.pdf (HTTP 200; City St George's repository, accepted version, 24-page PDF; the sweep report's 25 pages counted an empty trailing break). Text read on pp. 1 to 17 and 20 to 24; pp. 18 and 19 (screenshots, Figures S1 and S2) viewed as images. Page numbers below are PDF pages; p. 1 is the repository cover."
    - "https://api.openalex.org/works/doi:10.1126/science.aas8827 (HTTP 200; W2805301067, published 2018-06-07, is_retracted false)."
  changes:
    - "verified_via now names the repository copy, which was opened in full and carries the full citation (p. 1). The OpenAlex record was re-opened the same day and still confirms title, authors, venue and DOI."
    - "Method: subject count, group count and sizes, trial structure, pay per interaction, study dates, data location, with pages."
    - "Key findings: below-threshold uptake, above-threshold result, uptake range, the 21% and 25% bracket, test result, the authors' warning that 25% is not universal, with pages."
    - "Replication and critique: the Mlakar 2026 sentence now cites its note and says it did run a 25% share; 'no note yet' and 'did not test a 25% share' removed."
  not_confirmed:
    - "The Science version of record was not opened; the accepted manuscript may differ from it, as its cover page warns."
    - "The data file named on p. 8 (ndg.asc.upenn.edu) was not opened."
    - "The exact committed share and population of each of the 10 groups is shown only in Figures 2 and 3 (pp. 10 and 11), which were not read point by point."
  wording_check: "Script check against the extracted manuscript text: no run of 7 or more words shared. No quote."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://openaccess.city.ac.uk/id/eprint/20031/1/CM_CRO_Version.pdf (200; 24-page accepted manuscript; text of pp. 1, 3 to 6, 8, 9, 12, 13 and 22 read, page lengths counted for all 24)"
    - "https://api.openalex.org/works/doi:10.1126/science.aas8827 (200; W2805301067)"
  checked:
    - "Record: OpenAlex gives title, Centola, Becker, Brackbill, Baronchelli, Science 360(6393) 1116-1119, 2018-06-07, is_retracted false; the repository cover (p. 1) carries the same citation and DOI, so verified_via returns the record."
    - "Method: 194 subjects, 10 groups of 20 to 30, random pairs, partner-only feedback, no knowledge of group size (p. 4); committed shares between 15% and 35% (p. 4); five trials pairing a below-25% group with a same-size group at 25% to 31% (p. 5; p. 12); $0.10 gain or loss per match, floor at zero, one pictured face (p. 13); phase two confederates all typing one name to the end (p. 12); 15 July to 7 October 2015 (p. 12); Penn review board and data URL (p. 8); memory-based best-response model (pp. 3, 5, 13). All match."
    - "Key findings: about 6% uptake below 25% and reversion (p. 5); majority reached in all five groups at 25% to 31%, 72% to 100% at 25% to 27%, consensus at 31% (p. 5); P = .01 Wilcoxon rank sum and the one-person switch in Trial 1 (p. 5); 21% largest failure and 25% smallest success (Fig. 1 caption p. 9; Fig. S5 caption p. 22); 80% of choices with memory 9 to 13 and a large-N tipping point of 24.3% (p. 5); 25% not universal (p. 6). All match."
    - "The Mlakar sentence matches that note and the Nature article (25% fixed, 37/56 and 30/56)."
    - "Baronchelli flag: this note keeps centola-lab and line 70 says iacopini-2022 shares an author with it. The hand rule in DECISIONS.md 2026-12-14 (centola-2018 and any baronchelli-naming-game note never count as two independent sources) is written out in the iacopini-2022 note (librarian_fix centola_2018 entry; Replication and critique) and the ashery-2025 note (Independence from the human work), and the ledger claim committed-minorities-flip-conventions applies it. This note does not restate the rule or name ashery-2025 and passaro-2026; not an error, so no change. Groups unchanged."
    - "Own words: no 6-word run shared with the extracted manuscript text (script). No quote. evidence_type primary-study, access open (repository copy), independence_group centola-lab: right."
  fixes: []
librarian_independence_p8:
  date: '2026-12-20'
  agent: librarian
  scope: frontmatter only; body unchanged
  set: 'shares_authors_with: [ashery-2025-llm-conventions, iacopini-2022-critical-mass-groups, passaro-2026-network-llm-tipping, lucchini-2022-reddit-committed-minorities]'
  why: 'Andrea Baronchelli is on this author list and on those of all four linked notes. HANDOFF.md W25 and W36: these pairs must not count as independent sources.'
  opened:
  - 'https://api.crossref.org/works/10.1126/science.aas8827 (200): author list read'
  - 'https://api.crossref.org/works/10.1126/sciadv.adu9368 (200): author list read'
  - 'https://api.crossref.org/works/10.1038/s42005-022-00845-y (200): author list read'
  - 'https://export.arxiv.org/api/query?id_list=2610.31165 (200): author list read'
  - 'https://api.crossref.org/works/10.1098/rsos.211488 (200): author list read'
  status_change: 'verified to draft, reviewer_agent cleared (was skeptic); the skeptic re-signs.'
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0090 (L-B)'
  opened:
  - 'No page: OpenAlex and Crossref serve no abstract for Efferson 2019 (10.1038/s41562-019-0768-2) or Ehret 2022 (10.1038/s41562-022-01440-5); both sentences are written from the two verified notes.'
  changed:
  - 'Replication and critique: one bullet added linking Efferson 2019 (model: spillovers can be small) and Ehret 2022 (identity labels blocked tipping), written from those notes.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. shares_authors_with: Andrea Baronchelli confirmed on five opened author lists on 2026-12-26: Crossref for 10.1126/science.aas8827 and 10.1126/sciadv.adu9368; OpenAlex for 10.1038/s42005-022-00845-y and 10.1098/rsos.211488 (Crossref returned 429); arXiv API for 2610.31165. New bullet checked against the efferson-2019 and ehret-2022 notes; Crossref author lists show Efferson and Vogt on both. Fixed in place: 'shares two authors with it' could be read as this paper; now 'with the Efferson paper'. Body otherwise unchanged.", verdict: minor}
librarian_twin_r4: {date: 2026-12-27, changed: "iacopini-2022 sentence rewritten from its abstract; deps line lists the citing files"}
skeptic_twin_r4: {date: 2026-12-27, checked: "Whole diff against HEAD: one sentence and the deps line. OpenAlex record and abstract of 10.1038/s42005-022-00845-y opened: Baronchelli is an author; group interactions in a model; very small critical mass when the propensity to change views is limited; complex dependence on group size; offered as reconciling earlier sizes. The old phrase on a large critical size is not in the abstract and is gone. Deps line equals a grep of the repo. wording_check offline and cross 0 prose hits, no 7-word run with the abstract.", verdict: pass}
---
## Thesis
An established convention can be overturned by a committed minority once that minority passes a critical size. Below it, the minority fails; above it, the group tips.

## Method
Online experiment with an artificial naming convention. Source: the accepted manuscript in the City St George's repository; page numbers are PDF pages, p. 1 being the repository cover.
- Subjects: 194 people recruited on the web, randomly placed in 10 independent online groups of 20 to 30 people (p. 4).
- Task: in each interaction two members of a group were paired at random and each typed a name for the same pictured face. A match paid $0.10 and a mismatch took $0.10 away, with total winnings floored at zero (p. 13). Players saw only their own and their partner's answer, and did not know the group size (p. 4).
- Phase one: groups played until a shared name took hold. Phase two: confederates, unknown to the players, all began typing one other name and kept doing so to the end (pp. 4 and 12).
- Committed shares across the 10 groups lay between 15% and 35% (p. 4). The study ran as five trials. Each trial paired two groups of the same size, one with a committed share below 25% and one with a share from 25% to 31% (p. 5; supplement, p. 12).
- Trials ran from 15 July to 7 October 2015 (p. 12). Penn's review board approved the study (p. 8). The data were posted on the lab's site (p. 8).
- The authors fitted a memory-based model of choice to the observed play and compared its predicted tipping point with the results (pp. 3, 5, 13).

## Key findings
- In the five groups with a committed share below 25%, few players converted, and those who did later went back. On average 6% of the non-committed players used the new name by the last round (p. 5).
- In the five groups with 25% to 31%, the new name reached a majority within the observation window in every case. Groups at 25% to 27% reached 72% to 100% uptake; the group at 31% reached full consensus (p. 5).
- The difference between the two sets of groups was significant on a rank-sum test (P = .01, p. 5). In one trial, adding a single committed member turned failure into success (p. 5).
- The largest committed share that failed was 21% and the smallest that succeeded was 25% (Figure 1 caption, p. 9; Figure S5 caption, p. 22).
- The fitted model correctly predicted 80% of players' choices with a memory of about 9 to 13 interactions, and puts the tipping point near 24% for large populations (p. 5).
- The authors state that 25% should not be read as a universal value, and that other settings or parameters can give other thresholds (p. 6).
- The editor's summary, seen earlier in the Semantic Scholar record (https://api.semanticscholar.org/graph/v1/paper/DOI:10.1126/science.aas8827?fields=title,abstract,tldr), gives the threshold as roughly a quarter of the group.

## Replication and critique
- No retraction (OpenAlex W2805301067, re-opened 2026-12-20).
- The "about 25%" result rests on 10 groups: five below the line and five above it, with the decisive shares bracketed between 21% and 25%. One lab, one task.
- Stakes were small: 10 cents per interaction, an incentive only to match a partner, and confederates who never gave way.
- I found no independent human replication of the naming-game threshold. [[mlakar-2026-consistent-minorities-tipping]], from another lab, ran a 25% committed share with bots in groups of 12 in a different coordination game. It held the share fixed, so it reports a tipping rate at 25% (37 of 56 groups on its main outcome, 30 of 56 on its preregistered outcome, consistent arm) rather than a threshold. It is not a replication of this result.
- Models disagree on the number: [[xie-2011-committed-minorities]] predicts about 10%, and [[iacopini-2022-critical-mass-groups]], which shares an author with this paper, shows in a model with group interactions that the critical size can be very small when people are only a little inclined to change their views, and that group size affects the outcome in a way that is not simple (abstract re-opened on OpenAlex on 2026-12-27). Its authors offer this as a reason why earlier studies found such different sizes. An independent laboratory test of tipping with real payoffs, [[andreoni-2021-social-tipping]], confirms threshold dynamics but finds that harmful norms often persist.
- Two notes bound the reach of the result without replicating it. [[efferson-2019-harmful-traditions]] argues from models that ordinary differences between people can sharply limit spillovers, so converting a seed group can do anything from very little to tipping the whole population. [[ehret-2022-group-identities-tipping]], an experiment that shares two authors with the Efferson paper, found that groups whose choices carried partisan labels stayed stuck after an intervention while neutrally labelled groups moved to the new norm.

## What it changes in the map
Experimental proof that a tipping point exists in one coordination task. The figure of a quarter is a result for this design and these 10 groups, not a constant. One lab, so contested at best for the number.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[committed-minorities]]`, `[[critical-mass]]`, `[[synthetic-consensus]]`; claims: `[[committed-minorities-flip-conventions]]`; frontier: `[[frontier-movements-and-mobilization]]`, `[[hypothesis-identity-tags-block-tipping]]`, `[[hypothesis-synthetic-majority-perception]]`; synthesis: `[[unified-model]]`; other notes: `[[andreoni-2021-social-tipping]]`, `[[ashery-2025-llm-conventions]]`, `[[efferson-2019-harmful-traditions]]`, `[[ehret-2022-group-identities-tipping]]`, `[[everall-2025-pareto-tipping]]`, `[[iacopini-2022-critical-mass-groups]]`, `[[lucchini-2022-reddit-committed-minorities]]`, `[[mlakar-2026-consistent-minorities-tipping]]`, `[[oliver-1985-critical-mass]]`, `[[xie-2011-committed-minorities]]`, `[[ye-2021-inertia-trend-seeking]]`.
