---
id: dang-2021-ego-depletion-multilab
type: source-note
title: "A Multilab Replication of the Ego Depletion Effect"
authors: ["Dang, Junhua", "Barker, Paul", "Baumert, Anna", "and 33 further authors listed in Crossref"]
year: 2021
venue: "Social Psychological and Personality Science, 12(1), 14-24"
doi_or_url: 10.1177/1948550619887702
verified: true
verified_via: https://api.openalex.org/works/doi:10.1177/1948550619887702
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: replication
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "none; record re-fetched and abstract compared with the note"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
librarian_twin_r1: {date: 2026-12-27, changed: "Replication and critique and map line: the same first author's 2025 study added from its abstract and open full text, with intervals, control tasks and which samples were preregistered; authors shared with that study and with the two opposing projects named; Key findings: the 0.16 figure tied to reaction time and the replicated experiment to the same first author, from the PMC full text opened today; deps line lists citing files"}
librarian_twin_r2: {date: 2026-12-27, changed: "Replication and critique: the 2025 study's contrast with the short control task, and its finding that the two control groups did not differ, are now tied to the ten samples that ran the short task, none of it preregistered (HAL full text, pp. 3 and 5, opened today)"}
skeptic_twin_r2: {date: 2026-12-27, checked: "git diff against 90ee892 and HEAD~1. Dang 2025 full text opened today at HAL: Table 1 (p. 5) has ten samples with a short control group, 463 people; Steps 1 and 2 preregistered, Steps 3 and 4 not, and the short groups of two Step 2 laboratories outside the registered plan (pp. 3, 5); Table 2 (p. 6) 0.35 (0.25 to 0.45), 0.31 (0.18 to 0.44), control groups 0.01, I2 0; Table 3 (p. 7); visual load (p. 9); under ten minutes (p. 2). 2021 full text (PMC8186735, through NCBI): 0.16 is reaction time (0.05 to 0.26), errors 0.10 (0.00 to 0.21), exclusion not preregistered, g = 0.48. Crossref author lists compared by script: 4, 2 and 8 shared names, as stated. Titles of the 8 citing works read: no repeat. Deps line matches a grep.", verdict: pass}
---
## Thesis
A multi-lab replication finds a small but real depletion effect when depletion is induced with a Stroop task and measured on an antisaccade task.

## Method
A preregistered multi-lab replication of one earlier preregistered experiment, abstract read via OpenAlex. Crossref lists 36 authors and an online date of April 2020; the issue is dated January 2021. Twelve laboratories in several countries took part, with 1,775 participants.

## Key findings
- Pooled effect: d = 0.10, small and significant.
- After dropping participants who may have answered at random on the outcome task: d = 0.16. The full text (PMC8186735, opened on 2026-12-27) shows that this figure is for reaction time (95% interval 0.05 to 0.26). For the error rate, the primary outcome, the effect stayed at d = 0.10 (0.00 to 0.21). This exclusion was not preregistered.
- The experiment being replicated had reported a medium effect, so the replication shrank it. It was by the same first author (Dang and colleagues 2017, g = 0.48 as given in the full text).

## Replication and critique
With the 2025 study below, this is the best evidence on the supporting side. Read it with care. The effect is a fraction of what the early literature claimed in [[hagger-2010-ego-depletion-meta-analysis]]. It is close to the exploratory full-sample estimate of d = 0.08 in [[vohs-2021-ego-depletion-multisite]], whose confirmatory test was null. [[hagger-2016-ego-depletion-rrr]] found d = 0.04. A small drop in performance after a hard task also fits plain fatigue or boredom and does not show a depletable resource. Four of the 36 authors here are also on the 2016 report (Dewitte, Lange, Stamos, Zerhouni) and two on the 36-lab project (De Cristofaro, Giacomantonio; Crossref author lists, opened on 2026-12-27). The first authors differ, so the overlap is stated here and not set as an independence link.

A later study by the same first author finds more. Dang and colleagues (2025, Journal of Pacific Rim Psychology 19, DOI 10.1177/18344909251386084; abstract on OpenAlex and full text in the author copy at https://hal.science/hal-05355563, both opened on 2026-12-27; no note here) argue that the first task has to be hard and long, and that most first tasks in the three earlier multi-lab projects took under ten minutes (p. 2). The 2021 paper says the same of its own task and of the 2016 report (Discussion, PMC8186735). The 2025 team used an antisaccade task of 30 to 40 minutes and then a Go/No-Go task, in 14 samples with 2,078 participants. People made more errors on No-Go trials after the hard task: d = 0.35 (95% interval 0.25 to 0.45) against an equally long easy task, and d = 0.31 (0.18 to 0.44) against a short one, with I² = 0 (Table 2, p. 6). The two control groups did not differ, which speaks against plain time on task as the cause. By the paper's account the first sample and the four laboratories that repeated it were preregistered; the other nine samples were not (pp. 3, 5). That split is for the contrast with the long easy task, which every sample ran. Only ten samples also ran the short one (Table 1, p. 5), and none of those short-task groups was part of a registered plan (pp. 3, 5). So d = 0.31, and the finding that the two control groups did not differ, rest on ten samples and on no registered comparison. The paper gives no pooled figure for the registered samples alone, and the registration files were not opened. The hard group also rated its task as more tiring and more frustrating (Table 3, p. 7), so fatigue stays a rival account, and the authors grant that visual load may drive part of the effect (p. 9). Eight authors are on both Dang papers, so the two are one team, not two confirmations. No independent repeat was found (searched 2026-12-27: the titles of the 8 works OpenAlex lists as citing it). OpenAlex does not flag a retraction.

## What it changes in the map
It keeps the ledger honest: the popular strong claim is dead, but a small after-effect of sustained mental effort has not been ruled out. Size matters more than existence, and the size may turn on the first task: about 0.10 with the short one used here, about a third of a standard deviation with a long, hard one.

## Cards that depend on it
As of 2026-12-27 these files cite the note: claim [[ego-depletion]]; methods guide [[evidence-literacy]]. No card cites it.
