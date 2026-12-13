---
id: bubbles-are-identifiable-in-advance
type: claim
claim: Asset bubbles can be identified before they burst
grade: contested
supporting: [greenwood-2019-bubbles-for-fama, phillips-2011-explosive-behavior, shiller-2015-irrational-exuberance, sornette-2003-stock-markets-crash, brunnermeier-2004-hedge-funds-bubble]
opposing: [fama-2014-two-pillars, goetzmann-2015-bubble-investing, bree-2013-lppl-testing, chang-2006-bayesian-log-periodic]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-13
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
---
## Why this grade

Raised risk can be flagged. The date of the burst cannot. Even the raised risk is disputed.

For the claim:

- [[greenwood-2019-bubbles-for-fama]] studied United States industries from 1926 to 2014. A sharp run-up predicts a substantially higher chance of a crash. Volatility, turnover and share issuance add information. The same paper concedes that run-ups do not predict low average returns.
- [[phillips-2011-explosive-behavior]] dated the start of explosive Nasdaq prices to mid-1995. That was done after the event. The abstract read gives no date for the collapse and no false-alarm rate.
- [[shiller-2015-irrational-exuberance]] argues from valuation ratios over horizons of ten to twenty years. The book was not opened; the horizon comes from a secondary summary recorded in the note.
- [[sornette-2003-stock-markets-crash]] claims a log-periodic signature before crashes. Its support comes from one research group.
- [[brunnermeier-2004-hedge-funds-bubble]] found hedge funds rode technology stocks up and cut positions before the falls. Some participants seem to have known.

Against:

- [[fama-2014-two-pillars]] argues nobody has shown that price declines are predictable. Shiller's December 1996 warning came at an index of 1518. The March 2003 low was 1739.
- [[goetzmann-2015-bubble-investing]] counted booms across world markets. A boom raises crash risk only slightly. About 10% of doublings were given back.
- [[bree-2013-lppl-testing]] tested the log-periodic model on 11 Hang Seng crashes. Only 7 fit the published parameter ranges. The same paper grants that the fit could have predicted the 2008 fall in that index.
- [[chang-2006-bayesian-log-periodic]] tested the 1987 crash. With crash probabilities left out, a model with no log-periodic term fits better. With them included, the log-periodic model wins, but only if information from classical methods is set aside.

The case histories in [[aliber-2023-manias-panics-crashes]] sample on crashes and give no timing.

Not in the library: Goetzmann, Manninen and Tyler, 2026, NBER working paper. It extends the Greenwood analysis through 2024 and re-runs it on 1871 to 1938 data. Its abstract says booms do not reliably predict crashes; they predict higher volatility. The same abstract also says the authors replicate the Greenwood findings out of sample. Which findings is not stated, and the full text was not read. Opened at https://api.openalex.org/works/doi:10.3386/w34903.

Why not solid: the crash-probability result has no confirmed out-of-sample success, and the one out-of-sample test opened reports that booms do not reliably predict crashes. Why not dead: valuation and run-up signals carry some information, and the dispute is live.

## What would change the grade

Up to solid: a rule fixed in advance that flags bubbles in real time, with a published false-alarm rate, replicated by a second team on later data.

Down to dead: a verified note for the 2026 out-of-sample test, plus a second independent test, both finding that run-ups do not raise crash probability.
