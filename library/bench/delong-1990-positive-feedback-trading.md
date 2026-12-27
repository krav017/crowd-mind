---
id: delong-1990-positive-feedback-trading
type: source-note
title: "Positive Feedback Investment Strategies and Destabilizing Rational Speculation"
authors: ["De Long, J. Bradford", "Shleifer, Andrei", "Summers, Lawrence H.", "Waldmann, Robert J."]
year: 1990
venue: "The Journal of Finance, 45(2), 379-395"
doi_or_url: 10.1111/j.1540-6261.1990.tb03695.x
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/j.1540-6261.1990.tb03695.x
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: theory
independence_group: dssw-noise-trader
shares_authors_with: [delong-1990-noise-trader-risk]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_twin_r7: {date: 2026-12-27, changed: "Replication: the greenwood-2019 sentence was the wrong way round and now follows that note; abstract re-read at OpenAlex; deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Abstract opened at OpenAlex, and the greenwood-2019 note for the turned sentence: a sharp rise raises the chance of a later crash; match. Group label unchanged. wording_check offline: 0 prose hits", verdict: pass}
librarian_twin_r8: {date: 2026-12-27, changed: "author rule of 2026-12-27 (DECISIONS.md): link set to delong-1990-noise-trader-risk, which the text already calls not independent; body unchanged; author lists and author IDs opened today at OpenAlex"}
skeptic_twin_r8: {date: 2026-12-27, checked: "OpenAlex author lists opened for this note and the notes it is joined to: same first author, link right under the author rule; joined unit recomputed with the validator's functions, no solid grade touched, and no citing card or claim states a count that turns false. Dependents list checked. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
Informed speculators do not always calm prices. If some traders buy after rises and sell after falls, informed traders can profit by buying ahead of them. That early buying sets off the trend-followers, and prices move further from fundamentals.

## Method
A theoretical model of an asset market with three kinds of trader: positive-feedback traders, passive investors and forward-looking rational speculators. No new data. Record and abstract opened on OpenAlex; bibliographic details match Crossref (https://api.crossref.org/works/10.1111/j.1540-6261.1990.tb03695.x).

## Key findings
- Adding more forward-looking speculators can raise volatility around fundamental value.
- Jumping on the bandwagon can be the rational move for an informed trader.
- The authors say the model fits several known patterns: correlated returns, overreaction to news, bubbles, and expectations. (The skeptic removed "survey evidence": the abstract does not say it.)
- The paper reports no effect sizes; it is a model.

## Replication and critique
OpenAlex shows no retraction. The model assumes feedback traders exist and does not explain why. Empirical support in this library is indirect: [[brunnermeier-2004-hedge-funds-bubble]] finds hedge funds rode the technology bubble instead of leaning against it, which matches the prediction. [[heemeijer-2009-expectations-feedback]] shows in the laboratory that positive feedback between forecasts and prices produces swings. A related test, not a counterpoint: [[greenwood-2019-bubbles-for-fama]] finds that a sharp price rise in an industry does raise the chance of a later crash by a lot, while average returns afterwards are not unusually low. It does not test who trades, so it neither supports nor rejects the mechanism here. The paper shares authors and framework with [[delong-1990-noise-trader-risk]], so the two are not independent sources.

## What it changes in the map
It moves positive feedback from a crowd-folly story to a mechanism that includes rational players. Smart money can be part of the loop.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[feedback-loops]], [[market-reflexivity]]; case [[dot-com-bubble-2000]].
