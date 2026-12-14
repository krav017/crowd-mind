---
id: kelly-2025-rushing-to-judgment
type: source-note
title: "Rushing to Judgment and the Banking Crisis of 2023"
authors: ["Kelly, Steven", "Rose, Jonathan"]
year: 2025
venue: "Federal Reserve Bank of Chicago Working Paper No. 2025-04"
doi_or_url: 10.21033/wp-2025-04
verified: true
verified_via: https://api.crossref.org/works/10.21033/wp-2025-04
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: critique
independence_group: rose-fed-bank-run-history
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: minor
  date: 2026-12-14
  notes:
    - "Crossref and OpenAlex records re-opened (Chicago Fed WP 2025-04, Kelly and Rose); abstract re-read; full PDF read at chicagofed.org (wp2025-04.pdf) and every page locator checked against printed page numbers: seven facts pp. 2-5; 89%, 94%, 89%, 67% and the 45% average p. 15; some predictive power p. 17; 9 of 22 and at least 19 of 22 pp. 17-18; wires and Continental p. 28 with footnote 85; 4.3% and 2.1% p. 29 with footnote 90; private channels p. 30; five crypto lenders, 10 days, about 21% pp. 30-31; policy pp. 5-6. is_retracted false; SSRN copy 10.2139/ssrn.5164978 on Crossref. Fixed in place: 'clients used apps only' overstated p. 30 (electronic, generally through apps), reworded; one 7-word run shared with p. 15, reworded."
---
## Thesis
The usual story of the 2023 US banking crisis says that unrealized bond losses plus very high uninsured deposits set the run risk, and that social media and banking apps made the runs fast. The authors argue a better account is the banks' business model: the six worst-hit banks served crypto firms and venture-capital-backed firms, sectors already under strain in 2022. That account picks out the affected banks more precisely than balance-sheet ratios do.

## Method
Record confirmed on Crossref (report, Federal Reserve Bank of Chicago, 2025, two authors) and on OpenAlex (`https://api.openalex.org/works/doi:10.21033/wp-2025-04`, `is_retracted: false`). Abstract read on OpenAlex and on the Chicago Fed page (`https://www.chicagofed.org/publications/working-papers/2025/2025-04`, dated March 2025). Full text read in the Chicago Fed PDF linked from that page. Page numbers below are the printed page numbers of that PDF.
- A critical review of the crisis built around seven stated facts. It draws on regulator reports, bank filings, press accounts and published econometric studies. It runs no new regression.
- An SSRN copy exists (doi 10.2139/ssrn.5164978, record seen on Crossref).

## Key findings
- Pp. 2-5: the seven facts. (1) Silvergate, not Silicon Valley Bank, was the first bank to be run on and to fail. (2) The crisis centred on banks whose business model focused on crypto and venture capital. (3) Unrealized losses and uninsured deposits do not explain well which banks were run on. (4) The worst-hit banks clustered on the West Coast. (5) These banks were already under market pressure in 2022. (6) Social media and banking apps do not explain the record speed. (7) Crypto and venture-capital clients may have started the runs, but once started, other large, sophisticated depositors ran as fast.
- P. 15: uninsured shares were 89% at Silvergate, 94% at Silicon Valley Bank and 89% at Signature, but 67% at First Republic. PacWest and Western Alliance sat less than 10 points from the roughly 45% industry average. Several unaffected banks, such as custody banks, also had very high uninsured shares.
- Pp. 17-18: citing [[cipriani-2024-tracing-bank-runs]], 9 of the 22 banks run on in March 2023 were not in the worst decile on any of four balance-sheet measures. By the authors' reading, at least 19 of the 22 were not in the worst decile on both uninsured deposits and unrealized losses.
- P. 28: the runs were mainly by institutions using wire transfers, which have been fast for decades. Apps and social media are retail tools, and retail depositors hold few uninsured balances.
- P. 29: they cite [[cookson-2026-social-media-bank-run]] (working-paper version, 2023) as finding effects that are real but small relative to the crisis: 4.3% more stock loss for banks with high prior Twitter attention, and an extra 2.1% outflow of uninsured deposits per standard deviation of the combined exposure measure.
- P. 30: press reports suggested private channels (chats, email, texts) carried warnings about Silicon Valley Bank before Twitter did. The authors read Twitter as trailing the run more than causing it.
- Pp. 30-31: runs on five crypto lenders in 2022, whose clients had no branches and dealt with them electronically, mostly through apps, lasted 10 days on average and took about 21% of funds. That is far slower than the 2023 bank runs, which the authors take as evidence against a pure technology account.
- Pp. 5-6: policy should watch bank business models and the macro exposure of deposit bases. Monitoring social media is downgraded, not dropped.

## Replication and critique
- No retraction: OpenAlex `is_retracted` is false and Crossref shows no update notice.
- Working paper, not peer reviewed as of the check date. The views are the authors', not the Chicago Fed's.
- It is a critique and synthesis, not a new test. "Business model" is assessed by narrative and case comparison, so it is hard to falsify and could fit after the fact. The authors themselves say the standard metrics keep some predictive power (p. 17).
- Shares an author and an argument with [[rose-2023-speed-size-bank-runs]], so the two are one line of evidence (same `independence_group`).
- Rivals it argues against: [[jiang-2024-bank-fragility-2023]] (losses plus uninsured leverage), [[cookson-2026-social-media-bank-run]] (social media as catalyst), [[benmelech-2023-branch-density-runs]] and [[koont-2024-digital-bank-walks]] (digital channels). Its own evidence on social media timing comes from press reports, not a measured lead-lag test.
- OpenAlex lists about 20 citing works as of 2026-12-13. None found was a direct rebuttal (searched: OpenAlex list of works citing this DOI, titles scanned on 2026-12-13).

## What it changes in the map
It is the strongest stated rival to the claim that funding structure alone set the 2023 run risk. In its account, the crowd that ran was a small, linked set of institutional clients from two stressed sectors. Shared exposure and shared networks drove them, more than public posts or app access. It also supplies a measurable alternative: sector concentration of the deposit base.

## Cards that depend on it
None yet. Requested as counter-evidence for frontier/frontier-retail-investors-and-social-finance.md (Shown 5) and relevant to frontier/hypothesis-run-chatter-follows-large-exits.md (p. 30, Twitter trailing private channels).
