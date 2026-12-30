---
id: cornelli-2023-crypto-shocks-retail-losses
type: source-note
title: "Crypto shocks and retail losses"
authors: ["Cornelli, Giulio", "Doerr, Sebastian", "Frost, Jon", "Gambacorta, Leonardo"]
year: 2023
venue: "BIS Bulletin 69, Bank for International Settlements"
doi_or_url: https://www.bis.org/publ/bisbull69.htm
verified_via: https://www.bis.org/publications/bulletin-69-crypto-shocks-and-retail-losses.pdf
access: open
tier: frontier
evidence_type: report
independence_group: bis-crypto-app-data
verified: true
verified_on: 2026-12-13
unverified_reason:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Skeptic re-opened the BIS Bulletin 69 page (20 February 2023, four authors, 8-page PDF) and the Working Paper 1049 page. Traced on the bulletin page: more trading after Terra/Luna and FTX; large holders sold, small retail bought; August 2015 to December 2022; a majority of app users in nearly all economies lost on bitcoin; little effect on wider financial conditions. Traced on the working-paper page: 95 countries, daily, 2015-22; about 40% men under 35; 73-81%."
    - "The 40% and 73-81% figures belong to Working Paper 1049, a different publication with an added first author. The note attributes them correctly. Anyone citing them should name the working paper. The bulletin PDF was not read."
  fixes:
    - "Softened the claim that both publications use the same data: plausible, but not stated on either opened page."
librarian_fix_l4:
  date: 2026-12-20
  agent: librarian
  answers: "Sweep g3 finding F7-2 (work/gate5/sweep-r6-g3.md, file 7): read the bulletin PDF; fix Method and Key findings so the selling result is described as daily on-chain bitcoin balances by wallet size, not app use and not the stressed token."
  opened:
    - "https://www.bis.org/publications/bulletin-69-crypto-shocks-and-retail-losses.pdf (HTTP 200). 8-page PDF (the sweep report's 9 counted an empty trailing break): p. 1 cover, p. 2 disclaimer and series page, pp. 3 to 7 the bulletin (printed pages 1 to 5), p. 8 the list of earlier issues (printed page 6). Every page read as text; graphs read from their titles, axis labels, legends and notes. Locations below use the printed page numbers."
  changes:
    - "verified_via now names the PDF, which carries title, four authors, date (20 February 2023), series and number on its cover."
    - "Method: two data sources and what each measures; daily grain; the five-day window either side of each shock; the dates the graph uses for each shock; the bulletin's own statement that it builds on the Working Paper 1049 database."
    - "Key findings: the selling result is now bitcoin balances by wallet size, not app users; app data are tied to trading activity; added the loss simulation figures from p. 4."
    - "Replication and critique: replaced the old caveat ('app use is a proxy for holdings'), which mixed the two data sources."
  not_confirmed:
    - "The IntoTheBlock series and the Working Paper 1049 spreadsheet named in footnote 1 were not opened."
    - "Graph 1 values were not read point by point; the direction of each line is taken from the text on p. 3."
  wording_check: "Script check against the extracted PDF text: no run of 7 or more words shared outside the title and series name. No quote."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://www.bis.org/publications/bulletin-69-crypto-shocks-and-retail-losses.pdf (200; 8-page PDF, every page read as text)"
    - "https://www.bis.org/publ/bisbull69.htm (200)"
  checked:
    - "Record: the PDF cover carries title, four authors, BIS Bulletin No 69, 20 February 2023; ISSN and disclaimer on PDF p. 2. verified_via returns it."
    - "Method: builds on Auer et al. 2022, WP 1049 (printed p. 1 and footnote 1); Sensor Tower downloads and active users, over 200 apps, 95 countries, August 2015 to mid-December 2022, daily, downloads as the proxy for new users (p. 1); IntoTheBlock daily bitcoin holdings in under 1, 1 to 1,000 and over 1,000 bitcoin bands (pp. 1 to 2); Graph 1 t-5 to t+5 indexed to t-1, Terra 8 May 2022, FTX 7 November 2022, Binance, Coinbase and FTX app users (p. 2); $20,000 download share and $100 monthly simulation (p. 4); Graph 3 Jan 2021 to Jun 2022 adoption against seven-day equity and FCI changes (pp. 4 to 5). All match."
    - "Key findings: app users jumped after each shock, authors' portfolio reading (p. 3, Graph 1.B); whales cut bitcoin holdings, medium and more so small added, authors infer sales to smaller holders before the steep falls (p. 3, Graph 1.C); two-month lag (p. 3); almost three quarters above $20,000, median loss $431 of $900, over four fifths with a loss, majority in nearly all economies (p. 4); weak link with equity and FCI (p. 4). All match. The asset in the selling result is bitcoin, as the note says."
    - "Own words: no 7-word run shared with the PDF or the bulletin page (script); longest 6 tokens are a source name list and a date range. No quote. evidence_type report, access open, independence_group bis-crypto-app-data: right."
  fixes: []
librarian_twin_r7: {date: 2026-12-27, changed: "Key findings: price range, daily users and the numbers of new users in late 2017 and early 2021 added from p. 2 of the bulletin; deps line regenerated"}
skeptic_twin_r7: {date: 2026-12-27, checked: "BIS Bulletin 69 PDF opened, p. 2; the new sentences match. wording_check offline: 0 prose hits", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "Replication and critique: how the working-paper page words its loss figure, from the page; journal version of the working paper recorded from Crossref"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "BIS work1049 page opened: 73-81% worded as an estimate and the losses as likely; about 40% of new users are men under 35. Crossref 10.1057/s41308-025-00275-0: five authors, IMF Economic Review 74(2), 425-460, online 23 April 2025", verdict: pass}
---
## Thesis
In the days after each of the two big crypto shocks of 2022, the largest bitcoin wallets shrank while small ones grew, and retail trading apps got busier. Over the longer run most retail app users probably lost money on bitcoin, yet the damage stayed inside the crypto sector.

## Method
A central-bank research bulletin, BIS Bulletin No 69, dated 20 February 2023; the PDF was read in full. Page numbers are the bulletin's own.
- It says it builds on the database of BIS Working Paper 1049 by Auer, Cornelli, Doerr, Frost and Gambacorta (p. 1, text and footnote 1).
- Source 1, app data (p. 1): daily downloads and active users, from the Apple and Google stores, for over 200 apps of crypto exchanges, from the analytics firm Sensor Tower, for 95 countries, August 2015 to mid-December 2022. Downloads serve as the proxy for new users.
- Source 2, ledger data (pp. 1 to 2): daily on-chain bitcoin holdings by address balance, from the analytics firm IntoTheBlock, in three bands: under 1 bitcoin (small), 1 to 1,000 (medium), over 1,000 (large).
- Shock windows (Graph 1, p. 2): five days before to five days after each episode, indexed to the day before. The graph dates the Terra episode to 8 May 2022 and the FTX episode to 7 November 2022.
- Graph 1.B uses daily active users of three exchange apps (Binance, Coinbase, FTX). Graph 1.C uses the bitcoin held in each balance band.
- Losses (pp. 3 to 4): the share of downloads made when bitcoin was above $20,000, and simulations in which every new user puts $100 into bitcoin in the first download month and again each month.
- Spillover (p. 4; Graph 3, p. 5): country-level crypto app use from January 2021 to June 2022 plotted against the seven-day change in local equity prices and in a financial-conditions index after each shock.

## Key findings
- Trading: daily active users of the three exchange apps jumped after news of each shock broke (p. 3; Graph 1.B). The authors read this as users moving out of the tokens under stress into other crypto assets; that reading is theirs, not a measured flow.
- Selling: in the days after both shocks, bitcoin held in wallets above 1,000 bitcoin fell, while bitcoin held in medium wallets, and still more in small wallets, rose (p. 3; Graph 1.C). The authors infer that larger holders sold to smaller ones ahead of the steepest price falls.
- The asset in that result is bitcoin, not the Terra tokens or the FTX token that were under stress.
- Background sizes, cited by the bulletin from Auer and colleagues 2022 and not measured in it (p. 2): bitcoin rose from about $250 in August 2015 to a peak of about $69,000 in November 2021, while the monthly average of daily users grew from about 100,000 to over 30 million. Close to 100 million people joined in the run-up of late 2017 and about 500 million in the one of early 2021.
- Entry follows price: rises in user numbers lagged rises in the bitcoin price by about two months on average (p. 3; Graph 2.A).
- Losses: almost three quarters of users downloaded an app when bitcoin was above $20,000. In the monthly-purchase simulation the median investor was down $431 of $900 invested by December 2022, and more than 80% of users ended with a loss (p. 4; Graph 2.B). In nearly all economies a majority of users probably lost money.
- Spillover: across countries, crypto app use showed at most a weak link with equity or financial-conditions changes after either shock (p. 4; Graph 3, p. 5).

From the Working Paper 1049 page (re-opened 2026-12-30, https://www.bis.org/publ/work1049.htm). The paper has since appeared in a journal: Auer, Cornelli, Doerr, Frost and Gambacorta, IMF Economic Review 74(2), 425-460, online 23 April 2025, DOI 10.1057/s41308-025-00275-0 (Crossref record only; its figures were not compared with these).
- By the authors' estimate, 73% to 81% of retail investors have probably lost money on what they first put in.
- About 40% of new users after a price rise are men under 35.

## Replication and critique
- Not peer reviewed; the views are the authors', not the institution's (PDF p. 2).
- The two results rest on two different data sets. The selling result uses ledger balances, which measure holdings directly at daily grain but cannot say who owns an address. The bulletin does not say whether exchange or custody wallets were removed from the large band. App data measure activity, not holdings.
- The selling result concerns bitcoin in a ten-day window around each shock. It does not show who left UST, LUNA or FTX, and it has no post or news series.
- The loss figures come from assumptions: a purchase on the day of download, or $100 a month. The working-paper page words its loss figure as an estimate and the losses as likely.
- No independent replication was searched for in this pass.

## What it changes in the map
It shows who held more and who held less bitcoin around each fall: the largest wallets shrank and small ones grew, which fits the first-mover pattern in [[liu-2026-terra-luna-run]]. It is weaker evidence on that pattern than Liu, because the asset is not the one under stress and wallet size is not investor type. It also supports price-chasing entry as the adoption mechanism.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[crypto-cycles]]`, `[[trading-apps]]`; cases: `[[bitcoin-bubble-2017]]`, `[[crypto-cycle-2021]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[hypothesis-run-chatter-follows-large-exits]]`, `[[review]]`; other notes: `[[liu-2026-terra-luna-run]]`.
