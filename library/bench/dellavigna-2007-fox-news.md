---
id: dellavigna-2007-fox-news
type: source-note
title: "The Fox News Effect: Media Bias and Voting"
authors: ["DellaVigna, Stefano", "Kaplan, Ethan"]
year: 2007
venue: "The Quarterly Journal of Economics"
doi_or_url: 10.1162/qjec.122.3.1187
verified: true
verified_via: https://api.openalex.org/works/doi:10.1162/qjec.122.3.1187
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "reworded a finding that tracked the abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "Towns whose cable line-up gained Fox News by 2000 moved toward the"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: fail
  checked: "The reworded sentences are faithful: meaning, numbers and links unchanged against the diff. The note is held back for an older line."
  reasons:
    - "Key findings, the bullet on the gain of 0.4 to 0.7 points, shares a run of 10 tokens with the abstract and differs from the abstract's sentence by two words. It is older than this batch. The sweep left it out because its label list counts 'to', 'of' and 'and' as statistic labels. The bullet keeps the abstract's subject, verb and figures in the same order, so it is the source's wording, not a number string. Reword and resubmit."
librarian_wording_r6b:
  date: 2026-12-19
  agent: librarian
  check: "Each pair rewords one sentence that shared a run of 7 or more tokens with the OpenAlex abstract. No number, name, scope or meaning was changed. Abstract re-fetched from OpenAlex on 2026-12-19 and the run check re-run."
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- In towns that carried Fox News the Republican gain was between 0.4 and 0.7 percentage points."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://api.openalex.org/works/doi:10.1162/qjec.122.3.1187 (200)"
    - "https://api.crossref.org/works/10.1162/qjec.122.3.1187 (200)"
    - "https://api.openalex.org/works/doi:10.1257/aer.20160812 (200)"
  checked:
    - "Record: OpenAlex (verified_via) and Crossref match title, two authors, QJE 122(3), 1187-1234, 2007; is_retracted false; closed access, so paywalled is right."
    - "Reworded Key findings line (r6b): 0.4 to 0.7 percentage points in towns that carried Fox News, as in the before-line and the abstract. Reworded Thesis line (r6): same meaning."
    - "Held run from review_wording_r6 (10 tokens in the 0.4 to 0.7 bullet) is broken. 7-word run check of the body (quoted spans removed) against the OpenAlex and Crossref abstracts re-fetched today: no run of 7 or more; longest is the 6-token date span in Method."
    - "Martin and Yurukoglu figures (0.3 points, 2.5 more minutes a week) re-checked on their OpenAlex abstract: match."
    - "evidence_type primary-study: right."
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the Kalla sentence now carries that note's scope, United States general elections; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read. Kalla and Broockman abstract opened on OpenAlex (10.1017/S0003055417000363): campaign contact and advertising, general elections, Americans' candidate choice, best estimate zero, average effect zero in the 40 earlier and the nine new field experiments: the changed sentence matches in scope and direction. This paper's own abstract re-opened: 20 percent of towns, 9,256 towns, 0.4 to 0.7 points, 3 to 28 percent. Deps line compared with a grep of the repo.", verdict: pass}
---
## Thesis
A slanted news channel can shift votes. Towns whose cable line-up gained Fox News by 2000 moved toward the Republican candidate compared with towns where it had not.

## Method
An observational natural experiment. Between October 1996 and November 2000 Fox News was added to cable systems in 20% of United States towns. The authors argue that, given controls, which towns got it was largely idiosyncratic. They compare changes in presidential vote share from 1996 to 2000 across 9,256 towns, and also examine turnout and Senate votes.

## Key findings
- In towns that carried Fox News the Republican gain was between 0.4 and 0.7 percentage points.
- Fox News also affected turnout and the Republican Senate vote share.
- The implied persuasion rate is between 3% and 28% of viewers. The figure depends on how the audience is measured.
- The authors leave open whether the effect is temporary learning or lasting persuasion.

## Replication and critique
OpenAlex lists no retraction. A different team using a different instrument, cable channel position, also found an effect: Martin and Yurukoglu (2017, DOI 10.1257/aer.20160812, abstract read on OpenAlex) estimate a 0.3 point gain in Republican vote share among viewers induced to watch 2.5 more minutes a week. So the direction is independently confirmed. Limits: the design is not randomised and rests on entry being as good as random. The 3 to 28% range is wide. The town-level effect is under one percentage point. Field experiments on campaign contact and advertising in United States general elections find average effects of about zero, see [[kalla-2018-minimal-persuasive-effects]].

## What it changes in the map
It is opposing evidence to a blanket "media cannot persuade". Sustained exposure to a slanted source over years moves vote share by a fraction of a point. That is real, and decisive only in close races. It is not easy mass persuasion.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[agenda-setting]]`, `[[bernays-engineering-consent]]`, `[[epistemic-vigilance]]`, `[[lippmann-pseudo-environment]]`, `[[propaganda]]`; claims: `[[mass-persuasion-is-easy]]`; cases: `[[ira-troll-farm-2016]]`; frontier: `[[frontier-misinformation-and-correction]]`; other notes: `[[kalla-2018-minimal-persuasive-effects]]`, `[[mercier-2017-how-gullible]]`, `[[mercier-2020-not-born-yesterday]]`.
