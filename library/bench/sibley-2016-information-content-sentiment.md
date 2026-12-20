---
id: sibley-2016-information-content-sentiment
type: source-note
title: "The information content of the sentiment index"
authors: ["Sibley, Steven E.", "Wang, Yanchu", "Xing, Yuhang", "Zhang, Xiaoyan"]
year: 2016
venue: "Journal of Banking & Finance, 62, 164-179"
doi_or_url: 10.1016/j.jbankfin.2015.10.001
verified: true
verified_via: https://econpapers.repec.org/article/eeejbfina/v_3a62_3ay_3a2016_3ai_3ac_3ap_3a164-179.htm
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: critique
independence_group: 
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
    - "63% figure confirmed in the EconPapers abstract"
    - "added to Replication and critique: Leong and colleagues 2025 replication of Baker and Wurgler 2006"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the abstract of another library source; no fact changed"}
---
## Thesis
The Baker-Wurgler sentiment index is not a clean measure of mood. Most of it moves with ordinary business-cycle and risk variables. That ordinary part, not the leftover, is what predicts returns across stocks.

## Method
The authors regress the index from [[baker-2006-investor-sentiment]] on well-known risk and business-cycle variables measured at the same time. They split the index into the explained part and the residual. They then test which part predicts cross-sectional stock returns. Only the abstract was read.

## Key findings
- The index moves closely with business-cycle variables, above all the short interest rate and a liquidity risk factor.
- About 63% of the index's total variation is explained by these variables.
- The predictive power for the cross-section comes mainly from the explained component.
- The residual component has little significance as a predictor.

## Replication and critique
- No retraction (OpenAlex record).
- This is the main published challenge to reading the index as sentiment. Record note: the article appeared online in 2015 and in the January 2016 volume.
- A reply is possible: mood and the business cycle may move together, so removing cycle variables may also remove true sentiment. No published reply was opened for this note.
- [[stambaugh-2012-short-of-it]] reports an asymmetry between short and long legs that a risk account must also explain.
- Skeptic addition: Leong, Li, Li, Peng and Xu (Economic Inquiry 64(1), 88-119, online 2025, DOI 10.1111/ecin.13290; abstract opened at https://api.openalex.org/works/doi:10.1111/ecin.13290) replicate the 2006 study that built the index. They confirm the cross-sectional effect in the original sample (1963 to 2002) and in a new sample (2002 to 2023). They also report that, over time, sentiment indicators can change in strength or invert, and that the effect is absent in China when its preconditions are not met. It has no note yet. The replication confirms the return pattern. It does not settle whether the index measures mood or the business cycle.

## What it changes in the map
It supplies the strongest rival explanation for the sentiment result: time-varying risk and macro conditions. The claim that sentiment predicts returns for hard-to-value stocks stays contested while this stands.

## Cards that depend on it
Investor sentiment; rival explanation by risk; business cycle; measurement validity.
