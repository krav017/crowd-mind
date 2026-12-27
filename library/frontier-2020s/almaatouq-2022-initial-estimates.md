---
id: almaatouq-2022-initial-estimates
type: source-note
title: "The distribution of initial estimates moderates the effect of social influence on the wisdom of the crowd"
authors: ["Almaatouq, Abdullah", "Rahimian, M. Amin", "Burton, Jason W.", "Alhajri, Abdulla"]
year: 2022
venue: "Scientific Reports, 12(1), 16546"
doi_or_url: 10.1038/s41598-022-20551-7
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41598-022-20551-7
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Diff against 81371a7. Open full text (PMC9530231) opened: references 9, 10, 14 and 16 are Lorenz 2011, Becker 2017, Gurcay 2015 and Becker 2019, the four reanalysed experiments; 2,885 people, 99 groups, 54 tasks. All four are held and verified notes, so the statement that the empirical part is not independent of them is right. The three ledger claims and cards that use this note are graded contested; none rests on it for a higher grade. Dependents line matches grep.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "The line that left overlap with library notes unverified is replaced: the open full text, opened today, names the four reanalysed experiments, all four are held notes, and the note now says its empirical part is not independent of them; dependents line regenerated."}
---
## Thesis
Studies disagree on whether social influence helps or harms crowd estimates. The authors argue the disagreement comes from looking at network shape alone. The effect of influence depends on network shape together with how the first, independent guesses are spread.

## Method
Three parts: mathematical analysis, numerical simulation, and a reanalysis of four existing experimental datasets with 2,885 human participants in total. The two variables of interest are how centralised the influence network is and the distribution of initial estimates. The abstract does not name the four datasets. The full text does (Europe PMC, PMC9530231, opened 2026-12-26; references 9, 10, 14 and 16): they are the experiments of [[lorenz-2011-social-influence-wisdom]], [[becker-2017-network-dynamics-wisdom]], [[gurcay-2015-social-influence-estimation]] and [[becker-2019-wisdom-partisan-crowds]]. Together they hold 99 independent groups and 54 estimation tasks. All four have notes here, so the empirical part of this paper is a reanalysis of data the library already counts and is not independent of those four notes.

## Key findings
- Crowd accuracy after interaction depends on the interaction between network centralisation and the distribution of initial estimates.
- Network structure alone does not predict whether influence helps.
- The authors say this joint view explains why earlier studies disagreed.
- The opened abstract reports no effect sizes.

## Replication and critique
OpenAlex and Crossref list no retraction or correction. A preprint with a different title exists on PsyArXiv and SSRN (2020). The paper adds no new experiment; it reuses data collected by others, so it is not independent of the studies it reanalyses. It is a pooled reanalysis, not a meta-analysis of a systematic search. It speaks to numeric estimation tasks. Sequential voting, where [[frey-2021-sequential-wisdom]] finds harm, is a different setting.

## What it changes in the map
It reconciles the harm found by [[lorenz-2011-social-influence-wisdom]] with the benefit found by [[becker-2017-network-dynamics-wisdom]]. The usable rule: ask who holds influence and which way the initial guesses lean before predicting whether talk improves a crowd.

## Cards that depend on it
Cited by, as of 2026-12-26 (grep of `map`, `cases`, `ledger`, `frontier`, `mind`): cards [[wisdom-of-crowds]]; ledger claims [[crowd-wisdom-needs-independence]], [[exchange-after-first-estimates-helps]]; frontier files [[frontier-collective-intelligence-and-forecasting]].
