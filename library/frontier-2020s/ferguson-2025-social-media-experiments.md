---
id: ferguson-2025-social-media-experiments
type: source-note
title: "Do social media experiments prove a link with mental health: A methodological and meta-analytic review"
authors: ["Ferguson, Christopher J."]
year: 2025
venue: "Psychology of Popular Media, 14(2), 201-206"
doi_or_url: 10.1037/ppm0000541
verified: true
verified_via: https://api.crossref.org/works/10.1037/ppm0000541
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: meta-analysis
independence_group: 
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-26
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'No page: link-only change; each DOI in the sentence was matched to the doi_or_url field of the linked note.'
  changed:
  - 'Appendix A (absence-triage-T1): study named by DOI now linked to its note; no fact changed.'
librarian_wording_p8: {date: 2026-12-26, runs: 1, change: "cross-source check (R5): one body sentence shared a run with the text of another library source; reworded, no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Link-only change: DOIs matched to the doi_or_url of thrul-2025 and lemahieu-2025; numbers unchanged (d = -0.175, d = 0.156, 10 studies, N = 4,674).", verdict: pass}
skeptic_resign_r5_p8: {date: 2026-12-26, checked: "git diff 40ce78d: one Thesis sentence reworded. Old and new say the same thing (the causal claim about adolescents and less social media time). Then the abstract was opened to decide the sentence: https://api.openalex.org/works/doi:10.1037/ppm0000541 (200, not retracted) serves an abstract today; https://api.crossref.org/works/10.1037/ppm0000541 (200) serves none and lists the correction 10.1037/ppm0000586. wording_check --offline --notes: 0 prose hits, 0 quote-rule hits; --cross: 0 prose hits.", verdict: fail, reasons: ["Method says Crossref and OpenAlex hold no abstract. OpenAlex serves the abstract today, so the absence line is contradicted by an opened page and the note still rests on two critics' descriptions.", "Thesis, the sentence reworded today: the opened abstract speaks of users' mental well-being and of whether these designs can answer causal questions. It does not name adolescents. The word has no opened page behind it (W44).", "Replication and critique says the content of the correction was not read. The abstract now carries the correction notice: an erratum reported online on 3 February 2025; several sample and effect sizes were wrong in the original data set; the notice calls the errors minor and says direction and conclusion are unchanged.", "Abstract findings missing from Key findings: demand-characteristic weakness in all studies, large between-study heterogeneity, higher effect sizes in studies with citation bias. Exact corrections in work/recheck-r4-part1-fails.md. Status stays draft; the rewording itself changed no meaning."]}
---
## Thesis
Experiments that change people's social media use do not show a reliable effect on mental health. So they cannot carry the causal claim that adolescents' mental health would get better if they spent less time on social media.

## Method
A single-author meta-analysis of experiments, with a review of their design weaknesses. The record was opened at Crossref; it gives print publication in April 2025, and the linked correction notice cites the article as 2024, its online year. The publisher's abstract could not be opened (the APA page blocked the request, and Crossref and OpenAlex hold no abstract). The findings below are therefore taken from two opened pages that describe the paper: the abstract of a reanalysis by Thrul and colleagues and the text of [[haidt-2026-social-media-harm]]. Both are critics. A second attempt on 2026-12-13 also found no abstract (Semantic Scholar holds none). The direction of the sign of d in the original paper was not confirmed.

## Key findings
- 27 experimental studies were pooled (Thrul abstract; Haidt and Rausch chapter).
- The pooled effect was d = 0.088, with an interval from -0.018 to 0.197 that includes zero (as reported by Haidt and Rausch).
- The author concluded that the effect was not statistically different from zero.

## Replication and critique
A publisher correction exists (doi 10.1037/ppm0000586, Crossref record opened; its content was not read). [[thrul-2025-reanalysis-abstinence-length]] reanalysed the posted data. They dropped seven studies that were not reduction or abstinence interventions. Interventions shorter than one week made mental health worse (d = -0.175); those of one week or more improved it (d = 0.156). Haidt and Rausch add that mixing short and long studies, and broad and clinical outcomes, hides an effect. On the other side, a preregistered meta-analysis of abstinence studies, [[lemahieu-2025-social-media-abstinence]] (10 studies, N = 4,674), found no significant effect on affect or life satisfaction and no effect of duration. An SSRN commentary by Rausch and Haidt (doi 10.2139/ssrn.5224958, authorship confirmed at OpenAlex) argues the paper should not inform the debate; its text was not opened, and it comes from the same critics as the chapter above. The experimental evidence is still disputed.

## What it changes in the map
It shows that the answer from experiments depends on which studies are pooled and how long they ran. Grade the causal claim as contested, and note the under-one-week reversal.

## Cards that depend on it
Social media and adolescent mental health. Digital detox and reduction experiments. Withdrawal effects in short abstinence studies. Garden of forking paths in meta-analysis.
