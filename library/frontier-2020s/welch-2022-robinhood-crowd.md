---
id: welch-2022-robinhood-crowd
type: source-note
title: "The Wisdom of the Robinhood Crowd"
authors: ["Welch, Ivo"]
year: 2022
venue: "The Journal of Finance, 77(3), 1489-1527"
doi_or_url: 10.1111/jofi.13128
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/jofi.13128
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: robinhood-holdings-2018-2020
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
redteam_round4:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 4, part B (seed 20261220), from scratch; the note had no earlier review block"
  checked:
    - "OpenAlex (verified_via) and Crossref re-opened: title, one author, Journal of Finance 77(3) 1489-1527, online 14 April 2022, print June 2022; no update relations; is_retracted false. NBER w27866 is the earlier working-paper version; the journal article is the version of record."
    - "Every statement checked against the abstract: holdings rose in the March 2020 bear market, no collective panic or margin calls; rewarded in the bull market; tilt to high past share and dollar volume, mostly big stocks, despite interest in experience stocks such as cannabis; consensus portfolio mid-2018 to mid-2020 with good timing and good alpha. evidence_type primary-study and independence_group robinhood-holdings-2018-2020 are right."
    - "Citing works searched by title for comment, reply, response and Robinhood: no comment or reply on this paper."
  fixes:
    - "Two runs shared with the abstract reworded: the volume tilt and the timing-and-alpha sentence (old wording removed 2026-12-20; see git history). Script check now finds none."
    - "'No retraction (OpenAlex)' now gives its searched list."
    - "Added one limit: the data are counts of accounts holding each stock, and the portfolio weights by that count (UCLA Anderson Review summary, opened); a 2026 review of Robintrack studies (Wagner, doi 10.61351/mf.v4i4.746, abstract opened at OpenAlex) warns such counts do not show dollar flows."
librarian_wording_p8: {date: 2026-12-20, runs: 0, change: "quoted source spans in records cut; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Only a stored review record changed: two quoted spans replaced by a pointer.", verdict: pass}
---
## Thesis
Robinhood users as a group did not behave like a panicking, self-harming herd. Their aggregate portfolio from mid-2018 to mid-2020 did well.

## Method
Empirical study of Robinhood users' stock holdings from mid-2018 to mid-2020. The author builds an aggregated crowd consensus portfolio, a stand-in for a portfolio that weights each household equally, and measures its timing and risk-adjusted performance. Record and abstract opened via OpenAlex. The holdings data overlap with those in [[barber-2022-attention-induced-trading]], hence the shared independence group.

## Key findings
- Users increased their holdings during the March 2020 bear market, which indicates no collective panic and no wave of margin calls.
- That steadiness was rewarded in the following bull market.
- Despite visible interest in some novelty stocks such as cannabis firms, users leaned mostly toward stocks that had traded heavily before, in shares and in dollars; these were mostly large firms.
- The consensus portfolio timed the market well and also earned good alpha.

## Replication and critique
No retraction or correction (searched: OpenAlex `is_retracted` field, Crossref update relations for the DOI, and OpenAlex titles of citing works for comment, reply, response and Robinhood, 2026-12-14). This is the leading opposing source. It and Barber and colleagues read overlapping data differently. Welch measures the whole crowd portfolio over two years. Barber and colleagues measure the extreme herding episodes, where many users pile into one stock in a day. Both can hold: the average holding did fine, the most crowded buys did badly. The window is short and ends in a strong bull market, so the good result may not generalise. The data are daily counts of how many Robinhood accounts held each stock, and the crowd portfolio weights a stock by that count, not by money held (UCLA Anderson Review summary, https://anderson-review.ucla.edu/robinhood, opened 2026-12-14). A 2026 review of studies built on such counts (Robintrack, May 2018 to August 2020) warns that they show breadth of ownership and do not show dollar flows on their own (Wagner, doi 10.61351/mf.v4i4.746, abstract opened at OpenAlex).

## What it changes in the map
Blocks the broad reading that retail crowds lose in general. The claim survives only in its narrow form, about extreme attention herds. Descriptive finding; not advice.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[attention-driven-trading]]`, `[[forced-selling]]`, `[[meme-stocks]]`, `[[noise-traders]]`, `[[retail-herding]]`, `[[trading-apps]]`; claims: `[[retail-attention-herds-predict-poor-returns]]`; cases: `[[crypto-cycle-2021]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[review]]`; other notes: `[[barber-2002-online-investors]]`, `[[barber-2022-attention-induced-trading]]`, `[[eaton-2022-brokerage-outages]]`, `[[kalda-2021-smartphone-investing]]`.

Retail herding. Wisdom of crowds in markets. Panic selling, absence of. Scope limits on attention-herd claims.
