---
id: guess-2020-counter-attitudinal-backlash
type: source-note
title: "Does Counter-Attitudinal Information Cause Backlash? Results from Three Large Survey Experiments"
authors: ["Guess, Andrew", "Coppock, Alexander"]
year: 2020
venue: "British Journal of Political Science, 50(4), 1497-1515"
doi_or_url: 10.1017/s0007123418000327
verified: true
verified_via: https://api.openalex.org/works/doi:10.1017/s0007123418000327
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full fresh review; diff against ebc3b01. Crossref and OpenAlex opened for the article (abstract supports Thesis, Method and Key findings; not retracted) and for the corrigendum (50(4), 1517). The corrigendum page at Cambridge Core opened: it reports the coding error, names Table 1 of Study 1 and prints a new table; it announces no change of conclusion. The two reviews named in the note both list this paper in their Crossref references. Main article text not opened. Dependents line matches grep. Fixed in place: the corrigendum sentence reworded, because seven words in a row matched the source.", verdict: minor}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "reworded one bullet that sat too close to the abstract"
    - "red-team 2026-12-13 (second pass): Method sentence on the samples repeated a 10-word run from the abstract; reworded. Record, abstract and corrigendum record re-fetched at OpenAlex and Crossref."
redteam_fix_r1: {date: 2026-12-26, changed: "The corrigendum, which the note left unopened, was opened today at the publisher page and is now summarised (coding error in the Study 1 table of standard deviations and standard errors, corrected table printed); stale planned-claim wording in the dependents line replaced by the citing files."}
---
## Thesis
Showing people evidence against their views does not push them further into those views. Backlash is much rarer than a loose reading of the literature suggests.

## Method
Three survey experiments, abstract read via OpenAlex. Two used Mechanical Turk workers. The third used a sample built to represent the national population. The paper first defines backlash formally and states how to measure it. Crossref dates the article online in November 2018 and in print in October 2020, and lists a corrigendum (British Journal of Political Science 50(4), p. 1517, DOI 10.1017/s0007123419000024). The corrigendum page at Cambridge Core opened on 2026-12-26. The authors report a coding error behind Table 1, which lists the treatment conditions of Study 1 on gun control: the printed standard deviations were wrong, and so were the standard errors attached to them. The page prints a corrected table. It does not say that any conclusion changed. The abstract gives no participant counts.

## Key findings
- No evidence of backlash in any of the three experiments.
- This held even under conditions that theory says should favour backlash.
- The authors conclude that backlash is uncommon, contrary to a loose reading of the literature.

## Replication and critique
The finding matches [[wood-2019-elusive-backfire-effect]], from a different team. Both are folded into the review [[swire-thompson-2020-backfire-review]] and the perspective [[nyhan-2021-backfire-durability]]. Note the scope: this paper tests attitude backlash to persuasive information, a wider notion than belief backfire after a factual correction as in [[nyhan-2010-when-corrections-fail]]. No number in this note comes from Table 1. Take any Study 1 standard deviation or standard error from the corrected table, not from the article as first printed. OpenAlex does not flag a retraction.

## What it changes in the map
It widens the dead claim. Not only do fact checks rarely backfire; counter-attitudinal arguments in general rarely polarise the people who receive them.

## Cards that depend on it
Cited by, as of 2026-12-26 (grep of `map`, `cases`, `ledger`, `frontier`, `mind`): cards [[debunking]]; ledger claims [[backfire-effect]]; frontier files [[frontier-misinformation-and-correction]].
