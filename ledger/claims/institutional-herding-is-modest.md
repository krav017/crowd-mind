---
id: institutional-herding-is-modest
type: claim
claim: Institutional investors herd, but the measured effect is modest
grade: contested
supporting: [lakonishok-1992-institutional-trading, wermers-1999-mutual-fund-herding]
opposing: [sias-2004-institutional-herding, dasgupta-2011-trade-persistence, frey-2014-measuring-fund-herding]
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-26
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; the claim compared with the frey-2014, lakonishok-1992, wermers-1999, cai-2019, choi-2009 and cipriani-2009 notes as they stand today, and with the working paper itself, fetched by the librarian from the Stirling repository address in the note (HTTP 200, 431,306 bytes, 36 pages). Confirmed on the page: 0.027 with 52.7% and 47.3% (p. 4); zero expected value without herding and a reading below the true parameter with herding, by numerical evaluation (pp. 6-7); 0.0874 at 1,000 trades (footnote 9, p. 7); 1998 to 2004 (p. 12); 2.8 times (p. 13); means 0.0545 and 0.1526 (table 5, p. 31); the Wylie critique that runs the other way (pp. 3-4). Lists: 5 slugs exist, all verified true; units supporting 2, opposing 3. The 2026-12-26 history row is present.", verdict: fail, reasons: "The body and the 2026-12-26 history row say the bias result is not confirmed and is one team's result under one model. The same working paper reports a second analysis: footnote 8 (p. 7) says Bellando (2010) confirms the results with a slightly different approach, and footnote 5 (p. 4) calls it a complementary analysis in a slightly different model. That paper is unread and has no note (OpenAlex W1596646649, doi 10.2139/ssrn.1622700, record only). The claim must name the reported confirmation as reported and unread, in the first reason for the re-decision, in the limits of the Frey bullet, in the first test for dead and in the status line. Grade contested is not disputed: the second test for dead is on no page read. Exact corrections are in work/countersign-ledger-fails.md, item 1."}
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
  - {date: 2026-12-26, grade: contested, reason: "re-decided, grade kept. The test for dead named a downward bias in the same-quarter measure. The direction is now read, with two sizes, but it is one team's numerical result under one model, read in a working paper; no corrected measure has been applied to the United States samples behind the claim; and the same paper reports an earlier critique that runs the other way. Real evidence on both sides is contested, not dead. The test was too loose and is rewritten around size and a second team."}
  - {date: 2026-12-26, grade: contested, reason: "wording corrected after the librarian countersign failed it, grade kept. The row above calls the bias one team's result; that was too narrow. The working paper reports a second analysis (Bellando 2010) that confirms the bias with a different approach (footnote 8, p. 7; footnote 5, p. 4). That paper has no note and its text is unread, so the first test for dead is reported as met by the authors and is not verified. The same working paper reports that she disputes the authors' corrected measure (footnote 25, pp. 16-17), so the second test for dead now asks for more than that one measure. No corrected measure has been applied to the United States samples. Evidence on both sides is contested."}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0207 (L-B downstream, Frey, Herbst and Walter)'
  - 'absence-triage-T1: L-C class (twin of the lakonishok-1992 line that the abstract could not be opened)'
  opened:
  - 'library/bench/frey-2014-measuring-fund-herding.md, read in full (verified: true, evidence_type critique).'
  - 'https://econpapers.repec.org/RePEc:eee:intfin:v:32:y:2014:i:c:p:219-239 (200): abstract read; traditional measure biased under a simple trading model, bias depends on the data, new measure finds herding in German mutual funds that the old one misses. No direction of bias stated.'
  - 'https://api.openalex.org/works/doi:10.1016/j.intfin.2014.05.006 (200): record only, no abstract served; is_retracted false.'
  changes:
  - 'Against: one bullet added on the measure critique, with its limits.'
  - 'Why not solid: "later work" now links the two notes that dispute the measure.'
  - 'What would change the grade: the sentence that the abstract could not be opened is replaced by what the note shows and by a dated verdict on the test (not met).'
  lists: 'frey-2014-measuring-fund-herding added to opposing: it disputes the statistic that "modest" rests on.'
  grade_effect: none; contested stands. The dead test needs a bias toward zero; the note records a bias of unread direction.
  twins: 'python3 tools/twins.py --slug frey-2014-measuring-fund-herding: the copy in map/6-markets/herding/institutional-herding.md agrees; no other ledger file cites wermers-1999 or lakonishok-1992.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
  pass_2:
    date: 2026-12-20
    triage:
    - 'absence-triage-T3: T3-17 (A1105)'
    opened:
    - 'library/bench/cipriani-2009-herding-professionals.md, read in full (verified: true; note status draft; evidence_type replication; group cipriani-guarino-lab).'
    - 'https://api.openalex.org/works/doi:10.1162/jeea.2009.7.1.206 (200): abstract rebuilt; two treatments, seldom herd when the price adjusts, more herding under event uncertainty but less than theory predicts; no sample size; is_retracted false.'
    changes:
    - 'Why not solid: the absence line is scoped to fund trading data, and the one replication held nearby, a laboratory market with professionals, is described with what it does and does not repeat.'
    lists: 'unchanged. cipriani-2009 is in neither list: it tests herding by professionals in a laboratory market, not the size of herding in institutional holdings.'
    grade_effect: 'none; contested stands. Solid rule re-applied: the two supporting notes are primary studies that share one measure; neither is a replication, meta-analysis or large preregistered study. Listing the laboratory replication as support would meet the count in name only, because it replicates a different finding.'
    twins: 'python3 tools/twins.py --slug cipriani-2009-herding-professionals: map/6-markets/herding/institutional-herding.md line 66 already carries the same sentence; ledger/claims/rational-herding-and-fragile-cascades.md describes it as a same-lab replication, which agrees.'
  pass_3:
    date: 2026-12-26
    task: 'work/brief-ledger-r3.md item a; work/fix-librarian-A-handoffs.md, skeptic item 1; work/fix-theorist-3-handoffs.md, ledger owner item 1'
    opened:
    - 'library/bench/frey-2014-measuring-fund-herding.md, read in full as it stood on 2026-12-26 after the librarian added two sizes (verified: true; status draft, re-sign of the added sizes owed).'
    - 'library/bench/lakonishok-1992-institutional-trading.md, wermers-1999-mutual-fund-herding.md, sias-2004-institutional-herding.md, dasgupta-2011-trade-persistence.md, cai-2019-bond-herding.md and choi-2009-industry-herding.md, read as they stood on 2026-12-26 (all verified: true).'
    - 'http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf (200, 431,306 bytes, 36 pages, dated 27 June 2012), fetched by this skeptic on 2026-12-26. Pages read: 2 to 4, 6 to 8, 12 to 14, 21, 31 and 34.'
    confirmed_on_the_page:
    - 'pp. 6-7: with no herding the old measure has expected value zero; with herding its expected value is below the true parameter unless trades in a stock-quarter are extremely many; shown by numerical evaluation (appendix A, p. 21), not in closed form.'
    - 'Footnote 9, p. 7: expected reading 0.0874 at 1,000 trades; figure 1 settings on pp. 21 and 34 put true herding at 0.1. The footnote says trade counts in mutual fund studies are mostly in the plotted range and names the Wermers study.'
    - 'p. 13 and table 5, p. 31: German data, new measure on average 2.8 times the old; means 0.1526 and 0.0545; 1,865 stock-periods at the lowest threshold. p. 12: data for 1998 to 2004.'
    - 'p. 4: the working paper gives the pension-fund study''s overall measure as 0.027 with the 52.7% and 47.3% reading, as the lakonishok-1992 note now records.'
    - 'pp. 3-4: the working paper reports an earlier critique (limits on short selling, differences between managers) under which the old measure can show herding where none exists. This is not in the note; handed to the librarian.'
    changes:
    - 'Against, Frey bullet: the sentence that direction and size were not read is replaced by the direction, the two sizes and their limits, each with its locator.'
    - 'Limits: the sentence that no size of a herding measure was read is narrowed to the primary papers; the secondary report of 0.027 held in the lakonishok-1992 note is named. Two scope sentences added from the cai-2019 and choi-2009 notes.'
    - 'New paragraph "Re-decided on 2026-12-26" with the four reasons the grade stays contested and what the evidence does change.'
    - 'What would change the grade: the one-line test for dead is replaced by a two-part test (a second team or model; a corrected measure on United States data), a test in the other direction, and a dated status line.'
    lists: 'unchanged. cai-2019-bond-herding and choi-2009-industry-herding are named as scope limits and not listed: one is another asset class, the other is at industry level and shares an author with sias-2004.'
    grade_effect: 'none; contested stands. See the 2026-12-26 row in grade_history.'
    searched: 'library grep on 2026-12-26 for "herding measure", LSV, same-quarter and Lakonishok: 10 notes. The notes that cite frey-2014 are lakonishok-1992, wermers-1999, cai-2019, choi-2009 and hsieh-2020; none tests the bias or applies a corrected measure. No note on Wylie or Bellando is held (grep).'
    twins: 'python3 tools/twins.py --slug frey-2014-measuring-fund-herding, run 2026-12-26: the only copy outside library/ and this file is map/6-markets/herding/institutional-herding.md line 75, which gives the direction and no size. It agrees; an optional size sentence is in work/fix-skeptic-ledger-3-handoffs.md.'
    status_change: 'none. Stays draft; reviewer_agent left empty for the librarian countersign.'
  pass_4:
    date: 2026-12-26
    task: 'phase 8 step 3, item 1: the librarian countersign failed this claim (work/countersign-ledger-fails.md, item 1; librarian_countersign_p8 above).'
    opened:
    - 'library/bench/frey-2014-measuring-fund-herding.md, read in full as it stands on 2026-12-26 (verified: true; status verified). It does not yet hold the Bellando footnotes or the Wylie critique.'
    - 'http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf (200, 431,306 bytes, 36 pages), fetched again by this skeptic on 2026-12-26. Read in full: pp. 3, 4, 6, 7, 8, 16 and 17. Read for the entry only: reference list, p. 18.'
    - 'https://api.crossref.org/works/10.2139/ssrn.1622700 (200): record of Bellando (2010), one author, with an abstract. https://api.openalex.org/works/doi:10.2139/ssrn.1622700 (200): preprint, 2010, no abstract. HAL search API, record halshs-00517610 (200): same title, author and abstract. Full text not opened.'
    confirmed_on_the_page:
    - 'Footnote 8, p. 7, attached to the sentence on numerical evaluation: Bellando (2010) is said to confirm the authors'' results with a slightly different approach.'
    - 'Footnote 5, p. 4: Bellando (2010) is described as a complementary analysis that compares the old and the new measure inside a slightly different theoretical model.'
    - 'Footnote 25, starting on p. 16 and ending at the foot of p. 17: Bellando is reported to find the authors'' new measure biased in her more general model; the authors answer that she defines herding differently, and say her numbers show their measure captures the variance of buy probabilities in her model.'
    - 'Footnote 10, p. 7: the authors read a worked example in Wylie (2005) as fitting their numerical results, and say Wylie does not state the bias outright.'
    - 'Reference list, p. 18: Bellando, R. (2010), a working paper.'
    outside_find: 'Bellando (2010), doi 10.2139/ssrn.1622700. No library note; in neither list; not counted for any grade. Abstract read at Crossref and HAL on 2026-12-26: it credits the Frey team with showing the bias by simulation, offers a formal explanation and its own correction, says the Frey measure holds only under strong assumptions, and puts the true level between the two measures. It gives no size and no trade counts.'
    changes:
    - 'Against, Frey bullet, limits: the words that made the result one team''s without qualification now name the reported second analysis and the reported dispute over the corrected measure, each at its footnote.'
    - 'Re-decided paragraph: first reason rewritten; a fifth reason added on the dispute over the corrected measure; a dated paragraph added on why the grade stands after the correction.'
    - 'What would change the grade: first test for dead now says what the working paper reports and when it would count; second test tightened (the Frey measure alone no longer meets it); one way back toward the claim added; status line rewritten.'
    lists: 'unchanged. Bellando (2010) has no note and sits in no list.'
    grade_effect: 'none; contested stands. See the second 2026-12-26 row in grade_history.'
    searched: 'library grep on 2026-12-26 for Bellando and Wylie: no note for either; the names appear only in this claim''s records.'
    twins: 'python3 tools/twins.py --slug frey-2014-measuring-fund-herding, run 2026-12-26: 8 files. Outside library/ and this claim the only copy is map/6-markets/herding/institutional-herding.md, Best counter-evidence, Frey bullet. It gives the bias as a result under the authors'' model and names neither the reported second analysis nor the dispute over the corrected measure. Sentences are in work/fix-skeptic-ledger-4-handoffs.md.'
    status_change: 'none. Stays draft; reviewer_agent empty for a new librarian countersign.'
---
## Why this grade

How much herding you find depends on how you measure it. That makes "modest" a contested word.

For the claim:

- [[lakonishok-1992-institutional-trading]] studied 769 pension funds from 1985 to 1989. It found no substantial herding in single stocks within a quarter, except in small stocks.
- [[wermers-1999-mutual-fund-herding]] studied mutual funds from 1975 through 1994. It found little herding in the average stock and much more in small stocks and among growth funds. Stocks that herds bought beat stocks they sold by 4 percent over the next six months. The author reads that as herding speeding up price adjustment.

These two use different authors, different investors and different years. They share one measure: same-quarter clustering. A flaw in the measure would hit both.

Against:

- [[sias-2004-institutional-herding]] used a different test. Institutional demand in one quarter follows institutional demand in the quarter before, and part of that is institutions following each other. Momentum trading explains little of it. With this measure herding is present. The abstract gives no size, so it shows the same-quarter measure misses something, not that herding is large.
- [[dasgupta-2011-trade-persistence]] found that stocks bought by institutions for several quarters in a row later underperform. So the price effect is not harmless, at least in smaller stocks.
- [[frey-2014-measuring-fund-herding]] goes at the measure itself. Under a simple model of fund trading the same-quarter measure averages zero when there is no herding, as it should. When there is herding it reads low: its expected value sits below the true level unless a stock has a very large number of trades in the quarter, because the term that removes chance dispersion takes off too much (note, Key findings; working-paper version of 27 June 2012, section 2.2.1, pp. 6-7). The authors show this by numerical evaluation, not by a formula (p. 7; appendix A, p. 21). The shortfall shrinks as trades per stock rise and grows with true herding, so readings from two samples can differ through trading activity alone (pp. 7-8). The working paper gives two sizes. With true herding set at 0.1, the measure is still expected to read 0.0874 at 1,000 trades in a stock-quarter (footnote 9, p. 7; figure 1 settings, pp. 21 and 34). In German mutual fund data for 1998 to 2004 the authors' corrected measure averages 2.8 times the old one, 0.1526 against 0.0545 (section 3.2.1, p. 13; table 5, p. 31). The authors add that trade counts in mutual fund studies, the Wermers study among them, mostly lie where the shortfall is not negligible (footnote 9). Limits: one team's result on the pages read, with a second analysis reported there and not read in full (Bellando 2010, footnote 8, p. 7); one model and one national market; the corrected measure is right only if the trading model is right, and the working paper itself reports a dispute over it (footnote 25, pp. 16-17); both sizes come from the working paper, and of the published article only the abstract was read; the paper does not re-run the United States samples.

Limits on both sides. Trading together is not proof of imitation; shared news gives the same pattern, as [[bikhchandani-2000-herd-behavior-financial-markets]] stresses. The theory in [[scharfstein-1990-herd-behavior-investment]] explains why managers might herd and says nothing about size. The sizes of the two United States readings were not read in the primary papers. One secondary report is held: the Frey working paper gives the pension-fund study's overall measure as 0.027, which that study's authors read as 52.7% of managers moving one way in an average stock and 47.3% the other way when an even split is expected ([[lakonishok-1992-institutional-trading]], Key findings; working paper, section 2.1, p. 4; not checked against the primary text). Scope: both supporting studies are about stocks. In United States corporate bonds institutions herd substantially more than the levels reported for stocks ([[cai-2019-bond-herding]], Key findings; abstracts only, no figure). At industry level the share of institutions buying an industry correlates 40% on average with the same share a quarter earlier ([[choi-2009-industry-herding]], Key findings; abstract only; it shares an author with the Sias study).

Why not solid: no replication, meta-analysis or preregistered study of herding in fund trading data is in the library, and the two supporting studies share a measure that later work disputes ([[frey-2014-measuring-fund-herding]], [[sias-2004-institutional-herding]]). The one replication held nearby is a laboratory market. Financial professionals seldom herded when the price adjusted to orders. They herded more, though less than theory predicts, when they could not tell whether an information event had happened ([[cipriani-2009-herding-professionals]], Method; Key findings; abstract only, no sample size). It repeats the same lab's student experiment with a new subject pool. It does not repeat the fund-holdings studies, so it says nothing about the size of herding in real portfolios or about the disputed measure. Why not dead: see the next paragraph.

Re-decided on 2026-12-26. Until today this file said a confirmed downward bias would send the grade to dead. The direction is now read, with two sizes. The grade stays contested, for five reasons. The first was corrected later the same day and the fourth was added then: the librarian countersign found that this file called the result one team's without naming the second analysis the working paper reports.

- The result is not confirmed on any page read in full. The working paper reports a second analysis by another author, Bellando (2010, a working paper, doi 10.2139/ssrn.1622700). It is said to confirm the authors' results with a slightly different approach (footnote 8, p. 7) and to compare the old and the new measure inside a slightly different theoretical model (footnote 5, p. 4). That is the Frey team's report of her work, not a reading of it. The library holds no note for that paper and its text was not opened. Its abstract was read as an outside find (skeptic, 2026-12-26, Crossref record for the DOI and HAL record halshs-00517610). The abstract credits the Frey team with showing the bias by simulation, offers a formal explanation of it and proposes its own correction. It gives no size and no trade counts. An outside find with no note is not support and moves no grade. The authors also read a worked example in an earlier critique, Wylie (2005), as fitting their numbers (footnote 10, p. 7); that paper is unread and has no note. No note in the library repeats the result with a second model or a second team (searched: library grep 2026-12-26 for "herding measure", LSV, same-quarter and Lakonishok, 10 notes; the five notes that cite the Frey note are lakonishok-1992, wermers-1999, cai-2019, choi-2009 and hsieh-2020, and none tests the bias; the other four are bernhardt-2006, bikhchandani-2000, roider-2016 and sias-2004).
- No note records a corrected measure applied to the United States pension or mutual fund data behind the claim (searched: the same 10 notes; the bikhchandani-2000 note carries a pointer to a 2010 book chapter that blames flawed measures, which has no note and is not cited here). The German ratio of 2.8 cannot be carried over, because the shortfall depends on trades per stock and on the true level.
- A flaw in the other direction is also on record. The working paper's own review of earlier work reports a critique under which limits on short selling and differences between managers can make the old measure show herding where there is none (pp. 3-4, read by the skeptic on 2026-12-26; not yet in the note, and the library holds no note on that critique). So which way the reading errs depends on the model of trading.
- The corrected measure is itself disputed. The working paper reports that Bellando finds the authors' new measure biased in her more general model. The authors answer that she defines herding differently, and that her numbers show their measure captures the spread of buy probabilities in her model (footnote 25, which starts on p. 16 and ends on p. 17, read in full on 2026-12-26). Her abstract, the outside find above, says the new measure is right only when strong assumptions hold and puts the true level between the old measure and the new one. If that holds, the German ratio of 2.8 is a ceiling on the gap and not the gap. Neither side of this dispute was read past a footnote and an abstract.
- The old test was too loose. It asked for direction only. A measure that reads 0.0874 against 0.1 leaves "modest" standing. A measure that reads at about a third of the corrected level, as in the German data, does not. Size decides, and the size for the United States samples is on no page read.

What the new evidence does change: under the authors' model a low same-quarter reading is a lower bound. "Modest" is a fact about that reading. It is not yet a fact about the behaviour. The two supporting findings stay real as readings, and nothing in the library refutes them, so the claim is not dead. It has real evidence on both sides, which is contested.

Re-decided again on 2026-12-26, after the correction. The grade stays contested. A reported second analysis changes one thing: the direction of the bias is no longer one team's result with nothing beside it. It does not supply what `dead` needs. `dead` means the claim as stated failed replication or was refuted. Neither supporting reading has failed anywhere: no page read re-runs the United States samples. The size of the shortfall at their trade counts is on no page read. The one corrected measure applied to data is disputed, and the dispute is reported to come from the same author whose work is reported to confirm the bias. A critique that runs the other way is also on record. Not solid, for the reasons already given: no replication, meta-analysis or large preregistered study of fund trading data is in the library. Two supporting units and three opposing units, each with real evidence, is contested.

## What would change the grade

Up to solid: a meta-analysis or a replication on fresh fund data that reports the same-quarter measure beside a corrected or cross-quarter measure and finds a small level with both.

Down to dead, both needed:

- A second team, with its own model or simulation, finds that the same-quarter measure reads low at the trade counts of fund studies. The working paper reports such a result (Bellando 2010; footnote 8, p. 7). It counts only once that paper is read in full and has a verified note. A footnote in the paper it is said to confirm is not a second team's page.
- A corrected measure, applied to United States pension or mutual fund trades, gives an average level at least twice the old reading on the same data. If that measure is the Frey one, a second corrected measure by another author must clear the same mark on the same data, because the Frey measure is disputed (footnote 25, pp. 16-17).

Either one alone keeps the grade at contested. The claim sentence would then be rewritten to say that the same-quarter reading is low, not that herding is modest.

Does this test still stand? Yes, with the second part tightened on 2026-12-26. The first part asks for a second team, and a report of one is on the page. A report is not a reading, so the part is not met; it would be met by a note, without any change to the test. The second part, as first written, could have been met by a measure that overstates herding. The working paper reports exactly that objection to its own measure, so the part now asks for two corrected measures when one of them is the Frey measure.

Back toward the claim: a page showing that the shortfall is small at the trade counts of the pension and mutual fund samples; a tested critique showing that the authors' model misstates how funds trade; or a read analysis showing that the corrected measure overstates herding at those trade counts.

Status on 2026-12-26, second pass: the direction is shown under one model (working paper, pp. 6-7). Sizes are read for one simulated setting and one market. The first bullet for dead is reported as met by the authors and is not verified here: of the Bellando paper only the abstract was read, as an outside find, and it gives no trade counts. The second bullet is not met. Unread: the Bellando paper beyond its abstract, the Wylie paper, the published 2014 article beyond its abstract, and the two primary United States papers beyond their abstracts.
