---
id: frey-2014-measuring-fund-herding
type: source-note
title: "Measuring mutual fund herding - A structural approach"
authors: ["Frey, Stefan", "Herbst, Patrick", "Walter, Andreas"]
year: 2014
venue: "Journal of International Financial Markets, Institutions and Money, 32, 219-239"
doi_or_url: 10.1016/j.intfin.2014.05.006
verified: true
verified_via: https://econpapers.repec.org/article/eeeintfin/v_3a32_3ay_3a2014_3ai_3ac_3ap_3a219-239.htm
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: critique
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record and abstract re-fetched by the skeptic on 2026-12-13; title, authors, venue, volume and pages match. No retraction flag in OpenAlex; no update notice in Crossref. Abstract read on EconPapers. evidence_type critique is honest: the paper is a methods critique of the same-quarter measure. Direction of bias correctly left unstated."
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'fix-skeptic-ledger-handoffs, For the librarian item 4 (direction of the bias; W30 note extension)'
  opened:
  - 'http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf (200, 431,306 bytes, PDF, 36 pages): working-paper version dated 27 June 2012, same title, authors and abstract; section 2.2.1, pp. 6-8 read.'
  - 'http://hdl.handle.net/1893/11723 (200): University of Stirling repository record.'
  - 'https://econpapers.repec.org/article/eeeintfin/v_3a32_3ay_3a2014_3ai_3ac_3ap_3a219-239.htm (200): published abstract re-read.'
  changed:
  - 'Key findings: the direction of the bias is now recorded from the working-paper version (the traditional measure understates herding unless trades per stock are very many); its size stays not verified.'
  - 'Method: the working-paper page opened and what was read on it are recorded.'
  - 'What it changes in the map: one sentence added on what a downward bias implies.'
  - 'Cards that depend on it: the card and the claim that cite the note are now named.'
  followup_2026_12_26:
    agent: librarian
    triage: 'phase 8 step 2, R1 follow-up item 2: the two sizes the skeptic listed in skeptic_resign_p8 as not in the note'
    opened:
    - 'http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf (200, 431,306 bytes, 36 pages), fetched 2026-12-26. Read: footnote 9 on p. 7; figure 1 notes on p. 34; appendix A parameter list on p. 21; section 3.1 on p. 12; section 3.2.1 on p. 13; table 5 on p. 31.'
    confirmed:
    - 'Footnote 9, p. 7: expected value 0.0874 at 1,000 trades. The true parameter 0.1 is not in the footnote; it is in the figure 1 notes (p. 34, 10%) and appendix A (p. 21).'
    - 'Section 3.2.1, p. 13: new measure on average 2.8 times the traditional one. Table 5, p. 31: mean estimates 0.1526 and 0.0545 over six thresholds; 1,865 stock-periods at the lowest threshold.'
    - 'Section 3.1, p. 12: data cover 1998 to 2004; trades inferred from half-yearly holdings.'
    changed:
    - 'Key findings: two bullets added for the two sizes, each marked as a working-paper figure with its locator; the bullet that no size was read is replaced by what is still unread.'
    - 'Method: the pages read on 2026-12-26 are recorded; the sentence that sample size and years were not read is replaced by the period and the stock-period count from the working paper.'
    - 'What it changes in the map: the last sentence now gives the German ratio and says the United States gap is not recorded.'
    - 'Status set to draft and reviewer cleared for a new countersign.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Working paper re-fetched 2026-12-26 from the Stirling repository URL in the note (HTTP 200, 431,306 bytes, dated 27 June 2012; pdfinfo: 36 pages) and section 2.2.1 read on pp. 6-8. It states: under the authors' simple structural model (equations 1 and 2), with no herding the traditional measure has expected value zero (p. 6); with herding its expected value is biased downwards relative to the true herding parameter unless trades in a stock-quarter are extremely many, because the adjustment factor overcorrects (p. 7); the result is numerical, not closed-form (p. 7, appendix A); the bias falls with trades per stock and rises with true herding (p. 7, figure 2); so differences between samples can reflect trading activity alone (pp. 7-8). Every sentence of the new bullet and of the added map sentence matches. Published abstract re-read at EconPapers: unchanged. Fixed in place: page count 37 to 36 (two places); locators 'p. 7' to 'pp. 6-7' and 'p. 8' to 'pp. 7-8'; 'it comes out below' to 'its expected value lies below'. Not in the note, for the librarian: the paper does give sizes (footnote 9, p. 7: expected statistic 0.0874 at 1,000 trades, with figure 1 set at true herding 0.1; section 3.2.1, p. 13: in the German data the new measure averages 2.8 times the traditional one).", verdict: minor}
skeptic_resign_followup_p8: {date: 2026-12-26, agent: skeptic, checked: "git diff 385627e read line by line: Method, three Key findings bullets and one map sentence changed, all substance. Working paper fetched by the skeptic on 2026-12-26 from the Stirling repository URL in the note (HTTP 200, 431,306 bytes, pdfinfo 36 pages, dated 27 June 2012; printed page numbers equal PDF page numbers) and every figure read at its locator. Footnote 9, p. 7: at 1,000 trades the expected statistic is 0.0874; trade counts in mutual fund studies are generally inside the plotted range, so the bias is not negligible (Wermers 1999 and Wylie 2005 cited). The footnote does not give the true parameter; it hangs on the figure 1 paragraph. Figure 1 notes, p. 34: true parameter 10%. Appendix A, p. 21: figure 1 uses 2 to 40 trades, buy probability 0.5, herding 0.1. Recomputed by the skeptic from appendix A, equation 11, with exact binomial sums at 1,000 trades and buy probability 0.5: 0.0874 at a true parameter of 0.1 (0.0374 at 0.05, 0.1374 at 0.15), so the footnote value belongs to 0.1. Section 3.2.1, p. 13: the new measure is on average 2.8 times the traditional one. Table 5, p. 31: six thresholds (3, 5, 10, 15, 20, 25 or more trades); mean estimates 0.0545 for the traditional and 0.1526 for the new measure, and 0.1526 over 0.0545 is 2.80, so '2.8 times as large' is the right reading; 1,865 stock-periods in the row for three or more trades. Section 3.1, p. 12: data extended to cover 1998 to 2004; trades inferred from changes in semi-annual holdings; a stock-period needs at least three funds. No size for a United States sample is on pp. 4-8, 12-14, 21, 31 or 34, as the note says. Working-paper abstract (p. 1) compared with the published abstract re-fetched at EconPapers: same text. OpenAlex record for the DOI: three authors, volume 32, pages 219-239, not retracted. No run of six or more words is shared with the working-paper text (own n-gram check; wording_check offline holds no text for this note: 0 prose hits, 0 quote-rule hits). Frontmatter parses; required fields kept. Not checked: the published article, which is paywalled; both sizes stay working-paper figures, as the note says.", verdict: pass}
---
## Thesis
The standard measure of institutional herding is biased. The size of the bias depends on the data, so earlier findings of weak herding may partly reflect the yardstick.

## Method
The authors write down a simple model of how funds trade when some herding is present. They use it to work out what the traditional measure from [[lakonishok-1992-institutional-trading]] reports under known conditions. They derive a new statistic from the model and apply both to German mutual fund trades. Of the published article only the abstract was read. On 2026-12-20 the authors' working-paper version, dated 27 June 2012, was opened in the University of Stirling repository (http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf, 36 pages; same title, three authors and abstract). It may differ in detail from the published text. On 2026-12-20 it was read for the direction of the bias (section 2.2.1, pp. 6-8). On 2026-12-26 it was fetched again and read for two sizes (footnote 9 on p. 7, the notes to figure 1 on p. 34 and appendix A on p. 21; section 3.2.1 on p. 13 and table 5 on p. 31) and for the data (section 3.1, p. 12). The working paper says the German data cover 1998 to 2004 and that trades are inferred from changes in fund holdings reported twice a year (p. 12). Its table 5 counts 1,865 stock-periods in which at least three funds traded (p. 31). The number of funds is not recorded here.

## Key findings
- Under the model, the traditional measure gives biased results.
- The bias varies with features of the data set, so results from different samples are not directly comparable.
- The new measure is unbiased under the model and behaves better statistically in data sets of the usual size.
- In the German data the new measure shows herding patterns the old statistic misses.
- Direction of the bias, from the working paper (section 2.2.1, pp. 6-7): with no herding the traditional measure averages zero, as it should. With herding its expected value lies below the true herding parameter unless a stock has a very large number of trades in the quarter, because the adjustment term corrects too much. The shortfall shrinks as trades per stock rise and grows with the true level of herding (p. 7). So a difference in measured herding between two samples can come from a difference in trading activity alone (pp. 7-8).
- Size under the model, a working-paper figure (footnote 9, p. 7): with 1,000 trades in a stock-quarter the traditional measure is still expected to read only 0.0874. The footnote hangs on the discussion of figure 1, which sets true herding at 0.1, or 10% (figure notes, p. 34; appendix A, p. 21); the footnote does not restate that value. The figure itself plots 2 to 40 trades (p. 21), and no value was read off it. The authors add that trade counts in mutual fund studies mostly fall inside the plotted range, so they do not treat the bias as negligible (footnote 9).
- Size in the German data, a working-paper figure (section 3.2.1, p. 13): averaged over six minimum-trade thresholds, the new measure comes out 2.8 times as large as the traditional one. Table 5 (p. 31) gives the two mean estimates as 0.1526 and 0.0545.
- Both sizes come from the 2012 working paper and were not checked against the published article. The size of the shortfall in the United States samples of the earlier studies is not on any page read. Not verified.

## Replication and critique
- No retraction (Crossref and OpenAlex records).
- The paper targets the measure used in [[lakonishok-1992-institutional-trading]] and [[wermers-1999-mutual-fund-herding]]. It does not re-run those samples.
- The new measure is unbiased only if the trading model is right. A different model of herding could give a different correction.
- The evidence is one national market.
- [[sias-2004-institutional-herding]] questions the same-quarter measure from another angle, by looking across quarters.

## What it changes in the map
The word "modest" in claims about institutional herding rests on one statistic. This paper gives a formal reason to distrust that statistic. It does not show that true herding is large. Under the authors' model the old statistic leans toward zero, so a low reading is a lower bound under that model. In the one market the authors analyse, the corrected measure averages 2.8 times the old one (working paper, p. 13). How far the old statistic sits below the truth in the United States samples is not recorded here.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[institutional-herding]]`; claims: `[[institutional-herding-is-modest]]`; other notes: `[[cai-2019-bond-herding]]`, `[[choi-2009-industry-herding]]`, `[[hsieh-2020-attention-herding]]`, `[[lakonishok-1992-institutional-trading]]`, `[[wermers-1999-mutual-fund-herding]]`.

Institutional herding; herding measurement; evidence literacy for market studies. As of 2026-12-20 the card [[institutional-herding]] cites it and the ledger claim [[institutional-herding-is-modest]] lists it under `opposing`.
