---
id: limits-to-arbitrage
type: model-card
title: Limits to arbitrage
branch: 6
grade: contested
sources: [shleifer-1997-limits-of-arbitrage, gromb-2010-limits-of-arbitrage, mitchell-2002-limited-arbitrage, dejong-2009-dual-listed-arbitrage, mclean-2016-academic-research-predictability, chu-2020-causal-limits-arbitrage, hou-2020-replicating-anomalies, battalio-2006-options-bubble, heath-2023-reusing-natural-experiments, du-2018-cip-deviations, froot-1999-location-of-trade, lamont-2003-carve-outs, brunnermeier-2004-hedge-funds-bubble, pontiff-1996-costly-arbitrage, jacobs-2020-anomalies-across-globe, muravyev-2025-anomalies-short-sale-costs, griffin-2011-tech-bubble]
related: [noise-traders, sentiment-measures, short-squeezes, forced-selling, liquidity-cascades, positioning-and-crowding, minsky-kindleberger-anatomy, market-reflexivity, meme-stocks, retail-herding]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: the added sentence against the griffin-2011 note, its OpenAlex abstract and author list: hedge funds the most aggressive among institutions, broad institutional selling at the March 2000 reversal, no author shared with brunnermeier-2004: match. Still one episode, as the card says. Units 15 to 16, contested. No buy or sell instruction. Sources verified and cited; carryback.py at score 5 lists no candidate. wording_check --cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-30
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: du-2018, froot-1999 (extended, not repeated, by dejong-2009), lamont-2003, brunnermeier-2004, pontiff-1996 (about a quarter of the variation, shared author with mclean-2016), jacobs-2020 (241 anomalies, 39 markets), muravyev-2025 (0.14%, -0.01%, 12%), heath-2023 (about one in ten survive, chu-2020 not named), hou-2020 (65%, 82%) and its two inline re-tests (98% of 161; 93 countries). Replication and critique sections of all 16 notes, carryback at score 3, the noise-traders card and the two ledger claims on the topic (contested today) read. The line that chu-2020 is the one causal test tried by library grep: holds. No buy or sell instruction. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: two body sentences changed (Evidence, McLean bullet). Compared with the Method and Key findings of the mclean-2016-academic-research-predictability note (verified): 97 predictors, returns lower by 26% out of sample and by 58% after publication, returns higher where a predictor portfolio is concentrated in stocks with low liquidity and high idiosyncratic risk. Numbers and order unchanged; the second sentence now speaks of predictor portfolios, as the note does. Grade labels beside links equal the linked grades (validate.py: no label warning). No buy or sell instruction under How to use it. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  arbitrage: Buying a cheap asset and selling an equivalent dear one to profit when the prices meet.
  anomaly: A pattern in stock returns that standard pricing models do not explain.
  short leg: The side of a long-short portfolio made of stocks that are sold short.
  dual-listed company: Two listed firms that pool their cash flows, so their shares are claims on the same business.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "abstracts re-fetched at OpenAlex for mitchell-2002, chu-2020, battalio-2006 and hou-2020; every number in the card is in an abstract or a verified note"
    - "grade contested stands: equals the ledger claim; the causal test is single and its pilot is heavily reused"
    - "fix: boundary sentence stated the Hou result as settled fact; softened, since Chen-Zimmermann and Jensen-Kelly-Pedersen dispute it (recorded in the hou-2020 note)"
    - "fix: linked heath-2023-reusing-natural-experiments at the reuse caveat and added it to sources"
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): limits-to-arbitrage, 2 rows (reword; twin of the ledger claim anomaly-returns-persist-where-arbitrage-is-costly)'
  opened:
  - 'Note mclean-2016-academic-research-predictability read (Method; Key findings): 26% and 58%; returns higher where a predictor portfolio is concentrated in stocks with low liquidity and high idiosyncratic risk.'
  changes:
  - 'Evidence, McLean bullet: two sentences reworded in my own words. The second now says predictor portfolios concentrated in such stocks, as the note does; the triage records that this is slightly narrower than the old wording. Numbers and link unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-27, added: [du-2018-cip-deviations, froot-1999-location-of-trade, lamont-2003-carve-outs, brunnermeier-2004-hedge-funds-bubble, pontiff-1996-costly-arbitrage, jacobs-2020-anomalies-across-globe, muravyev-2025-anomalies-short-sale-costs], thin_lines_changed: 0, late_twins: {date: 2026-12-27, added: [griffin-2011-tech-bubble], thin_lines_changed: 1, changed: "bubble line: a second team with other data on the same bubble added; grade untouched"}}
redteam_fix_r2: {date: 2026-12-30, changed: "By the orchestrator: the two hedge fund studies share the source of their holdings data (twin of the corrected griffin-2011 note)"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "hedge fund bullet, written by the orchestrator, against Brunnermeier and Nagel, section I.B, opened today at the author's page (CDA/Spectrum database of Thomson Financial, 13F filings, 53 managers), and Griffin and colleagues, section I, saved copy of 2026-12-28 (Thomson Financial 13f database, 688 hedge fund firms; Nasdaq clearing records) and the griffin-2011 note: match; one episode seen twice is right; grade contested untouched. Fixed in place: the reading label, since the data sources are not in the abstract", verdict: minor}
---
## Claim
Traders who see a mispricing often cannot or will not trade enough to remove it, because the trade needs capital, carries risk and can be closed by force before prices converge.

## Mechanism
1. A demand shock opens a gap between a price and its value. The source may be mood (see [[noise-traders]]) or an institutional flow.
2. A specialist sees the gap. The trade is not free. It ties up capital and margin.
3. The trade carries risk. The gap can widen before it closes, and nobody knows the date of convergence.
4. Shorting the dear side costs a fee, and the loan can be recalled.
5. The specialist trades with other people's money. Per the 1997 model, arbitrage can fail exactly when prices are furthest from value.
6. Losses can force the position to close. Forced closing pushes the gap wider (see [[forced-selling]] and [[short-squeezes]]).
7. Knowing all this, specialists bet small or stay out. The gap persists.

## Boundary conditions
- Holds best in small, illiquid stocks with high idiosyncratic risk and high borrow costs.
- Holds best when convergence has no fixed date.
- Weak in large, liquid stocks with cheap shorting. In one large re-test that down-weights microcaps, most published anomalies fail there. Other re-tests dispute that count.
- The model explains why a gap lasts. It does not explain why the gap opened. Data tests of the opening step are on the card [[noise-traders]] and are disputed. A gap can also open with no retail crowd: a basic pricing relation in currency markets has stayed broken for years, and the evidence points to limits on bank balance sheets ([[du-2018-cip-deviations]]).

## Evidence
- [[shleifer-1997-limits-of-arbitrage]]: the founding model. No data. [[gromb-2010-limits-of-arbitrage]] sorts the later theory into four costs: risk, short-selling costs, margin limits and capital limits.
- [[mitchell-2002-limited-arbitrage]]: 82 cases where a parent was worth less than its stake in a listed subsidiary. In 30 percent the link was cut before the gap closed.
- [[dejong-2009-dual-listed-arbitrage]]: 12 dual-listed companies, 1980 to 2002. Simple rules earned up to almost 10% a year on paper. Gaps were volatile and large losses were frequent. It extends an earlier study of twin shares by another team, which found that each twin drifts with the market where it trades most ([[froot-1999-location-of-trade]]). It is not a repeat of that test.
- [[lamont-2003-carve-outs]]: technology carve-outs, 1998 to 2000, where the parent was priced below the subsidiary shares its holders were due to receive. Shorting the dear share was costly or impossible, so the gap left no profit to take.
- [[brunnermeier-2004-hedge-funds-bubble]]: hedge funds held technology stocks through the bubble and did not push prices back. A separate team agrees, on the same type of ownership filings plus clearing records of the exchange: hedge funds were the most aggressive buyers on the way up, and the turn in March 2000 came with broad selling by institutions ([[griffin-2011-tech-bubble]]; findings from the abstract, data sources from section I). The holdings data overlap in source, so this is one episode seen twice, not two independent tests.
- [[pontiff-1996-costly-arbitrage]]: closed-end funds trade further from the value of their holdings where that gap is costlier to arbitrage. The cost measures explain about a quarter of the variation. One author is shared with the next study, so the two are one voice.
- [[mclean-2016-academic-research-predictability]]: a re-test of 97 published return predictors. Out of sample, returns were lower by 26%; after publication, by 58%. Returns stayed higher for predictor portfolios concentrated in illiquid stocks with high idiosyncratic risk.
- [[jacobs-2020-anomalies-across-globe]]: a separate team repeats that design on 241 anomalies in 39 markets. Only the United States shows a reliable decline after publication. The authors read the persistence elsewhere as barriers to arbitrage; the abstract reports no direct measure of those barriers.
- [[muravyev-2025-anomalies-short-sale-costs]]: 162 anomalies. The average long-short return is 0.14% a month before stock borrow fees and -0.01% after them. Without the 12% of stock-dates with high fees, nothing is left even before fees.
- [[chu-2020-causal-limits-arbitrage]]: a regulatory pilot eased short selling for a near-random set of United States stocks. Across 11 anomalies, the combined long-short return fell by 72 basis points per month in pilot stocks. The change came only from the short legs. This is the one causal test. Many papers reuse this pilot, which raises false-positive risk (see [[heath-2023-reusing-natural-experiments]]). In a working-paper version of that critique about one in ten of the pilot's significant results survive the correction; it does not name this study. The result is unconfirmed, not refuted.

Grade: contested. Several independent teams point the same way, and two sources are re-tests of published predictors, one of them a repeat in other markets. They support persistence and its link to costs, not the first step of the mechanism. The case studies are small and selected. The matching ledger claim [[limits-to-arbitrage-let-mispricing-persist]] is graded contested, and a card may not out-grade the ledger.

## Best counter-evidence
- [[hou-2020-replicating-anomalies]]: a rebuild of 452 published anomalies with microcaps down-weighted. 65% fail the usual threshold of an absolute t-value of 1.96. With a multiple-test threshold of 2.78, 82% fail. If most anomalies are not real, there is less mispricing for limits to explain. The method removes the very stocks where arbitrage is hardest, so the result fits two readings. The count is also disputed. The note records two re-tests without source notes of their own: with the original papers' methods, 98% of 161 clearly significant predictors reproduce, and a 2023 study concludes that most factors replicate, including in data from 93 countries.
- [[battalio-2006-options-bubble]]: at the peak of the internet boom, option-implied prices matched stock prices and shorting through options was cheap. The short-sale friction did not hold up those prices. Risk and capital limits remain possible. So does the reading that prices were not wrong.

## Rival explanations
- Selection, not influence. Researchers and journals selected the patterns that looked profitable in one sample. They fade later because they were never there, not because arbitrage was limited.
- Independent people responding to the same signal. Owners of twin shares in two countries face different taxes and local market shocks. Each group prices its share rationally. The gap is segmentation, not error.
- Unmeasured risk. The extra return in hard-to-trade stocks is fair pay for risk the model leaves out.

## Real example
Parent and subsidiary gaps, as documented in [[mitchell-2002-limited-arbitrage]]. In 82 cases a parent company's market value was below the value of its stake in a listed subsidiary. The trade looks riskless: buy the parent, short the subsidiary. In 30 percent of cases the parent-subsidiary link ended before the gap corrected. With a smooth path to convergence, a specialist's returns would have been 50 percent larger.

## How to use it
- Trading analysis: for any claimed mispricing, list the four costs and ask which one binds. Rate the chance that the gap widens first. Check borrow fees, position size against capital, and whether convergence has a date.
- Marketing and sales: the general lesson transfers. Knowing a crowd is wrong does not mean someone can profit by correcting it. Ask what correction costs and who pays.

## How it fails or backfires
- Used as an excuse. Any losing bet becomes "the market stayed wrong".
- The gap was never mispricing. It was tax, control or risk.
- Crowded convergence trades unwind together and deepen the gap (see [[positioning-and-crowding]] and [[liquidity-cascades]]).

## Diagnostic questions
- Are the two claims truly on the same cash flows, after tax and control rights?
- What does it cost to short the dear side, and can the loan be recalled?
- Is there a fixed date by which prices must meet?
- Whose money funds the trade, and when can they withdraw it?
- How far can the gap widen before margin forces an exit?
- Does the pattern survive when microcaps are down-weighted?
