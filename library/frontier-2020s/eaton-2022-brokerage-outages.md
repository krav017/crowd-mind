---
id: eaton-2022-brokerage-outages
type: source-note
title: "Retail trader sophistication and stock market quality: Evidence from brokerage outages"
authors: ["Eaton, Gregory W.", "Green, T. Clifton", "Roseman, Brian S.", "Wu, Yanbin"]
year: 2022
venue: "Journal of Financial Economics, 146(2), 502-528"
doi_or_url: 10.1016/j.jfineco.2022.08.002
verified: true
verified_via: https://econpapers.repec.org/article/eeejfinec/v_3a146_3ay_3a2022_3ai_3a2_3ap_3a502-528.htm
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record and abstract re-fetched by the skeptic on 2026-12-13; title, authors, venue, volume and pages match. No retraction flag in OpenAlex; no update notice in Crossref. Abstract read on EconPapers (verified_via). Signs for Robinhood and traditional-broker outages match. No numbers to trace."
  redteam:
    - "2026-12-13 Phase 5 red-team, from scratch: minor. Crossref and OpenAlex re-fetched; title, four authors, JFE 146(2) 502-528, November 2022 and DOI match; is_retracted false; no Crossref update-to. OpenAlex has no abstract; the EconPapers abstract (verified_via) re-opened and matches the signs. Access: the journal version is not open (EconPapers notes subscriber access); OpenAlex lists an open SSRN version (10.2139/ssrn.3776874), so access open is kept on that basis. Fixes: a 7-word run shared with the abstract reworded; 'the authors conclude' changed to 'suggest ... can', as in the abstract, and 'market makers' removed since the abstract says only inventory risk; the heavy-volume timing point was stated as fact with no opened source and is now marked as an unchecked concern. OpenAlex citing works (289) searched for comment, reply, replication, reanalysis, correction, retraction: none on this paper. frontier/review.md line 120 matches."
---
## Thesis
Not all retail trading is alike. When inexperienced app users are locked out, markets in their favourite stocks work better. When clients of traditional brokers are locked out, markets work worse.

## Method
The authors use platform outages as natural experiments. An outage removes one broker's clients for reasons unrelated to the stocks. They set outages at Robinhood, whose users are mostly new investors, against outages at conventional retail brokerages. Outcomes are order imbalance, liquidity and volatility in stocks with high retail interest. Only the abstract was read; the number of outages and the dates were not read on an opened page.

## Key findings
- During Robinhood outages, stocks with high retail interest show smaller market-order imbalances, more liquidity and lower volatility.
- During outages at traditional brokers the signs reverse.
- The authors suggest that herding among novice traders may raise inventory risk and so hurt liquidity, while other retail trading helps market quality.
- No effect sizes were read. Not verified.

## Replication and critique
- No retraction (Crossref and OpenAlex records).
- The outage design gives a causal handle that the correlational studies lack, such as [[barber-2022-attention-induced-trading]].
- Outages may cluster on busy trading days, so timing may not be fully random. This is a reviewer concern, not checked against the paper.
- The outcome is market quality, not investor returns. It does not test the reversal claim.
- [[welch-2022-robinhood-crowd]] finds the pooled Robinhood portfolio did well, so harm to liquidity and harm to the investors are separate questions.

## What it changes in the map
Retail herding is a property of a segment, not of all small investors. A card should name which retail population it means. This is the nearest thing to causal evidence that app-user herds strain liquidity.

## Cards that depend on it
Retail herding; attention-driven trading; market microstructure and liquidity; meme-stock episodes.
