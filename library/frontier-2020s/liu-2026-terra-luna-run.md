---
id: liu-2026-terra-luna-run
type: source-note
title: "Anatomy of a run: The Terra Luna crash"
authors: ["Liu, Jiageng", "Makarov, Igor", "Schoar, Antoinette"]
year: 2026
venue: "Journal of Financial Economics, 184, 104359"
doi_or_url: 10.1016/j.jfineco.2026.104359
verified_via: https://api.openalex.org/works/doi:10.1016/j.jfineco.2026.104359
access: open
tier: frontier
evidence_type: primary-study
independence_group:
verified: true
verified_on: 2026-12-13
unverified_reason:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
redteam_r6:
  date: 2026-12-19
  verdict: pass
  auditor: skeptic
  opened:
    - "Crossref and OpenAlex (W7206213537) records for 10.1016/j.jfineco.2026.104359 re-fetched: title, three authors, Journal of Financial Economics 184, article 104359, October 2026; no update relation; is_retracted false. Crossref record for the working paper 10.3386/w31160 re-fetched: NBER, April 2023."
    - "Abstract re-read at OpenAlex. Each Key finding is in it. The abstract has no magnitudes and the note records none."
    - "Later replies and critiques: OpenAlex citing works of the article and of the working paper screened by title for comment, reply, critique, correction and retraction. None found."
    - "Briola and co-authors: Crossref record (Finance Research Letters 51, article 103358) and the arXiv 2207.13914 full text opened; 61 coins and the no-herding result match the note's sentence. It has no note and is context, not support."
    - "Own words: no 7-word run shared with the abstract (script check). No quote."
    - "Citing files checked: frontier/review.md section 4, frontier/frontier-retail-investors-and-social-finance.md, frontier/hypothesis-run-chatter-follows-large-exits.md and cases/markets/crypto-cycle-2021.md say that big, expert holders reacted first and that their exits set the run going, that holders could watch the ledger, and that early growth rested on subsidised deposit rates. Each matches Key findings and none adds a number."
  fixes: []
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Skeptic re-fetched OpenAlex and Crossref for DOI 10.1016/j.jfineco.2026.104359: title, three authors, Journal of Financial Economics 184, article 104359, print October 2026; is_retracted false. NBER w31160, April 2023, confirmed on Crossref. Every finding is in the abstract; the abstract has no magnitudes and the note records none."
    - "Briola and co-authors: arXiv 2207.13914 abstract and Crossref record (Finance Research Letters 51, January 2023) re-opened; 61 coins and the absence-of-herding result match. It has no note and is context, not support."
  fixes:
    - "Reworded three findings that sat close to the abstract's phrasing."
    - "Corrected the replication-package line: the deposit is linked to the journal DOI on Crossref, not the working-paper DOI, and was not opened."
librarian_fix_l4:
  date: 2026-12-20
  agent: librarian
  answers: "Sweep g3 finding F7-1 (work/gate5/sweep-r6-g3.md, file 7): rewrite from the version of record; add the 7 May 2022 clock times with figure and page; record the replication package as opened."
  opened:
    - "https://researchonline.lse.ac.uk/id/eprint/137575/8/1-s2.0-S0304405X26001303-main.pdf (HTTP 200; LSE Research Online, published version, CC BY 4.0). 18-page PDF: p. 1 is the repository cover, pp. 2 to 18 are journal pages 1 to 17. Text read on every page; PDF p. 11 (Figures 7 and 8) also viewed as an image. Locations below use the journal's printed page numbers."
    - "https://data.mendeley.com/public-api/datasets/j5d8n7hzdy (HTTP 200; Mendeley Data record, version 4, DOI 10.17632/j5d8n7hzdy.4): one file, terra-luna-run-replication.zip, 97,835,184 bytes, created 2026-08-03; description says it reproduces every figure and table of the paper and its Internet Appendix; code MIT, data and exhibits CC BY 4.0."
    - "https://api.openalex.org/works/doi:10.1016/j.jfineco.2026.104359 (HTTP 200; W7206213537, published 2026-09-02, is_retracted false, cited 9 times)."
  changes:
    - "Method rewritten from section 1 (data) and sections 3.1 and 3.3 (timing and hazard model)."
    - "Key findings: wallet-level clock times for 7 May 2022 (section 3.1, p. 9; Figure 7, p. 10), the trigger dates, concentration figures, the hazard model result, losses by size, swap volumes, the May 2021 comparison."
    - "Replication and critique: the replication package is now described from its opened record; the zip itself was not downloaded. Added the paper's own note that the first signs were reported in industry reports and on social media, with no post series in the paper. Added two internal inconsistencies between text and Table 2."
  not_confirmed:
    - "The replication zip was not downloaded or run; its contents are as the record describes them."
    - "The Internet Appendix (Tables IA.1 to IA.3, Figures IA.2 to IA.5) was not opened."
    - "Wallet attributions in footnote 13 rest on a social-media post the paper cites; not checked."
  wording_check: "Script check against the extracted PDF text: no run of 7 or more words shared outside the title and journal name. No quote."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: minor
  opened:
    - "https://researchonline.lse.ac.uk/id/eprint/137575/8/1-s2.0-S0304405X26001303-main.pdf (200; 18-page version of record; every page read as text; PDF p. 11, Figures 7 and 8, viewed as an image)"
    - "https://api.openalex.org/works/doi:10.1016/j.jfineco.2026.104359 (200; W7206213537)"
    - "https://data.mendeley.com/public-api/datasets/j5d8n7hzdy (200; record only)"
  checked:
    - "Record: title, Liu, Makarov, Schoar, Journal of Financial Economics 184, 104359, 2026-09-02, is_retracted false, cited 9 times; journal p. 1 gives received 29 April 2025, accepted 24 August 2026. Journal page n is PDF page n+1, as the note says."
    - "Method: data section p. 4 (Terra Classic node, genesis snapshots, Flipside, Nansen, own tagging, Ethereum Curve and bridge records, Kaiko 19 exchanges, 228 million transactions, 7.5 million blocks, 3 October 2020 to 15 May 2022, 3.7 million addresses); section 3.1 and Figures 7 to 10 (pp. 9 to 11); section 3.3 (individual addresses, under 100 UST dropped, size by maximum balance, bridges, CEX count and trading intensity, Cox model with time-varying size coefficient, 75% event, footnote 17 on 50% and 95%, losses 6 to 13 May, Tables 2 and 3; pp. 13 to 15). All match."
    - "Key findings: Wallet A 45 million about 05:00 to Binance, Wallet B 175 million about noon via the bridge, A 30, 18 and 15 million about 17:00, 20:30 and 21:30, last 85 million 21:48 to Curve, 368 million total, other large wallets from noon (p. 9; Fig. 7 p. 10, image consistent); 21:44 pool migration of 150 million, planned, 80 then 250 basis points, 50 for the rest of the day (p. 9); about $2.5 billion, $0.75 late 9 May at the market-value crossing (p. 11); under 2 billion UST in Anchor and under $0.20 by 13 May (p. 3); top 10, 100, 1,000 at 15-20%, 30-40%, about 60% (p. 8); size groups by end of 12 May (p. 13); four peaks, order of peaks, 30 times (pp. 13 to 14); loss regressors and age (pp. 14 to 15); 7.42 billion UST worth $4.65 billion, 5.89 trillion LUNA (p. 12); May 2021 (pp. 15 to 16). All match."
    - "Internal inconsistencies confirmed: text p. 14 gives 26% and 76%, Table 2 (p. 14) prints 50.61 and 73.82; text p. 15 says 109 addresses, Table 2 gives 212. Footnote 12 (industry reports and social media) and footnote 13 (attribution from a social-media post) match."
    - "Mendeley record: version 4, DOI 10.17632/j5d8n7hzdy.4, one zip of 97,835,184 bytes created 2026-08-03, MIT code and CC BY 4.0 data, vendor extracts from Kaiko, Flipside and Nansen. Matches."
    - "evidence_type primary-study, access open (CC BY), independence_group empty: right."
  fixes:
    - "Key findings, third bullet: 'fewer than 2 billion UST remained in Anchor and UST' shared a 10-word run with p. 3. Reworded to 'Anchor held under 2 billion UST and the token traded below $0.20'; numbers and page unchanged. After the fix no 7-word run is shared with the PDF text (script); longest prose runs are 6 tokens."
---
## Thesis
The May 2022 collapse of the Terra blockchain was a run, produced by three forces acting together: subsidised money creation, transactions that everyone could watch in real time, and holdings concentrated in a few large investors.

## Method
Source: the version of record, opened in full on the LSE repository (page numbers are the journal's).
- Data (section 1, p. 4): token transfers parsed from a Terra Classic node, Terra genesis snapshots used to rebuild daily balances, preprocessed swap, staking and governance data from Flipside, address labels from Flipside, Nansen and public sources plus the authors' own tagging, Ethereum records for the Curve pool and bridges, and Kaiko minute-level and tick-level exchange data covering 19 exchanges. In all, 228 million transactions in 7.5 million blocks from 3 October 2020 to 15 May 2022, across 3.7 million addresses.
- Timing (section 3.1, pp. 9 to 11): wallet-level withdrawals from the Anchor savings protocol and trades on Curve and Binance, plotted to the minute for 7 May 2022 (Figures 7 to 9) and hourly for the following week (Figure 10).
- Investor behaviour (section 3.3, pp. 13 to 15): individual addresses only, intermediaries and institutions dropped, balances under 100 UST dropped. Size is the address's largest pre-run balance; sophistication is proxied by bridge use, the number of exchanges used and trading intensity. A Cox hazard model with a time-varying size coefficient, where a withdrawal event is taking out at least 75% of the pre-run balance (footnote 17 reports similar results at 50% and 95%). Losses from 6 to 13 May are regressed on size and the sophistication proxies (Tables 2 and 3).
- First circulated in April 2023 as NBER Working Paper 31160 (DOI 10.3386/w31160, seen on Crossref in an earlier check).

## Key findings
Times are UTC as given in the paper.
- Run start, 7 May 2022 (section 3.1, p. 9; Figure 7, p. 10). Two addresses, called Wallet A and Wallet B, took 368 million UST out of Anchor that day. Wallet A withdrew 45 million at about 05:00 and sent it to Binance. Wallet B withdrew 175 million at about noon and moved it to Ethereum through a bridge without selling at once. Wallet A then withdrew 30 million at about 17:00, 18 million at about 20:30 and 15 million at about 21:30, all sent to Binance, and the last 85 million at 21:48, sent to Curve. From about noon, other large wallets also began leaving Anchor.
- Selling on Curve picked up sharply after 21:44, when Terraform Labs, the system's developer, removed 150 million UST from one Curve pool to move it to a new pool; the authors say this step was planned and did not by itself hurt convertibility. Wallet A's 85 million sale followed, the discount reached 80 and then 250 basis points, and trading by Terraform Labs then held it near 50 basis points until the day ended (p. 9).
- The peg held near $1 until the evening of 9 May, propped up by about $2.5 billion of purchases by Terraform Labs and its reserve foundation. It broke to $0.75 late on 9 May, when the market value of LUNA fell to the outstanding UST supply (p. 11). By 13 May Anchor held under 2 billion UST and the token traded below $0.20 (p. 3).
- Concentration (p. 8): from January 2022 the top 10 Anchor addresses held 15% to 20% of deposits, the top 100 held 30% to 40%, and the top 1,000 about 60%.
- Speed by size (p. 13; Figure 13): addresses with over 10 million UST began withdrawing on 7 May and had taken out almost all of it by the end of 12 May. Addresses with 1,000 to 10,000 UST started almost two days later and still held about half by then; those under 1,000 UST still held about 70%.
- Hazard model (p. 13; Figure 14): the size coefficient peaked four times: at the first break of the peg, late on 9 May at the market-value crossing, and on 11 and 12 May. Its peaks came before the peaks in the baseline hazard, which in turn came before peaks in the UST discount (pp. 13 to 14). The introduction sums this up as large holders reacting fastest to warning signs, naming the early 7 May withdrawals and the crossing of market values (p. 3). At the start of the run, an address worth $1 million ran about 30 times faster than one worth $100.
- Losses (p. 14; Table 3, p. 15): losses fell with size, and bridge use, more exchanges and higher trading intensity went with smaller losses. Older addresses lost more.
- Swaps (p. 12): between 7 and 13 May, 7.42 billion UST (valued at $4.65 billion) was swapped into LUNA. From 11 to 13 May LUNA supply rose from under one billion to 5.89 trillion.
- May 2021 (pp. 15 to 16): an earlier break of the peg was survived. Withdrawals were again led by larger holders. The authors credit the smaller UST supply then and stabilising purchases they attribute, following an SEC complaint, to a trading firm.

## Replication and critique
- No retraction (OpenAlex W7206213537, re-opened 2026-12-20). Peer reviewed; received 29 April 2025, accepted 24 August 2026 (p. 1).
- Replication package: Mendeley Data, DOI 10.17632/j5d8n7hzdy.4, one zip of about 98 MB. Its record says the zip rebuilds every exhibit from processed inputs, including blockchain-derived series, public price series, the authors' address labels and small extracts from three commercial data vendors. Opened as a record only; not run.
- Signals: the paper says the first signs of the run were reported in industry reports and on social media (p. 9, footnote 12). It has no series of posts or messages, so it orders holders against holders and against prices, not holders against public chatter.
- Labels: Wallets A and B are attributed in footnote 13 to two named firms, on the strength of a social-media post. Address tagging is partly the authors' own.
- Internal inconsistencies: the text on p. 14 gives a 26% loss for addresses above $10 million and 76% for those below $1,000, while Table 2 prints 50.61% and 73.82% for the matching columns. The text on p. 15 says the top size group holds 109 addresses; Tables 2 and 3 give 212. The note uses neither loss figure.
- An earlier study by another team, Briola and co-authors (Finance Research Letters 51, 2023, DOI 10.1016/j.frl.2022.103358; arXiv 2207.13914 abstract opened in an earlier check), reviews the trigger events and reports no herding across 61 large cryptocurrencies during the fall. It has no note yet.

## What it changes in the map
- It contests the popular story of a single outside attack on the peg. The account is internal: weak fundamentals plus visible exits by a few large holders.
- It reverses a common claim about transparency. When exits are visible on a public ledger, fast large holders move first and small holders are left behind, as in [[cornelli-2023-crypto-shocks-retail-losses]].
- For any test of whether public chatter or large exits come first, the Terra exit side is already timed to the minute, with a public package. Only a matched series of posts is missing.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[crypto-cycles]]`; cases: `[[crypto-cycle-2021]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[hypothesis-run-chatter-follows-large-exits]]`, `[[review]]`; other notes: `[[cornelli-2023-crypto-shocks-retail-losses]]`, `[[fsoc-2022-digital-asset-risks]]`.

Earlier plan: Candidate use: the 2020-2022 crypto case, and cards on bank runs and information cascades.
