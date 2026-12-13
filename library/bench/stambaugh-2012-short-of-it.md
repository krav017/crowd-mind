---
id: stambaugh-2012-short-of-it
type: source-note
title: "The short of it: Investor sentiment and anomalies"
authors: ["Stambaugh, Robert F.", "Yu, Jianfeng", "Yuan, Yu"]
year: 2012
venue: "Journal of Financial Economics, 104(2), 288-302"
doi_or_url: 10.1016/j.jfineco.2011.12.001
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.jfineco.2011.12.001
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
    - "numbers in the self-check (200 million series, 11 anomalies, once per 43) confirmed in the NBER abstract for DOI 10.3386/w18231"
    - "added to Replication and critique: Novy-Marx 2014 spurious-predictor critique (abstract opened)"
---
## Thesis
Short selling is hard, so overpricing is more common than underpricing. If market-wide sentiment matters, return anomalies should be strongest after sentiment has been high, and the profit should come from the stocks being shorted.

## Method
The authors take a broad set of known return anomalies and the Baker-Wurgler sentiment index. They compare the profits of long-short strategies after high and low sentiment, and split each strategy into its long leg and its short leg. The abstract was read on the NBER working paper record (DOI 10.3386/w16898). The journal record gave the bibliographic data.

## Key findings
- Each anomaly is stronger after high sentiment.
- The short leg of each strategy earns more after high sentiment.
- For the long legs, returns are unrelated to sentiment.
- No return figures were read on an opened page. Not verified.

## Replication and critique
- No retraction (OpenAlex record).
- The same authors later tested whether a merely persistent regressor could produce this pattern by chance (NBER working paper, DOI 10.3386/w18231; journal version DOI 10.1016/j.jfineco.2014.07.008). Among 200 million simulated series, none supported the conclusions as strongly as sentiment. Getting the predicted sign on all 11 anomalies happened once per 43 simulated series. This is a self-check, not an independent replication.
- The study uses the index from [[baker-2006-investor-sentiment]]. If that index mostly carries business-cycle information, as [[sibley-2016-information-content-sentiment]] argues, the reading here changes from mood to risk.
- Skeptic addition: Novy-Marx (2014, Journal of Financial Economics 112(2), 137-146, DOI 10.1016/j.jfineco.2014.02.002; abstract opened at https://econpapers.repec.org/article/eeejfinec/v_3a112_3ay_3a2014_3ai_3a2_3ap_3a137-146.htm) is the main published critique. Its predictive regressions find that the party of the United States president, Manhattan weather, global warming, El Nino, sunspots and planetary conjunctions all significantly predict anomaly returns. The point is that persistent regressors of any kind can pass this sort of test. The simulation paper above is the authors' reply to that worry.

## What it changes in the map
It ties sentiment to short-sale limits and gives a sharp, asymmetric prediction that a pure risk story does not obviously make. It is the strongest support for the claim that comes from outside the Baker-Wurgler team.

## Cards that depend on it
Investor sentiment; short-sale constraints; limits to arbitrage; return anomalies.
