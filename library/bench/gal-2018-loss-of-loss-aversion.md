---
id: gal-2018-loss-of-loss-aversion
type: source-note
title: "The Loss of Loss Aversion: Will It Loom Larger Than Its Gain?"
authors: ["Gal, David", "Rucker, Derek D."]
year: 2018
venue: "Journal of Consumer Psychology, 28(3), 497-516"
doi_or_url: 10.1002/jcpy.1047
verified: true
verified_via: https://api.openalex.org/works/doi:10.1002/jcpy.1047
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: critique
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  redteam:
    - "red-team 2026-12-13: minor: 'classic demonstrations can be explained by other processes' was attributed to the authors but is not in the opened abstract; replaced with what the abstract and the Mrkva abstract show"
redteam_fix_r1: {date: 2026-12-26, changed: "carry-back: one sentence added in Replication and critique for the held replication ruggeri-2020, from that note; deps line lists citing files"}
redteam_refix_r1: {date: 2026-12-27, changed: "Replication and critique: the two commentaries and the reply from the same journal issue added from their opened abstracts; walasek-2024 added from its note; the 2025 re-analysis of the Brown data added with its authors named as on the critical side; the dispute is now described as one of scope and size"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Full diff against ebc3b01, note read whole. OpenAlex abstracts opened today for 10.1002/jcpy.1044, .1045, .1046 and .1047 and for 10.1016/j.joep.2024.102740 (1.31, interval 1.10 to 1.53); IDEAS abstract of 10.1016/j.joep.2025.102801 (84 papers, about 1.07); volume and pages on Crossref. Statements on the held notes (mrkva, brown, yechiam-2019, zeif, ruggeri, walasek) compared with those notes. No prose run of 7 words.", verdict: pass}
---
## Thesis
Loss aversion is treated as a general law, but the evidence does not show that losses are, on balance, more impactful than gains. The belief persists for reasons that have more to do with how scientific ideas stick than with the data.

## Method
Narrative review and critique in four parts, as laid out in the abstract: what the construct means, a re-reading of the evidence offered for it, an account of why the idea stays popular, and a proposal for a contextual view of when losses or gains matter more. No new data and no meta-analysis. Record and abstract opened via OpenAlex.

## Key findings
- The authors conclude that current evidence does not support a general tendency for losses to outweigh gains.
- The abstract does not say which rival processes the authors prefer. The later reply by Mrkva and colleagues names status quo bias and risk aversion as the rival accounts at issue.
- They recommend treating the gain-loss balance as dependent on context.
- No effect sizes are given in the abstract.

## Replication and critique
No retraction (OpenAlex). This is the strongest general attack on the claim. It drew a direct empirical reply: [[mrkva-2020-moderating-loss-aversion]] reports loss aversion in five samples and says its results cast doubt on the view that it is a fallacy. The issue that printed the paper also carried two commentaries and a reply (abstracts opened on OpenAlex on 2026-12-27; no notes here). Higgins and Liberman (2018, Journal of Consumer Psychology 28(3), 523-532, DOI 10.1002/jcpy.1045) side with the authors that the effect rests on weaker ground than most assume, and they put the weight on reference points instead. Simonson and Kivetz (2018, same issue, 517-522, DOI 10.1002/jcpy.1046) call the conclusion overstated, yet grant that the effect is weaker and less general than the field had taken it to be. Gal and Rucker answer both (533-539, DOI 10.1002/jcpy.1044). So neither commentary defends loss aversion as a general law. On size, the pooled estimates disagree. [[brown-2024-loss-aversion-meta-analysis]] puts the coefficient near 2. [[walasek-2024-loss-aversion-meta]] gets 1.31 (95% interval 1.10 to 1.53) from the few usable datasets of choices between mixed gambles. Yechiam and Zeif (2025, Journal of Economic Psychology 107, 102801, DOI 10.1016/j.joep.2025.102801; abstract read on IDEAS on 2026-12-27; no note here) re-analysed the Brown data for 84 papers. Strong loss aversion came back where losses were smaller than gains and where amounts were shown in order. Where gains and losses were symmetric and unordered, the coefficient was about 1.07, not significantly above 1. The same two authors wrote [[yechiam-2019-acceptable-losses]] (Yechiam alone) and [[zeif-2022-loss-aversion-small-losses]], which side with the critique for small stakes, so the three count as one team. The dispute is now about scope and size, not about whether any asymmetry is ever observed. [[ruggeri-2020-prospect-theory-replication]] repeated the 1979 choice problems across countries and most items replicated; that note says the result shows the choices are reliable and does not settle this paper's objection, which is about what the choices mean.

## What it changes in the map
Loss aversion should be stated with conditions, not as a universal constant. Rival mechanisms, chiefly status quo bias and inertia, must be listed whenever an endowment or default effect is explained by loss aversion.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[framing-effects]]`, `[[loss-aversion-model]]`, `[[prospect-theory]]`; claims: `[[loss-aversion]]`; other notes: `[[brown-2024-loss-aversion-meta-analysis]]`, `[[kahneman-1979-prospect-theory]]`, `[[mrkva-2020-moderating-loss-aversion]]`, `[[ruggeri-2020-prospect-theory-replication]]`, `[[walasek-2024-loss-aversion-meta]]`.
