---
id: retail-attention-herds-predict-poor-returns
type: claim
claim: Stocks bought in retail attention herds earn poor subsequent returns
grade: contested
supporting: [barber-2022-attention-induced-trading, barber-2009-retail-trades-move-markets, barber-2024-resolving-paradox, da-2011-in-search-of-attention, cookson-2024-social-signal]
opposing: [welch-2022-robinhood-crowd, kelley-2013-how-wise-are-crowds, boehmer-2021-tracking-retail, gargano-2018-pay-attention]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; three changed passages. Ardia sentences against the ardia-2025 note (Method; Key findings; Replication and critique): rerun of the 2010 to 2015 analysis on 2016 to 2021, signal much weaker, past imbalance no longer predicts weekly returns of large-cap stocks, the long-short sort no longer earns a return, the two signing methods disagree in the later years and the quote-midpoint method backs the original results more strongly, little change for 2010 to 2015, most of the gap traced to wider bid-ask spreads, arXiv and published abstracts only with no effect sizes: all match. The closing reading (the counter-evidence depends on period and signing rule) follows from those bullets. Barber 2009 and Da 2011 rewordings against their notes: 4.4 percentage points over the following year; Google search volume, 2004 to 2008, Russell 3000 stocks, 2-week rise and reversal within the year: same meaning as before. Lists: 7 slugs exist, all verified true (kelley-2013 reads draft pending the g-k signatures). ardia-2025 in neither list is fair. Units: supporting 3, opposing 3. Grade contested follows. History rows for solid and contested on 2026-12-13 present. wording_check offline cross: 0 prose hits.", verdict: pass}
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
  pass_2:
    date: 2026-12-26
    task: 'work/brief-ledger-r3.md item b; work/fix-librarian-A-handoffs.md, skeptic item 2; work/fix-theorist-3-handoffs.md, ledger owner item 2'
    opened:
    - 'library/frontier-2020s/ardia-2025-revisiting-retail-order-imbalance.md, read in full as it stood on 2026-12-26 (verified: true; status verified, re-signed today).'
    - 'https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s11408-025-00487-4?fields=title,abstract (200), fetched 2026-12-26: published abstract read. The quote-midpoint method leaves the 2010 to 2015 conclusions materially unchanged and gives stronger support for the original results in 2016 to 2021; the gap between methods is put down largely to bid-ask spreads, wider on average in the later period.'
    changes:
    - 'Counter-evidence, Boehmer passage: three sentences added on the direction of the method gap, the unchanged first period and the bid-ask spread explanation; the locator now names both abstracts; the closing sentence says which rule the fading holds under.'
    - 'Support paragraphs: two runs of 8 and 7 tokens shared with the barber-2009 and da-2011 abstracts reworded (python3 tools/wording_check.py --offline --cross, run 2026-12-26). No number, date or direction changed.'
    closes: 'the not_applied line above (the note now records the direction).'
    lists: unchanged.
    grade_effect: 'none; contested stands. The addition makes one opposing source less weak than the sentence implied; it adds nothing on returns after attention herds.'
    twins: 'python3 tools/twins.py --slug ardia-2025-revisiting-retail-order-imbalance, run 2026-12-26: the cards retail-herding and noise-traders already give the direction (theorist third pass); the copies in frontier/frontier-retail-investors-and-social-finance.md and frontier/review.md say only that the measure is sensitive to period and signing method, which holds. No handoff.'
    status_change: 'none. Stays draft; reviewer_agent left empty for the librarian countersign.'
carryback_p8: {date: 2026-12-27, added: [cookson-2024-social-signal, gargano-2018-pay-attention, hsieh-2020-attention-herding], thin_lines_changed: 3, note: "hsieh-2020 in the body only: it tests no later returns"}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All cited notes opened with their critique sections; cards retail-herding, attention-driven-trading and meme-stocks compared. Units by hand: 3 for (Barber team; Da; Cookson), 4 against (Welch; Kelley; Boehmer; Gargano). Contested stands. Carryback at 3: jin-2026 is left and concerns comment tone, not attention herds. wording_check --offline --cross: 0 prose hits.", verdict: pass}
---
## Why this grade

The claim holds in a narrow form and fails in a broad one.

Support. [[barber-2022-attention-induced-trading]] found that each day's most-bought Robinhood stocks had an average abnormal return of -4.7% over the next 20 days. [[barber-2009-retail-trades-move-markets]] found that stocks individuals bought heavily trailed those they sold heavily by 4.4 percentage points over the following year. [[barber-2024-resolving-paradox]] built long-short strategies on the extremes of retail order imbalance. They earned -14.8% a year among stocks with heavy retail trading, and +6.6% among other stocks. These three share one research team. [[barber-2008-all-that-glitters]], same team, shows attention-driven buying only and reports no return result.

Two other teams agree on the sign. [[da-2011-in-search-of-attention]] used Google search volume, 2004 to 2008, for stocks in the Russell 3000 index. A search spike was followed by a 2-week price rise and a reversal within the year. [[cookson-2024-social-signal]] counted messages on Twitter, StockTwits and Seeking Alpha from 2012 to 2021: more attention to a stock went with a lower return the next day. Both measure attention, not purchases. [[hsieh-2020-attention-herding]] ties search volume to more herding by individual investors, but tests no later returns.

Counter-evidence. [[kelley-2013-how-wise-are-crowds]] found net retail buying went with higher returns the next month, with no reversal. [[boehmer-2021-tracking-retail]] found about 10 basis points of outperformance over the next week. Its method for flagging retail trades was later shown to mis-sign many of them. A re-run on 2016 to 2021 found the signal much weaker under the original method: past retail imbalance no longer predicted weekly returns of large-cap stocks, the long-short sort on it stopped earning a return, and the two ways of flagging retail trades led to different conclusions for those years. The quote-midpoint method backed the original results more strongly than the original flagging rule did. For 2010 to 2015 the choice of method changed little. The authors trace most of the gap between the two methods to bid-ask spreads, which were wider on average in the later years ([[ardia-2025-revisiting-retail-order-imbalance]], Key findings; arXiv and published abstracts only, no effect sizes). So this piece of counter-evidence depends on the period and on how retail trades are signed: it fades after 2015 under the rule the original study used, and fades less under the other rule. [[welch-2022-robinhood-crowd]] found the pooled Robinhood portfolio did well from mid-2018 to mid-2020. It uses the same holdings data as the 2022 Barber paper. The 2009 Barber paper itself shows the sign flips: bought stocks did well the following week. [[gargano-2018-pay-attention]] finds that brokerage clients who pay more attention do better, through attention-grabbing stocks that keep gaining for up to six months. There the investor chooses what to study, and the link is a correlation.

So horizon, concentration and the kind of attention decide the sign. Poor returns appear for the most crowded, attention-driven buys at horizons of weeks to a year, and for the day after heavy message traffic. A 2026 working paper recorded in the [[barber-2022-attention-induced-trading]] note, not peer reviewed and limited to 57 stocks, fits: popularity changes in general predicted nothing, while the top 5% of daily jumps trailed by about 0.95 points over the next week. Ordinary retail order flow shows the opposite at short horizons.

Solid needs a replication, a meta-analysis or a large preregistered study. None was found. This describes a mechanism. It is not a trading rule.

New search, 2026-12-13. Four notes were added and passed review. [[hvidkjaer-2008-small-trades]] and [[han-2013-speculative-retail-trading]] are independent US teams that find low later returns for stocks retail traders favour. [[leung-2014-systematic-trading-omxh]] finds the same long-horizon sign in Finland with trader type observed, and the opposite sign in the first 1 to 3 months. [[jones-2025-retail-trading-china]] finds the sign depends on account size. All four are primary studies. The Finnish paper cites the 2008 study, but its full text could not be opened, so it is not counted as a replication. None of the four tests the attention-spike version; the Cookson paper, added on 2026-12-27, does so one day ahead only. No narrow version reaches solid, and the grade stays contested.

## What would change the grade

Up to solid:
- An independent team reproducing the split in the 2024 paper on other data: negative returns after heavy, concentrated retail buying, positive elsewhere.
- The same split outside the United States, or after 2020, or on a different broker's data. The Finnish paper shows the split by horizon, not the split by crowding.
- A meta-analysis of post-attention returns by horizon.

Down to dead: out-of-sample tests in which the most crowded retail buys show no abnormal return after costs, or evidence that the reversal reflects risk or data error and not attention.
