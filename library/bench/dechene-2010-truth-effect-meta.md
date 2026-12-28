---
id: dechene-2010-truth-effect-meta
type: source-note
title: "The Truth About the Truth: A Meta-Analytic Review of the Truth Effect"
authors: ["Dechêne, Alice", "Stahl, Christoph", "Hansen, Jochim", "Wänke, Michaela"]
year: 2010
venue: "Personality and Social Psychology Review, 14(2), 238-257"
doi_or_url: 10.1177/1088868309352251
verified: true
verified_via: https://api.openalex.org/works/doi:10.1177/1088868309352251
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD. Full text of the 2026 meta-analysis (PMC13066098 through NCBI efetch): introduction gives d = 0.39 (0.32 to 0.47) to 0.50 (0.43 to 0.57), 102 effect sizes, by model and criterion; within-item studies excluded; risk of bias b = 0.12, -0.02 to 0.26, p = .104; headlines 0.17, statements 0.41, claims 0.47: all match. The four corrections asked for earlier are in. Deps line equals a fresh grep. wording_check offline and a 6-word check against the paper: 0 hits.", verdict: pass}
last_checked: 2026-12-27
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7. OpenAlex record and abstract of Ye and colleagues 2026 (10.1038/s41467-026-70041-x) opened: 182 studies, 366 effect sizes, 31,184 participants, g = 0.37 (0.30 to 0.44) after small-study correction, heterogeneity within and between studies, volume 17: all match. Abstract of this paper and of Fazio 2015 re-opened; neither the 2026 nor the 2015 paper has a note (grep). Deps line matches a grep of the repo. wording_check offline 0 hits.", verdict: pass}
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "The within-items criterion is the rise in rated truth from the first"
      after: "The within-items criterion is how much rated truth rises between the first"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the 2026 meta-analysis is summarised from its opened OpenAlex abstract (pooled size and heterogeneity); deps line lists citing files"}
librarian_twin_r4: {date: 2026-12-27, changed: "2026 pool: full text opened; split by item type, truth status, cues at first exposure and risk of bias added; map line now says how far slogans are covered; deps line lists the citing files"}
librarian_twin_r5: {date: 2026-12-27, changed: "the 2010 sizes added as the 2026 meta-analysis reports them; the 2026 pool now marked as between-items only; the null contrast by risk of bias added; deps line lists the citing files"}
---
## Thesis
A statement seen before is judged more likely to be true than a new one. Repetition alone does this. The authors pool the experiments on this truth effect and ask how large it is under two ways of measuring it.

## Method
A meta-analysis of 51 studies in which trivia statements were repeated and then rated for truth. It compares two criteria. The within-items criterion is how much rated truth rises between the first and second showing of the same statement. The between-items criterion is the gap between repeated statements and new ones rated at the same session. Moderators were tested for each.

## Key findings
- Repetition raised truth ratings under both criteria.
- The between-items effect was larger than the within-items effect.
- Several moderators acted differently on the two effects, which suggests two different comparison processes.
- The authors read the results through processing fluency: a repeated statement is easier to process, and ease is taken as a sign of truth.
- The opened abstract gives no pooled effect size, and the 2010 full text was not opened. The 2026 meta-analysis below reports this paper's sizes in its introduction: from d = 0.39 (95% interval 0.32 to 0.47) to d = 0.50 (0.43 to 0.57), over 102 effect sizes. The figure depends on the model (fixed or random effects) and on the criterion (within or between items).

## Replication and critique
OpenAlex and Crossref list no retraction. The record shows online publication in December 2009 and print in May 2010. A search of OpenAlex returned later work on the same effect, including a 2021 longitudinal study, a 2021 systematic map and a 2026 meta-analysis in Nature Communications. The 2021 items were not opened, so their results are not reported here. The 2026 meta-analysis (Ye and colleagues, Nature Communications 17, DOI 10.1038/s41467-026-70041-x; full text opened on 2026-12-27 through NCBI, PMC13066098; no note here) pooled 182 studies, 366 effect sizes and 31,184 participants. After correcting for small-study effects it reports a small effect, g = 0.37 (95% interval 0.30 to 0.44), with large heterogeneity within and between studies. This is a later and larger pool than the 2010 one, and it counts the between-items criterion only. The size depends on the material:
- plain statements: g = 0.41 (0.33 to 0.48, 309 effect sizes);
- news headlines: g = 0.17 (0.01 to 0.34, 43 effect sizes), reliably smaller than plain statements (p = .038);
- claims, meaning assertions that cannot be checked, such as opinions: g = 0.47 (0.20 to 0.73), on only 12 effect sizes.

Whether the statement was in fact true or false did not change the size. When people got a cue at first exposure that an item was false, repetition lowered its rated truth (g = -0.18, -0.33 to -0.03, 40 effect sizes). Of the 182 studies, 43 were rated at low risk of bias and 139 raised some concerns, mostly because they were not preregistered. The effect did not differ reliably between the two groups (b = 0.12, 95% interval -0.02 to 0.26, p = .104).

Back to the 2010 paper. The abstract describes the materials as trivia statements; whether readers could know the answers is not verified. That limit is addressed by Fazio, Brashier, Payne and Marsh (2015, Journal of Experimental Psychology: General, DOI 10.1037/xge0000098, abstract opened via OpenAlex on 2026-12-13, not yet in the library): repetition raised rated truth even for statements that contradicted what participants demonstrably knew. [[pfander-2025-news-judgements-meta]] shows that with real news, readers still separate true from false.

## What it changes in the map
It is the strongest counter-evidence to [[sperber-2010-epistemic-vigilance]]: familiarity can raise belief without any check on source or content. It offers a reason why repeated slogans can work. The direct evidence for slogan-like claims in the 2026 pool is thin, and for news headlines the effect is less than half the size it has for plain statements.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[bernays-engineering-consent]]`, `[[ellul-total-propaganda]]`, `[[epistemic-vigilance]]`, `[[misinformation-spread]]`, `[[propaganda]]`; claims: `[[mass-persuasion-is-easy]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[hypothesis-fresh-falsehood-discernment-gap]]`, `[[review]]`; other notes: `[[mercier-2020-not-born-yesterday]]`, `[[pfander-2025-news-judgements-meta]]`, `[[sperber-2010-epistemic-vigilance]]`.
