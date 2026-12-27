---
id: kirilenko-2017-flash-crash
type: source-note
title: "The Flash Crash: High-Frequency Trading in an Electronic Market"
authors: ["Kirilenko, Andrei", "Kyle, Albert S.", "Samadi, Mehrdad", "Tuzun, Tugkan"]
year: 2017
venue: "The Journal of Finance, 72(3), 967-998"
doi_or_url: 10.1111/jofi.12498
verified: true
verified_via: https://api.openalex.org/works?per-page=4&search=Flash%20Crash%20High-Frequency%20Trading%20in%20an%20Electronic%20Market%20Kirilenko
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex or Crossref; metadata, findings and wording compared with the opened abstract; no retraction flag"
    - "removed two statements about intermediaries' inventory size that are not in the abstract; added a pointer to the Aldrich, Grundfest and Laughlin working paper"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0054 (L-A); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1287/mnsc.2018.3040 (200): Menkveld and Yueshen, abstract read.'
  changed:
  - 'Replication and critique: the Menkveld and Yueshen study is now linked to its note; the stale no-note clause is cut. The sentence now keeps the two abstract statements apart (arbitrage breakdown; the seller left with local liquidity).'
  - 'The Aldrich pointer has no note and stays as it was.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; Menkveld abstract at OpenAlex; old DOI equals the note.", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
The Flash Crash of 6 May 2010 followed the rapid execution of one large automated selling program in E-mini S&P 500 futures. The most active intraday intermediaries traded during the fall the same way they had traded before it.

## Method
The data are transaction-level records from the audit trail of the E-mini contract, for 6 May 2010 and the three days before. The data identify accounts, so traders can be sorted by behaviour. The most active intermediaries that carry no formal market-making duty are labelled high-frequency traders. Only the abstract was read.

## Key findings
- The event was a period of large, temporary selling pressure in one futures market.
- When prices fell, high-frequency traders kept the same trading pattern.
- The abstract gives no price or volume figures, so none are given here.

## Replication and critique
- No retraction (OpenAlex record).
- This is a single event over four trading days. It cannot show how often such episodes happen.
- [[brogaard-2018-hft-extreme-price-movements]] studies many extreme moves in stocks and finds that fast traders supply liquidity in isolated moves and demand it when several stocks move together.
- A different reading exists. [[menkveld-2019-flash-crash-fragmented]] gives suggestive evidence that arbitrage between venues broke down, and shows that a large seller in one venue then depends on that venue's liquidity alone.
- Aldrich, Grundfest and Laughlin (SSRN working paper, 2016, DOI 10.2139/ssrn.2721922; record opened at OpenAlex, no abstract available, no note yet) offer a competing reconstruction of the day. Its content was not read, so it is listed only as a pointer.
- The paper does not test the margin loop in [[brunnermeier-2009-market-funding-liquidity]]. Intraday intermediaries are not the leveraged position holders that model describes.

## What it changes in the map
It gives the best-documented anatomy of a fast liquidity cascade. The lesson is narrow: the most active intermediaries kept trading as before while one large seller pushed the price down. Their inventory levels were not read on an opened page.

## Cards that depend on it
Liquidity cascades; forced selling.
