---
id: kontalexi-2026-mean-vs-median
type: source-note
title: "Social influence and collective wisdom in sequential estimation"
authors: ["Kontalexi, Marina", "Gelastopoulos, Alexandros", "Analytis, Pantelis P."]
year: 2026
venue: "arXiv 2612.17048 (preprint)"
doi_or_url: https://arxiv.org/abs/2612.17048
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2612.17048
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: theory
independence_group: simoiu-wisdom-at-scale-dataset
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "arXiv API re-fetched (HTTPS): three authors, posted 10 December 2026, no journal reference. Mean-display convergence, median path dependence set by the copier share, 399 tasks, fast convergence with accuracy loss, and the exclusion fix all match the abstract. evidence_type theory accepted: the main results are proofs; the empirical test is stated as median-only."
librarian_fix_l5:
  date: 2026-12-20
  agent: librarian
  answers: "work/gate5/sweep-r6-g4.md F1-2 (Requests): name Simoiu 2019 as the data source; copying shares; 9 of 20 domains; event-forecast domains with Figure 7 values read by eye; shared independence group."
  opened:
    - "https://arxiv.org/html/2612.17048 (HTTP 200, 700,472 bytes; version 1, CC BY 4.0, dated 10 December 2026): abstract, introduction, sections 3 to 3.5, 4.3, code availability; Table 1; captions of Figures 7, 10, 12 and 13; appendix A.5 text."
    - "https://arxiv.org/html/2612.17048v1/media/WOC_error_per_c.png (HTTP 200, 1,378 x 1,168 px): Figure 7, read by eye, with the low-copying corner enlarged three times."
    - "https://export.arxiv.org/api/query?id_list=2612.17048 (HTTP 200): three authors, published and updated 2026-12-10, one version."
    - "Code link https://github.com/anonymousAuthor15/WoC_revisited.git named in the paper: not opened (GitHub returns HTTP 403 in this session)."
  changes:
    - "Method: data source named as the Simoiu and colleagues 2019 experiment (control and running-median arms, 20 numerical domains, 399 tasks, 99,662 answers); copying measure and its assumption; percentile score against control; domain-level weighted regression."
    - "Key findings: 9 of 20 domains, Figure 7 slope and p, 28.2% and -0.53, 151 of 399 tasks, low against high copying split, path dependence by start quality, copying range 15% to over 50%, the three event domains with Table 1 copying shares and Figure 7 differences read by eye."
    - "Replication and critique: not independent of simoiu-2019; copying share probably overstated, with the authors' robustness checks."
    - "independence_group set to simoiu-wisdom-at-scale-dataset, the same value as simoiu-2019-wisdom-at-scale."
    - "status verified to draft; reviewer_agent cleared."
  figure_readings: "Figure 7, social minus control percentile score, read by eye: domain 1 (Oscar predictions) about +0.08, domain 4 (business predictions) about +0.13, domain 5 (political predictions) about +0.04. The figure gives no interval per domain. Domain numbers matched to markers by their copying values in Table 1 (0.17, 0.20, 0.21)."
  not_confirmed:
    - "The analysis code and the underlying data (GitHub, not opened)."
    - "Which 10 domains section 3.3 pools for its low and high copying split: the text points to Figure 10, whose caption splits tasks, not domains, at a copying value of 0.3."
  wording_check: "Script check of the whole file against the arXiv HTML text: no run of 7 or more words shared apart from the title. No quotation used."
review_r6sign:
  date: 2026-12-20
  verdict: minor
  reviewer: skeptic
  opened:
    - "https://export.arxiv.org/api/query?id_list=2612.17048 (HTTP 200): title, Kontalexi, Gelastopoulos, Analytis; published and updated 2026-12-10; one version; no journal reference."
    - "https://arxiv.org/html/2612.17048 (HTTP 200, 700,472 bytes): version 1, CC BY 4.0. Read abstract, introduction data paragraph, footnotes 3 to 5, sections 3.1, 3.3, 3.4, 3.5, 4.2, 4.3, Table 1, captions of Figures 7 and 13, appendix A.5, A.8.2 and A.8.3 text."
    - "https://arxiv.org/html/2612.17048v1/media/WOC_error_per_c.png (HTTP 200, 247,559 bytes, 1,378 x 1,168 px): Figure 7 read by eye; the low-copying corner enlarged five times; marker centres located by pixel colour and converted with the axis ticks (108 px per 0.2 on y, zero at y 609; 172.3 px per 0.1 on x)."
  checked:
    - "Introduction: 20 domains, 399 tasks, 99,662 answers, split almost equally. Table 1: copying 0.17 to 0.64; 19 domains of 20 and the movie-rating domain of 19; control 100 to 121, social 124 to 145; domains 1, 4, 5 are Oscar, business and political predictions at 0.17, 0.20, 0.21. Footnote 4: exact matches, first three excluded. Footnote 3 and A.8.2: equal answer counted as a copy; two other approaches, result robust. Section 3.1: percentile score defined against control respondents; within-task difference; domain WLS; copying from about 15% (Oscars) to over 50% (historical dates). Section 3.3: 9 of 20 improved, 11 worse; low-copying 10 domains no loss, high-copying 10 a clear loss; 28.2%; -0.53. Figure 7 caption: slope -0.44, p about 0.016. Figure 13 caption: 151 tasks (37.8%). A.8.3: leave-one-domain-out holds. A.5: p = 3.6 x 10^-3. Section 3.4: about 61 answers under 20% copying, under 20 steps near or above 50%. Section 3.5: start quality matters in the median arm, not in control. Section 4.2: corrected median only marginally worse than the control median in fitted simulations. Section 4.3: copying assumed independent of belief; selective copying could help."
    - "Figure 7 by eye and by pixel position: domain 1 at copying 0.166, difference +0.079; domain 4 at 0.201, +0.136; domain 5 at 0.211, +0.041; domain 3 (calories, 0.20) +0.026; domain 2 (Amazon prices, 0.19) -0.03. The note's +0.08, +0.13 and +0.04 hold within the reading error; all three event domains sit above zero whichever of the two 0.20 markers is domain 4."
    - "Own words: no run of 7 or more tokens shared with the HTML text apart from the title (script, whole file). No quotation."
    - "evidence_type theory (main results are proofs; the data test reanalyses Simoiu 2019), access open, independence_group simoiu-wisdom-at-scale-dataset shared with simoiu-2019-wisdom-at-scale: correct."
  fixes:
    - "Key findings, event-forecast bullet: 'three of the four lowest-copying domains' became 'three of the five'. Table 1 lists the four lowest as domains 1 to 4 (0.17, 0.19, 0.20, 0.20); domain 5 (0.21) is fifth. Count corrected from the opened table."
    - "What it changes in the map: 'chance-of-event questions drew the least copying' became 'were among the lowest-copying domains'; two non-event domains (Amazon prices 0.19, calories 0.20) copied less than political predictions (0.21). Narrowing word change."
---
## Thesis
Whether showing people earlier answers harms a crowd depends on which summary they see. A running mean is safe in the model; a running median can lock the crowd onto a poor answer, and the risk grows with the share of people who copy it.

## Method
- **Model.** Each person mixes a private belief with a displayed summary of earlier answers, under any continuous mixing rule. The authors prove results for a shown mean and a shown median (section 2).
- **Data.** No new experiment. The test of the median predictions reanalyses the experiment of [[simoiu-2019-wisdom-at-scale]]: its control arm (no information) and its consensus arm, which showed the running median. Only the 20 domains with numerical answers are used: 399 tasks (19 domains of 20, one movie-rating domain of 19) and 99,662 answers, split about evenly between the two arms (introduction; Table 1). About 100 to 121 control and 124 to 145 median-arm respondents per question, by domain (Table 1).
- **Copying.** The copying share of a domain is the share of median-arm respondents whose answer exactly equals the median they were shown, leaving out the first three, who saw nothing. An answer equal to the median is always counted as a copy, so the share may be too high; appendix A.8.2 re-runs the test two other ways (section 3, footnotes 3 and 4).
- **Outcome.** Percentile score: the share of control respondents whose answer was further from the truth than the crowd median. The effect of the display is the within-task difference, median arm minus control, averaged per domain. Domain-level weighted least squares with copying as the predictor (section 3.1).
- Version read: arXiv HTML version 1, 10 December 2026, CC BY 4.0. Not peer reviewed.

## Key findings
From the arXiv HTML; figure values marked where read by eye.
- **Proofs.** With a shown mean the process settles on one equilibrium and the crowd does no worse than with independent answers. With a shown median the end point depends on the path, inside a range whose width depends only on the copying share (abstract; section 2).
- **Copying varied.** From about 15% for Oscar predictions to more than 50% for dates of historical events (section 3.1). Table 1 prints shares from 0.17 to 0.64.
- **Display against control, by domain.** The shown median did slightly better than control in 9 of 20 domains and worse in 11 (section 3.3). Across tasks it beat the control median in 151 of 399 (37.8%) (Figure 13 caption). The gap fell as copying rose: slope -0.44, p about 0.016 (Figure 7 caption); copying explained 28.2% of the variation, and its correlation with the gap was -0.53 (section 3.3). The authors report no loss when the low-copying half is pooled and a clear loss in the high-copying half (section 3.3). Leave-one-domain-out runs kept the result (A.8.3).
- **Overall** (appendix A.5). Pooled over tasks, the median arm scored significantly below control (p = 3.6 x 10^-3), in line with the original paper.
- **Bad starts.** Tasks whose first three answers were poor did worse under the shown median, more so where copying was high; the control arm did not depend on the start (section 3.5).
- **Convergence.** Higher copying went with faster settling of the running median: on average after about 61 answers in domains where under 20% copied, and in fewer than 20 steps where about half or more copied (section 3.4, Figure 8).
- **The three event-forecast domains.** Three of the 20 domains ask for the chance of a future event: Oscar predictions (domain 1, copying 0.17), business predictions (domain 4, 0.20) and political predictions (domain 5, 0.21), three of the five lowest-copying domains (Table 1). Read by eye from Figure 7, the median arm scored above control in all three: about +0.08, +0.13 and +0.04 in percentile score. These are point readings from a plot, with no interval per domain and no test by the authors.
- **Proposed fix.** Leave out of the displayed median the answers of people who simply copied it. In simulations fitted to each domain, the corrected median did only slightly worse than the control median (section 4.2).

## Replication and critique
- Preprint, version 1, not peer reviewed. No comment or reply found (arXiv API, 2026-12-20).
- Not an independent test of social influence: it reuses the data of [[simoiu-2019-wisdom-at-scale]] and shares that note's independence group. The two notes count as one line of evidence.
- The copying share counts every answer equal to the shown median as a copy, which can inflate it; the authors report that two alternative estimates leave the result in place (A.8.2).
- With 20 domains, the regression rests on 20 points. The domain effects in Figure 7 have no intervals.
- The authors note their model assumes copying is unrelated to a person's own belief; if better-informed people copy less, social influence could help, which may explain the 9 improved domains (section 4.3).
- Code is said to be on GitHub; not opened here.
- Offers a mechanism for the harm in [[frey-2021-sequential-wisdom]] and for the mixed results of [[lorenz-2011-social-influence-wisdom]] against [[jayles-2017-social-information]] and [[becker-2017-network-dynamics-wisdom]].

## What it changes in the map
Which statistic is shown matters as much as whether one is shown. A shown median does harm mainly where many people copy it. In the one data set tested, chance-of-event questions were among the lowest-copying domains, and there the shown median scored slightly above control by figure reading.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[wisdom-of-crowds]]`; claims: `[[crowd-wisdom-needs-independence]]`, `[[exchange-after-first-estimates-helps]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-blind-first-forecast-gain]]`, `[[hypothesis-exchange-helps-mean-hurts-vote]]`, `[[hypothesis-model-ensembles-share-errors]]`, `[[review]]`; mind: `[[05-forecasting-protocol]]`, `[[write-a-forecast]]`; methods: `[[forecasting]]`; other notes: `[[simoiu-2019-wisdom-at-scale]]`.

Wisdom of crowds. Social influence on estimates. Frontier file hypothesis-exchange-helps-mean-hurts-vote.
