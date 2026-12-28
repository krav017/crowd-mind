---
id: hagger-2010-ego-depletion-meta-analysis
type: source-note
title: "Ego depletion and the strength model of self-control: A meta-analysis"
authors: ["Hagger, Martin S.", "Wood, Chantelle", "Stiff, Chris", "Chatzisarantis, Nikos L. D."]
year: 2010
venue: "Psychological Bulletin, 136(4), 495-525"
doi_or_url: 10.1037/a0019486
verified: true
verified_via: https://api.openalex.org/works/doi:10.1037/a0019486
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: meta-analysis
independence_group: hagger-ego-depletion
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added pooled d = 0.62 with its traceable source, and the Carter and McCullough 2014 bias reanalysis"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the two later multi-site tests held in the library (vohs-2021, dang-2021) added with their estimates; deps line lists the claim and methods guide that cite the note"}
redteam_refix_r1: {date: 2026-12-27, changed: "Replication and critique: Dang and colleagues 2025 (14 samples, 2,078 participants, d = 0.31 to 0.35 with a long, demanding first task) added from its opened abstract; the far-below statement limited to the three estimates of 2016 and 2021"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Full diff against ebc3b01, note read whole. Dang 2025 abstract opened today (14 samples, 2,078 people, d = 0.31 to 0.35, no heterogeneity); Carter and McCullough 2014 abstract opened (0.62). vohs-2021 (36 labs, 3,531 people, 0.06 and 0.08) and dang-2021 (12 labs, 1,775 people, 0.10 and 0.16) compared with their held notes.", verdict: pass}
librarian_twin_r1: {date: 2026-12-27, changed: "Replication and critique: the Dang 2025 passage now rests on its open full text (author copy at HAL): both estimates with their intervals and control tasks, and which of the 14 samples were preregistered; the 36-lab project is marked as sharing two authors with this paper; the 0.16 figure of the 12-lab study is tied to reaction time; deps line re-dated"}
librarian_twin_r2: {date: 2026-12-27, changed: "Replication and critique: the 2025 study's d = 0.31 contrast is now tied to the ten samples that ran the short control task, none of it preregistered (HAL full text, pp. 3 and 5, opened today)"}
skeptic_twin_r2: {date: 2026-12-27, checked: "git diff against 90ee892 and HEAD~1. Dang 2025 full text opened today at HAL: ten of 14 samples ran the short control task and none of those groups was in a registered plan (Table 1, p. 5; pp. 3, 5); first sample plus four laboratories preregistered, nine samples not; both estimates, intervals and I2 match Table 2 (p. 6); no pooled figure for the registered samples in the main text. 2021 full text (PMC8186735, through NCBI): 0.10 for errors and 0.16 for reaction time after the exclusion. Crossref author lists compared by script: Hagger and Chatzisarantis are on the 36-lab paper. Deps line matches a grep.", verdict: pass}
o3_p8: {date: 2026-12-27, added: [dang-2025-revisiting-ego-depletion], changed: "Replication and critique: the 2025 study is linked as a held note; the no-pooled-figure line limited to the article text, with the supplement and OSF files named as unopened"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read; the two changed sentences of Replication and critique against the dang-2025 note and the paper, and the unchanged figures on the same line read again. Dang 2025 full text fetched again today from HAL (hal-05355563v1) and read at p. 2 (first tasks under ten minutes), pp. 3 and 5 (four steps, which were registered), Table 1 (my sums: 815, 800, 463; five registered samples 551 of 1,615; short contrast 482 against 463), Table 2 p. 6 (0.35, 0.31, 0.01, intervals, I2 = 0), Table 3 p. 7 (0.19, 0.81, 0.39, 1.38), p. 7 (no moderation in five samples), p. 9 (visual load); OpenAlex W4415250348 (not retracted, 8 citing works, titles read: no outside repeat of the task pair); Crossref author lists compared by script (eight shared with dang-2021, Zerhouni alone with hagger-2016, none with vohs-2021). Impact bullets cured: link in place of the inline citation; the no-pooled-figure line limited to the article text with supplement and OSF files named as unopened. 2,078 stands here as the study total, with both contrasts and the registration split set out after it. Whole file: grade words agree with today's claims; no no-note line left about the 2025 paper. wording_check offline cross: 0 hits. Fixed in place, mechanical: the deps line gains the new claim, which names this note in its body as history.", verdict: minor}
---
## Thesis
Pooling the published experiments, self-control exertion reliably weakens later self-control. The authors saw this as early support for the strength model.

## Method
A meta-analysis of 83 studies, abstract read via OpenAlex. It tested the depletion effect on task performance, related outcomes such as effort and fatigue, rival explanations, and moderators. The abstract does not give the pooled effect size, so it is not recorded here.

## Key findings
- Depletion had a significant pooled effect on performance in self-control tasks.
- Significant effects on effort, perceived difficulty, negative mood, subjective fatigue and blood glucose.
- Little variation across types of task or across labs.
- Moderators included length of the depleting task and the gap between tasks.
- Incentives, self-control training and glucose improved performance in depleted people.
- The authors note that motivation and fatigue remain rival explanations.

## Replication and critique
The pooled estimate was d = 0.62, a medium effect; that figure is not in this paper's abstract and is taken from the abstract of Carter and McCullough (2014, Frontiers in Psychology, DOI 10.3389/fpsyg.2014.00823, opened at https://api.openalex.org/works/doi:10.3389/fpsyg.2014.00823), who reanalysed the same data, found very strong signs of publication bias and a corrected effect no different from zero. This analysis pooled published studies without strong correction for selective publication. [[carter-2015-depletion-meta-analysis]] reanalysed the literature with bias-sensitive methods and found very little evidence of a real effect. The same first author then led a preregistered 23-lab replication that found d = 0.04: [[hagger-2016-ego-depletion-rrr]]. So the lead author of the supporting meta-analysis also produced one of the strongest opposing results. Two later preregistered multi-site tests used other tasks. [[vohs-2021-ego-depletion-multisite]], with 36 laboratories and 3,531 participants, found d = 0.06 in its confirmatory test, not significant; an exploratory analysis of the full sample gave d = 0.08. Hagger and Chatzisarantis, authors here, are among its authors too, so it is not a separate team from the 2016 report. [[dang-2021-ego-depletion-multilab]], with 12 laboratories and 1,775 participants, found d = 0.10, small and significant. After dropping participants who may have answered at random it stayed at 0.10 for errors and rose to 0.16 for reaction time (full text, PMC8186735, opened on 2026-12-27). The three estimates from 2016 and 2021 are far below the d = 0.62 pooled here. A newer multi-lab study finds more. Dang and colleagues (2025; [[dang-2025-revisiting-ego-depletion]]) argue that the first task has to be hard and long enough. They used an antisaccade task of 30 to 40 minutes and then a Go/No-Go task, in 14 samples with 2,078 participants. The effect was d = 0.35 (95% interval 0.25 to 0.45) against an equally long easy task and d = 0.31 (0.18 to 0.44) against a short one, with no measured variation between samples (I² = 0; Table 2, p. 6). That is about half the figure pooled here. Preregistration covers part of it. By the paper's account the first sample and the four laboratories that repeated it were preregistered; the other nine samples were not (pp. 3, 5). The d = 0.31 contrast is thinner: only ten samples ran the short task, and none of those groups was part of a registered plan (Table 1, p. 5; pp. 3, 5). The article text prints no pooled figure for the five registered samples alone; the supplement and the OSF files were not opened. Its first author also led [[dang-2021-ego-depletion-multilab]], so the two are one team. OpenAlex does not flag a retraction.

## What it changes in the map
It is the main supporting source for ego depletion and a case study in how a meta-analysis of a biased literature can mislead. Pair it with the preregistered tests whenever it is cited.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[ego-depletion]]`, `[[mental-effort-lowers-later-self-control]]`; methods: `[[evidence-literacy]]`; other notes: `[[baumeister-1998-ego-depletion]]`, `[[carter-2015-depletion-meta-analysis]]`, `[[dang-2021-ego-depletion-multilab]]`, `[[dang-2025-revisiting-ego-depletion]]`, `[[hagger-2016-ego-depletion-rrr]]`, `[[vohs-2021-ego-depletion-multisite]]`.
