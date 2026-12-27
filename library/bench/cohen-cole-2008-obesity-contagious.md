---
id: cohen-cole-2008-obesity-contagious
type: source-note
title: "Is obesity contagious? Social networks vs. environmental factors in the obesity epidemic"
authors: ["Cohen-Cole, Ethan", "Fletcher, Jason M."]
year: 2008
venue: "Journal of Health Economics, 27(5), 1382-1387"
doi_or_url: 10.1016/j.jhealeco.2008.04.005
verified: true
verified_via: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18571258&rettype=abstract&retmode=text
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: replication
independence_group: add-health-cohen-cole-fletcher
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0091 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1002/sim.5408 (200): Christakis and Fowler, abstract read.'
  changed:
  - 'Replication and critique: sentences added for the 2013 review by the original authors and defence, marked as same-team.'
librarian_wording_p8: {date: 2026-12-26, runs: 1, change: "cross-source check (R5): source wording stored in the skeptic_resign_p8 record replaced by a pointer to the note body; body, verdict and date unchanged"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Christakis and Fowler sentences checked against the OpenAlex abstract for doi 10.1002/sim.5408, fetched 2026-12-26: a review by the two original authors of their own research; the note's sentence on the limits of the methods agrees with the abstract's hedge (source wording not stored here; see the note body, Replication and critique). Marked as same-team in the note.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the authors' SSRN rejoinder is summarised from its opened Crossref abstract; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. Crossref record of doi 10.2139/ssrn.1262249 opened today: posted content, 2008, Cohen-Cole and Fletcher, a reply to the comment on this paper; the abstract calls several of the points potentially valid and holds that the estimates are not causal because the reflection problem has no empirical solution. Both new sentences agree. Crossref records of this paper and of the published comment (27(5), 1400-1405) opened; no update notice. The reply is still unread and has no abstract on Crossref, as the note says. Minor fix in place: the deps line said no card cites the note; the card homophily has cited it since commit 6693a36, so the line is brought up to today.", verdict: minor}
---
## Thesis
The obesity contagion estimate does not survive standard controls for shared context. Friends gain weight together because they share surroundings, not because weight spreads.

## Method
A short replication note. The authors reran the model from [[christakis-2007-spread-obesity]] on a complementary dataset, then added the contextual controls that economists use for peer effect studies. The PubMed abstract does not name the dataset or give sample sizes; the companion BMJ paper uses Add Health. Abstract read on PubMed (PMID 18571258).

## Key findings
- With the original specification, a network effect appears in the second dataset too.
- With contextual effects included, the point estimates fall and cannot be distinguished from zero.
- The authors also argue that the original dynamic model is misspecified and so gives biased estimates.
- The abstract reports no numbers, so none are recorded here.

## Replication and critique
No retraction listed. PubMed links a published comment in the same issue: Fowler and Christakis, doi 10.1016/j.jhealeco.2008.07.001, a response to this paper and to Trogdon, Nonnemaker and Pais. I confirmed that record on Crossref but did not read the reply. Crossref also lists an SSRN rejoinder by Cohen-Cole and Fletcher (10.2139/ssrn.1262249; abstract opened on Crossref on 2026-12-26, no note here). In it the authors grant that several of Fowler and Christakis's points may be valid. They hold to their main objection: the original estimates should not be read as causal, because the reflection problem is left unsolved. The replication uses a different population from the Framingham cohort, so a null here does not strictly refute the original. [[vanderweele-2011-sensitivity-contagion]] found the Framingham obesity estimate reasonably robust to hidden confounding. The original authors reviewed and defended their programme in [[christakis-2013-social-contagion-theory]]. It is the same team, not independent evidence. It grants that current methods for causal inference from network data have known limits that often cannot be avoided. The dispute is therefore unresolved, with real evidence on both sides. Companion placebo test: [[cohen-cole-2008-implausible-network-effects]].

## What it changes in the map
It is the closest thing to a failed independent replication of obesity contagion. It keeps the claim at contested and names shared environment as the main rival.

## Cards that depend on it
As of 2026-12-27 these files cite the note: card [[homophily]]; claim [[network-contagion-of-obesity-and-happiness]].
