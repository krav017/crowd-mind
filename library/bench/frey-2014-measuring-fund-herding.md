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
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-20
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
  - 'http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf (200, 431,306 bytes, PDF, 37 pages): working-paper version dated 27 June 2012, same title, authors and abstract; section 2.2.1, pp. 6-8 read.'
  - 'http://hdl.handle.net/1893/11723 (200): University of Stirling repository record.'
  - 'https://econpapers.repec.org/article/eeeintfin/v_3a32_3ay_3a2014_3ai_3ac_3ap_3a219-239.htm (200): published abstract re-read.'
  changed:
  - 'Key findings: the direction of the bias is now recorded from the working-paper version (the traditional measure understates herding unless trades per stock are very many); its size stays not verified.'
  - 'Method: the working-paper page opened and what was read on it are recorded.'
  - 'What it changes in the map: one sentence added on what a downward bias implies.'
  - 'Cards that depend on it: the card and the claim that cite the note are now named.'
---
## Thesis
The standard measure of institutional herding is biased. The size of the bias depends on the data, so earlier findings of weak herding may partly reflect the yardstick.

## Method
The authors write down a simple model of how funds trade when some herding is present. They use it to work out what the traditional measure from [[lakonishok-1992-institutional-trading]] reports under known conditions. They derive a new statistic from the model and apply both to German mutual fund trades. Of the published article only the abstract was read. On 2026-12-20 the authors' working-paper version, dated 27 June 2012, was opened in the University of Stirling repository (http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf, 37 pages; same title, three authors and abstract). It was read for one point, the direction of the bias (section 2.2.1, pp. 6-8), and may differ in detail from the published text. Sample size and years were not read on an opened page.

## Key findings
- Under the model, the traditional measure gives biased results.
- The bias varies with features of the data set, so results from different samples are not directly comparable.
- The new measure is unbiased under the model and behaves better statistically in data sets of the usual size.
- In the German data the new measure shows herding patterns the old statistic misses.
- Direction of the bias, from the working paper (section 2.2.1, p. 7): with no herding the traditional measure averages zero, as it should. With herding it comes out below the true herding parameter unless a stock has a very large number of trades in the quarter, because the adjustment term corrects too much. The shortfall shrinks as trades per stock rise and grows with the true level of herding (p. 7). So a difference in measured herding between two samples can come from a difference in trading activity alone (p. 8).
- The size of the bias in real samples was not read. Not verified.

## Replication and critique
- No retraction (Crossref and OpenAlex records).
- The paper targets the measure used in [[lakonishok-1992-institutional-trading]] and [[wermers-1999-mutual-fund-herding]]. It does not re-run those samples.
- The new measure is unbiased only if the trading model is right. A different model of herding could give a different correction.
- The evidence is one national market.
- [[sias-2004-institutional-herding]] questions the same-quarter measure from another angle, by looking across quarters.

## What it changes in the map
The word "modest" in claims about institutional herding rests on one statistic. This paper gives a formal reason to distrust that statistic. It does not show that true herding is large. Under the authors' model the old statistic leans toward zero, so a low reading is a lower bound under that model; how far below the truth it sits in a given sample is not recorded here.

## Cards that depend on it
Institutional herding; herding measurement; evidence literacy for market studies. As of 2026-12-20 the card [[institutional-herding]] cites it and the ledger claim [[institutional-herding-is-modest]] lists it under `opposing`.
