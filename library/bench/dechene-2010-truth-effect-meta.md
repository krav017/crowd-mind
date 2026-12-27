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
- The opened abstract gives no pooled effect size. Size: not verified.

## Replication and critique
OpenAlex and Crossref list no retraction. The record shows online publication in December 2009 and print in May 2010. A search of OpenAlex returned later work on the same effect, including a 2021 longitudinal study, a 2021 systematic map and a 2026 meta-analysis in Nature Communications. The 2021 items were not opened, so their results are not reported here. The 2026 meta-analysis (Ye and colleagues, Nature Communications 17, DOI 10.1038/s41467-026-70041-x; abstract opened on OpenAlex on 2026-12-26; no note here) pooled 182 studies, 366 effect sizes and 31,184 participants. After correcting for small-study effects it reports a small effect, g = 0.37 (95% CI 0.30 to 0.44), with large heterogeneity within and between studies. That is the pooled size this note lacks, from a later and larger pool. The abstract describes the materials as trivia statements; whether readers could know the answers is not verified. That limit is addressed by Fazio, Brashier, Payne and Marsh (2015, Journal of Experimental Psychology: General, DOI 10.1037/xge0000098, abstract opened via OpenAlex on 2026-12-13, not yet in the library): repetition raised rated truth even for statements that contradicted what participants demonstrably knew. [[pfander-2025-news-judgements-meta]] shows that with real news, readers still separate true from false.

## What it changes in the map
It is the strongest counter-evidence to [[sperber-2010-epistemic-vigilance]]: familiarity can raise belief without any check on source or content. It explains why repeated slogans work.

## Cards that depend on it
As of 2026-12-26 these files cite the note: card [[epistemic-vigilance]]; frontier files [[frontier-misinformation-and-correction]], [[hypothesis-fresh-falsehood-discernment-gap]].
