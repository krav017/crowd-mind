---
id: retail-attention-herds-predict-poor-returns
type: claim
claim: Stocks bought in retail attention herds earn poor subsequent returns
grade: contested
supporting: [barber-2022-attention-induced-trading, barber-2009-retail-trades-move-markets, barber-2024-resolving-paradox, da-2011-in-search-of-attention]
opposing: [welch-2022-robinhood-crowd, kelley-2013-how-wise-are-crowds, boehmer-2021-tracking-retail]
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-20
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "Three of four supporting studies come from one team, no replication, meta-analysis or preregistered study exists, and three studies of retail order flow find positive short-horizon returns. The sign depends on horizon and on how concentrated the buying is."}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0230 (L-B downstream)'
  - 'work/fix-theorist-1-handoffs.md: Boehmer line'
  opened:
  - 'library/frontier-2020s/ardia-2025-revisiting-retail-order-imbalance.md, read in full (verified: true, evidence_type replication).'
  - 'https://export.arxiv.org/api/query?id_list=2403.17095 (200): preprint abstract read; weaker in 2016 to 2021, no prediction for large-cap weekly returns, long-short strategy no longer profitable, the two flagging methods differ in the later period.'
  - 'https://api.openalex.org/works/doi:10.1007/s11408-025-00487-4 (200): record only, no abstract served; is_retracted false.'
  changes:
  - 'Counter-evidence, Boehmer sentence: the 2016 to 2021 re-run added, written from the note and the preprint abstract. Description of evidence only.'
  lists: 'ardia-2025-revisiting-retail-order-imbalance is in neither list: it weakens an opposing source (boehmer-2021) and says nothing on returns after attention herds.'
  not_applied: The triage reports that the published abstract gives a direction for the method gap (the quote-midpoint method more supportive in the later years). The library note does not record that, so the sentence stops at "different conclusions". The librarian owns that addition to the note.
  grade_effect: none; contested stands.
  twins: 'python3 tools/twins.py --slug ardia-2025-revisiting-retail-order-imbalance: copies in map/6-markets/herding/retail-herding.md, map/6-markets/sentiment/noise-traders.md, frontier/frontier-retail-investors-and-social-finance.md and frontier/review.md; no other ledger copy of the Boehmer line.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
---
## Why this grade

The claim holds in a narrow form and fails in a broad one.

Support. [[barber-2022-attention-induced-trading]] found that each day's most-bought Robinhood stocks had an average abnormal return of -4.7% over the next 20 days. [[barber-2009-retail-trades-move-markets]] found stocks heavily bought by individuals trailed stocks heavily sold by 4.4 percentage points over the following year. [[barber-2024-resolving-paradox]] built long-short strategies on the extremes of retail order imbalance. They earned -14.8% a year among stocks with heavy retail trading, and +6.6% among other stocks. These three share one research team. [[barber-2008-all-that-glitters]], same team, shows attention-driven buying only and reports no return result.

One team is independent. [[da-2011-in-search-of-attention]] used Google searches for Russell 3000 stocks from 2004 to 2008. A search spike was followed by a 2-week price rise and a reversal within the year. It measures attention, not purchases.

Counter-evidence. [[kelley-2013-how-wise-are-crowds]] found net retail buying went with higher returns the next month, with no reversal. [[boehmer-2021-tracking-retail]] found about 10 basis points of outperformance over the next week. Its method for flagging retail trades was later shown to mis-sign many of them. A re-run on 2016 to 2021 found the signal much weaker under the original method: past retail imbalance no longer predicted weekly returns of large-cap stocks, the long-short sort on it stopped earning a return, and the two ways of flagging retail trades led to different conclusions for those years ([[ardia-2025-revisiting-retail-order-imbalance]], Key findings; abstract only, no effect sizes). So this piece of counter-evidence depends on the period and on how retail trades are signed. [[welch-2022-robinhood-crowd]] found the pooled Robinhood portfolio did well from mid-2018 to mid-2020. It uses the same holdings data as the 2022 Barber paper. The 2009 Barber paper itself shows the sign flips: bought stocks did well the following week.

So horizon and concentration decide the sign. Poor returns appear for the most crowded, attention-driven buys at horizons of weeks to a year. Ordinary retail order flow shows the opposite at short horizons.

Solid needs a replication, a meta-analysis or a large preregistered study. None was found. This describes a mechanism. It is not a trading rule.

New search, 2026-12-13. Four notes were added and passed review. [[hvidkjaer-2008-small-trades]] and [[han-2013-speculative-retail-trading]] are independent US teams that find low later returns for stocks retail traders favour. [[leung-2014-systematic-trading-omxh]] finds the same long-horizon sign in Finland with trader type observed, and the opposite sign in the first 1 to 3 months. [[jones-2025-retail-trading-china]] finds the sign depends on account size. All four are primary studies. The Finnish paper cites the 2008 study, but its full text could not be opened, so it is not counted as a replication. Nothing new tests the attention-spike version. No narrow version reaches solid, and the grade stays contested.

## What would change the grade

Up to solid:
- An independent team reproducing the split in the 2024 paper on other data: negative returns after heavy, concentrated retail buying, positive elsewhere.
- The same pattern outside the United States, or after 2020, or on a different broker's data.
- A meta-analysis of post-attention returns by horizon.

Down to dead: out-of-sample tests in which the most crowded retail buys show no abnormal return after costs, or evidence that the reversal reflects risk or data error and not attention.
