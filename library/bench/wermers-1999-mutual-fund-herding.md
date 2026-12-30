---
id: wermers-1999-mutual-fund-herding
type: source-note
title: "Mutual Fund Herding and the Impact on Stock Prices"
authors: ["Wermers, Russ"]
year: 1999
venue: "The Journal of Finance, 54(2), 581-622"
doi_or_url: 10.1111/0022-1082.00118
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/0022-1082.00118
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
    - "4 percent over six months and 1975-1994 confirmed in the OpenAlex abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0207 (L-B)'
  opened:
  - 'https://econpapers.repec.org/article/eeeintfin/v_3a32_3ay_3a2014_3ai_3ac_3ap_3a219-239.htm (200): Frey, Herbst and Walter, abstract read.'
  changed:
  - 'Replication and critique: bullet added for the structural critique of the herding measure.'
  followup_2026_12_26:
    agent: librarian
    triage: 'work/resign-q-z-fails.md: second key on the in-place cut, and For the librarian item 1 (direction of the bias); phase 8 step 2, R1 follow-up item 3'
    opened:
    - 'http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf (200, 431,306 bytes, 36 pages), fetched 2026-12-26: Frey, Herbst and Walter, working paper dated 27 June 2012; section 2.2.1, pp. 6-8, with footnote 9 on p. 7, read.'
    - 'library note frey-2014-measuring-fund-herding, Key findings, as re-signed by the skeptic on 2026-12-26.'
    second_key: 'The cut of the sentence that the frey-2014 note does not hold the direction of the bias is right: that note holds it, and the working paper states it on pp. 6-7. Pass.'
    changed:
    - 'Replication and critique, Frey bullet: sentences added for the direction of the bias (downward when herding is present) and what it means for the low average reported here; the size for this sample is marked as not read.'
    - 'Status set to draft and reviewer cleared, because a sentence was added after the re-sign.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. New Frey, Herbst and Walter bullet checked against the frey-2014 note (the OpenAlex record for doi 10.1016/j.intfin.2014.05.006 has no abstract): biased under a simple trading model, bias varies with the data set. Fixed in place: the sentence that the frey-2014 note does not hold the direction of the bias was cut, because that note now records it from the working paper (section 2.2.1, p. 7). A cut only; nothing added.", verdict: minor}
skeptic_resign_followup_p8: {date: 2026-12-26, agent: skeptic, checked: "git diff 385627e read line by line: four sentences added to the Frey bullet in Replication and critique, all substance; nothing else in the body changed. Working paper fetched by the skeptic on 2026-12-26 from the Stirling repository URL in the librarian record (HTTP 200, 431,306 bytes, pdfinfo 36 pages, dated 27 June 2012) and read at each locator. Section 2.2.1, pp. 6-7: with herding the expected value of the traditional measure is biased downwards against the true parameter unless trades in a stock-quarter are extremely many; the direction sentence matches. 'Would understate, not overstate' follows from that and keeps the hedge 'under that model'; p. 8 of the working paper adds that the fall in measured herding in this study's Table 3 as the trade threshold rises would be sharper in the true parameter. Footnote 9, p. 7: mutual fund studies have trade counts in the plotted range where the bias is not negligible, with this study and Wylie 2005 cited; the sentence matches. No page read gives a size for this sample, as the note says. The direction also agrees with the frey-2014 note as re-signed today. No run of six or more words is shared with the working-paper text (own n-gram check); wording_check offline: 0 prose hits, 0 quote-rule hits. Frontmatter parses; required fields kept.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "Replication and critique: sias-2004-institutional-herding added, with what a same-quarter measure cannot show"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "the added bullet against the sias-2004 note (Thesis, Key findings, Replication and critique): cross-quarter demand, partly following others; same-quarter clustering in this study", verdict: pass}
---
## Thesis
Mutual funds herd little in the average stock. They herd much more in small stocks and among growth-oriented funds. Where they herd, prices move in the same direction afterwards and do not snap back within six months.

## Method
The study covers mutual fund trades over 20 years, 1975 to 1994. It measures whether funds trade a stock on the same side more than chance predicts, then tracks the later returns of stocks bought by herds and stocks sold by herds. Only the abstract was read.

## Key findings
- Little herding in the average stock.
- Herding is much higher in small stocks and where growth-oriented funds trade.
- Stocks that herds buy beat stocks that herds sell by 4 percent over the next six months.
- The gap is larger among small stocks.
- The author reads this as herding that speeds up price adjustment.

## Replication and critique
- No retraction (OpenAlex record).
- It confirms the low average found for pension funds in [[lakonishok-1992-institutional-trading]] with a different investor type and a longer sample. The two share a measure, so they share its blind spots.
- [[dasgupta-2011-trade-persistence]] finds the opposite sign at long horizons: stocks bought persistently over several quarters later underperform. Short-run continuation and long-run reversal can both be true.
- [[frey-2014-measuring-fund-herding]] shows that the herding measure used here is biased under a simple model of trading, and that the bias varies with features of the data set. Levels of herding from this measure are therefore hard to compare across samples. The 2012 working-paper version of that paper gives the direction (section 2.2.1, pp. 6-7; see that note). When funds do herd, the measure is expected to read below the true level unless a stock has a very large number of trades in the quarter. So under that model the low average reported here would understate true herding, not overstate it. The working paper cites this study as one where trades per stock sit in the range where the bias still matters (footnote 9, p. 7). The size of the shortfall for this sample was not read.
- [[sias-2004-institutional-herding]] asks a different question: does institutional demand for a stock follow institutional demand in the quarter before? It finds that it does, partly because institutions follow one another. The measure used here compares trades inside one quarter, so it cannot show that kind of following. Little herding in the average stock is therefore a result about this measure, not about every form of herding.
- A six-month window cannot rule out later reversal.

## What it changes in the map
Herding by funds is uneven. It concentrates where information is scarce. The short-run evidence fits information-driven trading better than a stampede.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[institutional-herding]]`; claims: `[[institutional-herding-is-modest]]`; other notes: `[[dasgupta-2011-trade-persistence]]`, `[[frey-2014-measuring-fund-herding]]`, `[[lakonishok-1992-institutional-trading]]`, `[[sias-2004-institutional-herding]]`.

Institutional herding; mutual funds; small stocks; price impact of herding; stabilising versus destabilising herds.
