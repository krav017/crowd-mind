---
id: efferson-2008-conformists-mavericks
type: source-note
title: "Conformists and mavericks: the empirics of frequency-dependent cultural transmission"
authors: ["Efferson, Charles", "Lalive, Rafael", "Richerson, Peter J.", "McElreath, Richard", "Lubell, Mark"]
year: 2008
venue: "Evolution and Human Behavior, 29(1), 56-64"
doi_or_url: 10.1016/j.evolhumbehav.2007.08.003
verified: true
verified_via: https://api.datacite.org/dois/10.5167/uzh-3943
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: efferson-richerson-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Author lists of this paper and mcelreath-2008 opened at OpenAlex: four shared names, so the shared label fits the last row of DECISIONS. Units of the citing cards and claims recomputed with the validator's functions, HEAD against now: as the librarian reports, no solid grade falls below the rule. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7. DataCite abstract (10.5167/uzh-3943) opened: both reworded bullets keep its meaning and share no run of 7 words with it; the copied 10-word sentence is gone. The acerbi-2016 sentence matches that held note (Thesis; Replication and critique). OpenAlex record: not retracted. Fix in place: deps line now also names tarde-imitation, which cites the note since 26 December.", verdict: minor}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
redteam_fix_r1: {date: 2026-12-26, changed: "Key findings bullets 1 and 2 reworded in own words from the DataCite abstract (re-opened today); no fact changed; carry-back: one sentence for the held critique acerbi-2016; deps line lists citing files"}
librarian_twin_r6: {date: 2026-12-27, changed: "independence_group set to the label of mcelreath-2008 (four authors wrote both; author lists opened at OpenAlex and Crossref); deps line re-checked"}
---
## Thesis
True conformity means following the majority more than its share would warrant. Tested that strictly, some people are conformists and the rest ignore frequency information altogether.

## Method
Laboratory experiment. Players chose repeatedly between two technologies with random payoffs, one better on average. Individual learners saw their own payoffs. Social learners saw only how the individual learners' choices were distributed. Journal record opened on Crossref; abstract read on the DataCite record of the University of Zurich repository copy. Sample size is not in the abstract.

## Key findings
- Some social learners copied the majority in the way the standard conformity model predicts.
- The rest of the social learners ignored how common each choice was. The authors call them mavericks: neither conformists nor their opposite.
- Given this mix, a tendency to conform raised earnings substantially.
- The abstract gives no proportions.

## Replication and critique
No retraction (OpenAlex). The study supports conformist copying as real but not universal. That fits the adaptive, conditional picture in [[morgan-2012-social-learning]] and contrasts with the later statement in [[muthukrishna-2016-conformist-transmission]] that the bias is everywhere. [[eriksson-2007-conformist-critique]] argues there is no strong reason to expect a general conformist bias. A methods critique, [[acerbi-2016-conformity-signatures]], shows by simulation that the S-shaped copying curve can appear with no conformist bias at all; that note judges this study less exposed than most, because it classified individuals. On counting: Efferson, Richerson, McElreath and Lubell also wrote [[mcelreath-2008-payoff-frequency-strategies]], so the two notes carry one group label and count as one source. [[deffner-2020-dynamic-social-learning]] shares only McElreath, on other data, and is not linked.

## What it changes in the map
It gives the strict definition the map should use: conformity is disproportionate majority-copying, the kind that makes groups uniform. It also shows individual differences matter.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[conformist-transmission]], [[tarde-imitation]], [[voter-model]]; claim [[conformist-and-prestige-biased-learning]]. Related library notes: [[richerson-2004-not-by-genes-alone]] and [[bond-1996-culture-conformity]].
