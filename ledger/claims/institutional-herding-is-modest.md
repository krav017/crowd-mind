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
last_checked: 2026-12-20
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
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
- [[frey-2014-measuring-fund-herding]] goes at the measure itself. Under a simple model of fund trading, the same-quarter measure gives biased results, and the bias varies with features of the data set, so readings from different samples are not directly comparable. In German fund data its corrected measure shows herding the old statistic misses (note, Key findings; abstract only). The direction and size of the bias were not read on an opened page, and the correction holds only if the trading model is right.

Limits on both sides. Trading together is not proof of imitation; shared news gives the same pattern, as [[bikhchandani-2000-herd-behavior-financial-markets]] stresses. The theory in [[scharfstein-1990-herd-behavior-investment]] explains why managers might herd and says nothing about size. The sizes of the herding measures were not read on any opened page.

Why not solid: no replication, meta-analysis or preregistered study of herding in fund trading data is in the library, and the two supporting studies share a measure that later work disputes ([[frey-2014-measuring-fund-herding]], [[sias-2004-institutional-herding]]). The one replication held nearby is a laboratory market. Financial professionals seldom herded when the price adjusted to orders. They herded more, though less than theory predicts, when they could not tell whether an information event had happened ([[cipriani-2009-herding-professionals]], Method; Key findings; abstract only, no sample size). It repeats the same lab's student experiment with a new subject pool. It does not repeat the fund-holdings studies, so it says nothing about the size of herding in real portfolios or about the disputed measure. Why not dead: both findings are real and uncontradicted on their own terms.

## What would change the grade

Up to solid: a meta-analysis or a replication on fresh data, using both the same-quarter and the cross-quarter measure, that finds a small average effect with both.

Toward rewriting the claim: verified evidence that the same-quarter measure is biased toward zero. [[frey-2014-measuring-fund-herding]] goes part of the way: it shows a bias and that the old statistic misses herding in one national market. It does not show, on any page opened, that the bias runs toward zero in the samples behind this claim. So the test is not met on 2026-12-20. If a downward bias is confirmed, "modest" describes the measure and not the behaviour, and the grade falls to dead.
