---
id: brand-2020-prestige-online
type: source-note
title: "The emergence and adaptive use of prestige in an online social learning task"
authors: ["Brand, Charlotte Olivia", "Heap, Stephen M.", "Morgan, Thomas J. H.", "Mesoudi, Alex"]
year: 2020
venue: "Scientific Reports, 10(1), 12095"
doi_or_url: 10.1038/s41598-020-68982-4
verified: true
verified_via: https://api.openalex.org/works?search=The%20emergence%20and%20adaptive%20use%20of%20prestige%20in%20an%20online%20social%20learning%20task&per-page=1
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: mesoudi-prestige-experiments
shares_authors_with: [jimenez-2019-prestige-bias-review]
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Author lists of this paper and brand-2021 opened at OpenAlex: three of the four authors here wrote both, so the shared label fits the last row of DECISIONS. Units of the citing cards and claims recomputed with the validator's functions, HEAD against now: as the librarian reports, no solid grade falls below the rule. jimenez-2019 shares the last author, Mesoudi, on the same question and is not linked yet; that goes to the librarian. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed", cross_r5: {date: 2026-12-26, runs: 1, change: "cross-source check (R5): source wording stored in the skeptic_resign_p8 record replaced by a pointer to the note body; body, verdict and date unchanged"}}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0080, X0231 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1371/journal.pone.0255346 (200): Brand, Mesoudi and Morgan, abstract read; n = 397.'
  - 'https://api.openalex.org/works/doi:10.1007/s11229-020-02565-8 (200): Chellappoo, abstract read.'
  changed:
  - 'Replication and critique: "No replication was found" narrowed to independent replication; the same-lab extension (Brand 2021) and the Chellappoo critique added.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. New sentences checked against abstracts re-fetched at OpenAlex today: doi 10.1371/journal.pone.0255346 (n = 397; same-topic prestige preferred; general prestige used when no same-topic cue is available; Brand, Mesoudi and Morgan are authors of both papers) and doi 10.1007/s11229-020-02565-8 (conceptual critique; the note's two sentences on it agree with the abstract; source wording not stored here, see the note body, Replication and critique).", verdict: pass}
librarian_twin_r6: {date: 2026-12-27, changed: "independence_group set to the label of brand-2021 (three of the four authors wrote both; author lists opened at OpenAlex and Crossref); deps line lists the citing files"}
librarian_twin_r7: {date: 2026-12-27, changed: "linked to jimenez-2019 under the author rule of 2026-12-27 (same last author, same question; author lists re-read at OpenAlex); deps line regenerated"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Author lists of brand-2020 and jimenez-2019 opened at OpenAlex: Mesoudi last on both, same question, link right. Units: tarde-imitation, source-credibility, status-seeking and prestige-bias each lose one; all contested. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
People copy the prestigious when prestige is a useful stand-in for success and when they cannot see success directly. Prestige copying is a fallback, used flexibly.

## Method
Online experiment with 269 participants, per the abstract. Participants answered a general-knowledge quiz, and copying one another was possible in real time. Prestige was the number of times a person had already been copied. It arose from participants' own behaviour; nothing was faked or manipulated. Record and abstract opened on OpenAlex.

## Key findings
- Participants used the prestige cue when it indirectly signalled success.
- They used it when direct success information was not available.
- The authors note that little earlier work had tested these basic predictions.
- The abstract gives no effect sizes.

## Replication and critique
No retraction (OpenAlex). This is one of the few direct tests of [[henrich-2001-evolution-of-prestige]]. Mesoudi is the last author both here and on [[jimenez-2019-prestige-bias-review]], which reviews the same question, so the two are linked and count as one source. One online quiz task with 269 people is a narrow base. It shows prestige cues are used; it does not show that prestige outweighs payoff information when both are present. No independent replication was found. The same lab extended the task in [[brand-2021-domain-specific-prestige]] (n = 397): people preferred prestige earned on the same quiz topic and fell back on general prestige when no same-topic cue was on offer. Brand, Morgan and Mesoudi wrote both papers, so the two notes carry one group label and count as one source. Morgan is also first author of [[morgan-2012-social-learning]]; that is one shared name on other data, and it is not linked. [[chellappoo-2020-rethinking-prestige]] is a conceptual critique. It doubts that the evidence favours a prestige bias over plain goal-directed copying, and it questions how prestige is defined in the experiments.

## What it changes in the map
It supports a conditional version of prestige bias. The map should say people copy the often-copied when better evidence of skill is missing.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[payoff-biased-learning]]`, `[[prestige-bias]]`, `[[source-credibility]]`, `[[status-seeking]]`, `[[tarde-imitation]]`; claims: `[[conformist-and-prestige-biased-learning]]`; other notes: `[[atkisson-2012-prestige-arrowheads]]`, `[[brand-2021-domain-specific-prestige]]`, `[[chellappoo-2020-rethinking-prestige]]`, `[[henrich-2001-evolution-of-prestige]]`, `[[jimenez-2019-prestige-bias-review]]`, `[[morgan-2012-social-learning]]`.
