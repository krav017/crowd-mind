---
id: bubbles-are-identifiable-in-advance
type: claim
claim: Asset bubbles can be identified before they burst
grade: contested
supporting: [greenwood-2019-bubbles-for-fama, phillips-2011-explosive-behavior, shiller-2015-irrational-exuberance, sornette-2003-stock-markets-crash, brunnermeier-2004-hedge-funds-bubble, griffin-2011-tech-bubble, temin-2004-riding-south-sea-bubble, greenwood-2022-predictable-financial-crises]
opposing: [fama-2014-two-pillars, goetzmann-2015-bubble-investing, bree-2013-lppl-testing, chang-2006-bayesian-log-periodic, pastor-2006-nasdaq-bubble, cheng-2014-wall-street-housing-bubble]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
carryback_p8: {date: 2026-12-27, added: [griffin-2011-tech-bubble, temin-2004-riding-south-sea-bubble, greenwood-2022-predictable-financial-crises, pastor-2006-nasdaq-bubble, cheng-2014-wall-street-housing-bubble], thin_lines_changed: 2}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; every sentence of the body against the 14 listed notes. By hand, supporting 7 units (greenwood-2019 and greenwood-2022 share authors) and opposing 6; the body states no count. Lists right. Contested right: no replication, meta-analysis or large preregistered study is held, and the 2026 abstract is stated from both sides. Carryback at 3: battalio-2006 does not bear on spotting bubbles.", verdict: pass}
---
## Why this grade

Raised risk can be flagged. No held source shows that the date of the burst can be called. Even the raised risk is disputed.

For the claim:

- [[greenwood-2019-bubbles-for-fama]] studied United States industries from 1926 to 2014. A sharp run-up predicts a substantially higher chance of a crash. Volatility, turnover and share issuance add information. The same paper concedes that run-ups do not predict low average returns.
- [[phillips-2011-explosive-behavior]] dated the start of explosive Nasdaq prices to mid-1995. That was done after the event. The abstract read gives no date for the collapse and no false-alarm rate. The note records a critique by another team, Harvey and colleagues 2016: when volatility shifts for good, this kind of test can signal bubbles that are not there.
- [[shiller-2015-irrational-exuberance]] argues from valuation ratios over horizons of ten to twenty years. The book was not opened; the horizon comes from a secondary summary recorded in the note. The note also records a 2022 paper reporting that the ratio has forecast less well lately.
- [[sornette-2003-stock-markets-crash]] claims a log-periodic signature before crashes. Its support comes from one research group.
- [[brunnermeier-2004-hedge-funds-bubble]] found hedge funds rode technology stocks up and cut positions before the falls. A second team, with separate data, also found hedge funds the most aggressive buyers, then a broad sell-off by institutions in March 2000 ([[griffin-2011-tech-bubble]]). A London bank traded South Sea stock at a profit in 1720 while, its historians argue, judging it a bubble ([[temin-2004-riding-south-sea-bubble]]). Some participants seem to have known. All three studies look back at one bubble each.
- [[greenwood-2022-predictable-financial-crises]], from the same group as the 2019 paper, covers crises and not bubbles. After three years of fast growth in both credit and asset prices, a financial crisis followed within three years about 40% of the time, against about 7% in normal times.

Against:

- [[fama-2014-two-pillars]] argues nobody has shown that price declines are predictable. Shiller's December 1996 warning came at an index of 1518. The March 2003 low was 1739.
- [[goetzmann-2015-bubble-investing]] counted booms across world markets. A boom raises crash risk only slightly. About 10% of doublings were given back.
- [[bree-2013-lppl-testing]] tested the log-periodic model on 11 Hang Seng crashes. Only 7 fit the published parameter ranges. The same paper grants that the fit could have predicted the 2008 fall in that index.
- [[chang-2006-bayesian-log-periodic]] tested the 1987 crash. With crash probabilities left out, a model with no log-periodic term fits better. With them included, the log-periodic model wins, but only if information from classical methods is set aside.
- [[pastor-2006-nasdaq-bubble]] shows that even hindsight does not settle the matter. In a calibrated model, high but plausible uncertainty about future profits can produce the peak Nasdaq valuations without a bubble.
- [[cheng-2014-wall-street-housing-bubble]] found no foresight among insiders in the housing boom. Mid-level managers in securitized finance did not time their own home purchases in 2004 to 2006.

The case histories in [[aliber-2023-manias-panics-crashes]] sample on crashes and give no timing.

No source note yet: Goetzmann, Manninen and Tyler, 2026, NBER working paper, recorded in the greenwood-2019 and goetzmann-2015 notes. It extends the Greenwood analysis through 2024 and re-runs it on 1871 to 1938 data. Its abstract says booms do not reliably predict crashes; they predict higher volatility. The same abstract also says the authors replicate the Greenwood findings out of sample. Which findings is not stated, nor how the two statements fit together, and the full text was not read. So it counts here neither as a confirmation of the crash-probability result nor as a refutation. It shares its first author with the 2015 paper above. Opened at https://api.openalex.org/works/doi:10.3386/w34903.

Why not solid: no supporting source is a replication, a meta-analysis or a large preregistered study. The one outside test of the crash-probability result claims both that it repeated the 2019 findings and that booms do not reliably predict crashes. Why not dead: valuation and run-up signals carry some information, and the dispute is live.

## What would change the grade

Up to solid: a rule fixed in advance that flags bubbles in real time, with a published false-alarm rate, replicated by a second team on later data.

Down to dead: the full text of the 2026 paper, read and noted, plus a second independent test, both finding that run-ups do not raise crash probability. The abstract alone cannot count, because it claims both results.
