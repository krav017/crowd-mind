---
id: mertens-2021-effectiveness-of-nudging
type: source-note
title: "The effectiveness of nudging: A meta-analysis of choice architecture interventions across behavioral domains"
authors: ["Mertens, Stephanie", "Herberz, Mario", "Hahnel, Ulf J. J.", "Brosch, Tobias"]
year: 2021
venue: "Proceedings of the National Academy of Sciences, 119(1), e2107346118"
doi_or_url: 10.1073/pnas.2107346118
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2107346118
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "named the third critical letter"
    - "flagged that the headline d is quoted as 0.43 in the critiques and 0.45 in the indexed abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
librarian_twin_r7: {date: 2026-12-27, changed: "correction notice read in full (PMC9171817): the average effect is d = 0.43, not 0.45, with the corrected sample, severe-bias and social-reference figures; the authors' reply read (PMC9351449) and the lines that it was not read corrected; deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Correction notice (PMC9171817), first version (PMC8740589) and the reply (PMC9351449) opened: 0.43 (0.38 to 0.48), 447 effects, 212 publications, 2,148,439 people, 0.08 and 0.31, 0.36 (0.27 to 0.46), 0.45 and 0.40 before match. Fixed in place: one card added to the dependents list. wording_check offline: 0 prose hits", verdict: minor}
---
## Thesis
Nudges work across domains, with a small to medium average effect. Changing the structure of a choice works better than giving information.

## Method
A meta-analysis of choice architecture interventions. It draws on more than 200 studies: 455 effect sizes and n = 2,149,683 as first published, 447 effect sizes from 212 publications and n = 2,148,439 after the correction of May 2022. Interventions are grouped by technique (decision information, decision structure, decision assistance) and by behavioural domain. Record opened at Crossref, which dates it 30 December 2021 in the first issue of 2022; the brief and most citations say 2022. Abstract read at OpenAlex.

## Key findings
- Average effect: Cohen's d = 0.43, 95% CI 0.38 to 0.48, after the publisher correction. The first version gave 0.45, 95% CI 0.39 to 0.52, and the article copy at PubMed Central still prints that (PMC8740589, opened 2026-12-27).
- Decision-structure nudges, such as defaults, consistently beat information and assistance nudges.
- Food choices respond most, with effects up to 2.5 times those in other domains.
- Effects depend little on location or target population.
- The authors report publication bias that favours positive results and is moderate in size.

## Replication and critique
Not retracted. A publisher correction followed (doi 10.1073/pnas.2204059119; notice read in full on 2026-12-27 through NCBI, PMC9171817): the dataset had included four observations from a paper that was later retracted, two erroneous values and several coding errors. Three critical letters appeared in the same journal. The third is Bakdash and Marusich, 'Left-truncated effects and overestimated meta-analytic means' (doi 10.1073/pnas.2203616119, OpenAlex record opened; text not read; no note). The correction lowers the headline value from 0.45 to 0.43, which is the value the critical letters start from. It also moves the authors' own estimate under severe publication bias from 0.03 to 0.08; the one for moderate bias stays at 0.31. For messages about what other people do (their social reference point) the average falls from 0.40 to 0.36, 95% CI 0.27 to 0.46 (Table 2 of the notice). The authors say no conclusion changes. [[maier-2022-nudging-publication-bias]] finds the average falls to near zero after bias correction. [[szaszi-2022-no-large-consistent-nudge-effects]] calls the headline average implausibly large and stresses heterogeneity. The authors answered all three letters at once (doi 10.1073/pnas.2202928119; full text read through NCBI, PMC9351449, 2026-12-27). They agree that publication bias in this field is a problem, repeat their own bias-adjusted values of 0.31 and 0.08, and say the true effect is probably smaller than their model's. They agree that the wide spread of effects still has to be explained, and they do not dispute the reanalyses. Trials run at scale by government units show much smaller effects: [[dellavigna-2022-rcts-to-scale]].

## What it changes in the map
It is the main supporting source for the claim and also the dataset on which the main critiques were run. Its uncorrected average should not be quoted as the expected effect of a nudge.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[descriptive-and-injunctive-norms]]`; claims: `[[nudges-reliably-change-behaviour]]`, `[[social-proof-messaging-effects]]`; methods: `[[evidence-literacy]]`; other notes: `[[dellavigna-2022-rcts-to-scale]]`, `[[jachimowicz-2019-default-effects-meta-analysis]]`, `[[maier-2022-nudging-publication-bias]]`, `[[szaszi-2022-no-large-consistent-nudge-effects]]`.
