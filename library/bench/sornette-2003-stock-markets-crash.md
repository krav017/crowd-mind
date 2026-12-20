---
id: sornette-2003-stock-markets-crash
type: source-note
title: "Why Stock Markets Crash: Critical Events in Complex Financial Systems"
authors: ["Sornette, Didier"]
year: 2003
venue: Princeton University Press
doi_or_url: 10.1515/9781400829552
verified: true
verified_via: https://api.crossref.org/works/10.1515/9781400829552
verified_on: 2026-12-13
unverified_reason:
access: book
tier: bench
evidence_type: book
independence_group: sornette-lppl
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0115 (L-B); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1080/14697680500511017 (200): Chang and Feigenbaum, abstract read.'
  - 'https://econpapers.repec.org/article/eeefinana/v_3a30_3ay_3a2013_3ai_3ac_3ap_3a287-297.htm (200): Bree and Joseph, abstract read; 7 of 11 crashes.'
  changed:
  - 'Replication and critique: bullet added for the Bayesian test of the log-periodic model; the 2013 Hang Seng test named by DOI is now a link to its note.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note. New Chang and Feigenbaum bullet checked sentence by sentence against the abstract re-fetched at OpenAlex (doi 10.1080/14697680500511017): S&P 500 before October 1987, null model ahead on marginal likelihood without crash probabilities, JLS ahead with them only if classical results are ignored, negligible information on the frequency parameter. Bree bullet unchanged apart from the link.", verdict: pass}
---
## Thesis
A crash is not caused by the news of the final days. It is the end point of a bubble built over months or years by traders imitating one another. This cooperative speculation shows up as an accelerating price rise, and the market becomes unstable in the way a physical system does near a critical point.

## Method
A book that applies complex-systems physics to price histories. The publisher abstract names the Dutch tulip episode of 1637, the South Sea Bubble of 1720, October 1929 and October 1987 as cases. The fitting tool, known in the literature as the log-periodic power law (LPPL), comes from papers by Sornette, Johansen and Ledoit. Record note: Open Library lists a November 2002 release and a 2003 imprint with Library of Congress number 2002024336. The DOI is the 2009 e-book. OpenAlex resolves it to a second DOI for the same book (10.23943/princeton/9780691175959.001.0001).

## Key findings
- The root cause of a crash is internal: positive feedback and herding, not an outside shock.
- Bubbles are claimed to leave a detectable signature before they end.
- The book also offers long-range forecasts, including an end of the growth era near 2050.
- No fitted parameters or hit rates were read on an opened page. Not verified.

## Replication and critique
- No retraction (OpenAlex record, https://api.openalex.org/works/doi:10.1515/9781400829552).
- Laloux, Potters, Cont, Aguilar and Bouchaud (1999, Europhysics Letters, DOI 10.1209/epl/i1999-00122-9; arXiv cond-mat/9804111) reviewed the crash-prediction claims critically. They reported that the October 1997 fall did not fit the pattern. Johansen published a comment (DOI 10.1209/epl/i2002-00381-x) and the authors answered it (DOI 10.1209/epl/i2002-00669-3). Neither text was read.
- [[chang-2006-bayesian-log-periodic]] ran a Bayesian test of the model on the S&P 500 before the October 1987 crash. With crash probabilities left out, a rival model with no log-periodic term had the higher marginal likelihood. With them, the log-periodic model won only when what classical methods show was set aside. The data said almost nothing about the oscillation frequency. Only the abstract was read.
- [[bree-2013-lppl-testing]] (arXiv 1002.1010) tested the model on the Hang Seng index from 1970 to 2008. Of 11 crashes, 7 had parameters inside the ranges set by Johansen and Sornette. The authors note the ranges were set after the fact. They conclude the proposed mechanism is not supported and the fit is only partly supported.
- The book's historical cases, the tulip episode above all, need their own check against archival work before reuse. Not checked here.
- All supporting LPPL papers come from one research group. Count them as one source.

## What it changes in the map
It gives a mechanism story for bubbles: imitation creates feedback, feedback creates fragility. Timing claims stay contested. This note describes a model and its record. It is not guidance to buy or sell.

## Cards that depend on it
Herding and positive feedback in markets; bubble formation; log-periodic power law; crash predictability; endogenous versus exogenous shocks.
