---
id: gurcay-2015-social-influence-estimation
type: source-note
title: "The Power of Social Influence on Estimation Accuracy"
authors: ["Gurcay, Burcu", "Mellers, Barbara A.", "Baron, Jonathan"]
year: 2015
venue: "Journal of Behavioral Decision Making, 28(3), 250-261"
doi_or_url: 10.1002/bdm.1843
verified: true
verified_via: https://api.openalex.org/works/doi:10.1002/bdm.1843
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: tetlock-forecasting
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref and OpenAlex re-fetched: metadata and dates match; no retraction flag. All findings are in the abstract; no numbers used. Group-level versus individual-level gain remains unchecked, as the note says."
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "Edited full-text section checked against the author-hosted PDF (2014 online version), opened 2026-12-13: Penn undergraduates; 16 questions from a pilot of 54; 92 to 96 per condition; II, GI and GG; chats of 8 to 10 for 90 seconds; accuracy as absolute percentage error; within-person gains on 75% of questions in both chat conditions and none in II (one-tailed Wilcoxon); Table 3 between-person comparison; Table 8 round-2 aggregate worse than the best round-1 individual on all questions; GG defined by the group median only as a pay rule. All match."
        - "Crossref authors Gurcay, Mellers, Baron. Note for the librarian: Mellers and Baron are also authors of mellers-2014-forecasting-tournament, so the two papers share a lab. independence_group is left empty; see the report."
  librarian_update:
    - date: 2026-12-13
      change: "independence_group set to tetlock-forecasting; reasoning added under Replication and critique. Status set to reviewed until the skeptic re-checks the new text."
  signoff_2:
    - verdict: minor
      date: 2026-12-13
      scope: "phase 5 reopen, skeptic re-check of the librarian update"
      checks:
        - "Crossref re-fetched for 10.1002/bdm.1843 (Gürçay, Mellers, Baron; JBDM 28(3) 250-261; online 3 November 2014, print July 2015; no updated-by) and 10.1177/0956797614524255 (13 authors including Mellers, Baron, Gurcay and Tetlock). The shared-lab statement holds: all three authors are on mellers-2014-forecasting-tournament. independence_group tetlock-forecasting is correct."
        - "OpenAlex abstract re-read (is_retracted false). Author PDF re-opened: Penn undergraduates, 16 of 54 pilot questions, groups of 8-10, 90-second chats, 92 to 96 per condition, II/GI/GG pay rules, 75% of questions improved within person in both chat conditions and none in II (one-tailed Wilcoxon), Table 8 group estimate worse than best round-1 individual on all questions. All match."
        - "No claim in the ledger counts this note as independent of the Mellers or Tetlock papers; exchange-after-first-estimates-helps does not count it as support."
      fixes:
        - "The example questions in Method repeated a 9-word run from the abstract; reworded."
---
## Thesis
Discussion after a private first estimate makes estimates better, not worse. The known group problems, herding and free riding, did not cancel the gain.

## Method
Experiment. Participants first estimated uncertain quantities alone, for example what fraction of deaths in the United States heart attacks cause, or how tall the world's tallest building is. In some conditions they then interacted with others online. Afterwards everyone gave a second private estimate. The authors compared accuracy, consensus and confidence, and fitted a simple model of how discussion moves estimates. Record and abstract opened via OpenAlex; authors, volume and pages cross-checked at https://api.crossref.org/works/10.1002/bdm.1843. Online release was November 2014; the issue is July 2015. Full text read on 2026-12-13 in the author-hosted copy at https://faculty.wharton.upenn.edu/wp-content/uploads/2015/07/2014---the-power-of-social-influence-on-estimation-accuracy.pdf (the 2014 online version). From it: University of Pennsylvania undergraduates; 16 questions chosen from a pilot of 54; three conditions of 92 to 96 people each: independent work paid for individual accuracy (II), online chat in groups of 8 to 10 paid for individual accuracy (GI), and the same chat paid for the accuracy of the group median (GG). Each chat lasted 90 seconds per question.

## Key findings
- Social interaction improved accuracy relative to independent estimates.
- Discussion also raised consensus.
- Level of the gain (full text): the reported tests are on individuals. Accuracy was scored per person as absolute percentage error, and Tables 2 and 3 compare median individual scores. Within people, second estimates beat first estimates on 75% of questions in both chat conditions and on none in the independent condition (one-tailed Wilcoxon tests). Between people, second estimates after chat beat the independent condition.
- The conclusion section describes the result as aggregate estimates of interacting groups beating aggregates of lone individuals, but no test of the group median against the independent-crowd median is reported in the tables read. The group median appears only as the pay rule in GG and in Table 8, where the round-2 group estimate was less accurate than the best round-1 individual on every question.
- Paying for group accuracy (GG) versus individual accuracy (GI) made no consistent difference.

## Replication and critique
No retraction in OpenAlex or Crossref. No direct replication found. The design matches the pattern in [[becker-2019-wisdom-partisan-crowds]] and [[jayles-2017-social-information]]: independent first answer, then exchange, then a private revision. It comes from a different lab and uses free discussion instead of numeric feedback. It conflicts with the usual reading of [[lorenz-2011-social-influence-wisdom]]; the authors note that Lorenz and colleagues used a log-ratio accuracy measure and different tests. Checked in the full text on 2026-12-13: the demonstrated gain is in individual accuracy, not in a tested group aggregate (see Key findings). It therefore shows that discussion makes members better, not that it makes the crowd's median better. Groups of 8 to 10 still did worse than their best member. Lab independence, checked 2026-12-13 against Crossref (https://api.crossref.org/works/10.1002/bdm.1843 and https://api.crossref.org/works/10.1177/0956797614524255): all three authors, Gürçay, Mellers and Baron, listed in the University of Pennsylvania psychology department, are also authors of [[mellers-2014-forecasting-tournament]], which belongs to the Penn forecasting group with Tetlock. The data differ (a lab estimation task versus a geopolitical forecasting tournament), but the lab is the same, so this note now carries independence_group tetlock-forecasting. It should not be counted as independent of the Mellers and Tetlock papers.

## What it changes in the map
A third lab finds that exchange after an independent first estimate helps individual estimates. The independence that matters is the independence of the first answer. Do not cite this paper for a gain in the crowd's aggregate; that was not tested in the tables read.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[wisdom-of-crowds]]`; claims: `[[crowd-wisdom-needs-independence]]`, `[[exchange-after-first-estimates-helps]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-exchange-helps-mean-hurts-vote]]`, `[[hypothesis-model-ensembles-share-errors]]`; other notes: `[[almaatouq-2022-initial-estimates]]`, `[[becker-2021-crowd-classification]]`.

Wisdom of crowds. Group discussion and deliberation. Delphi-style procedures.
