---
id: minsky-kindleberger-anatomy
type: model-card
title: Minsky-Kindleberger anatomy of a mania
branch: 6
grade: contested
sources: [minsky-1986-stabilizing-unstable-economy, aliber-2023-manias-panics-crashes, schularick-2012-credit-booms-gone-bust, greenwood-2022-predictable-financial-crises, gorton-2020-good-booms-bad-booms, goetzmann-2015-bubble-investing, garber-2000-famous-first-bubbles, fama-2014-two-pillars, greenwood-2019-bubbles-for-fama, goldgar-2007-tulipmania, shiller-2015-irrational-exuberance, sornette-2003-stock-markets-crash, bree-2013-lppl-testing, chang-2006-bayesian-log-periodic, french-2006-dutch-monetary-tulipmania, goetzmann-2026-bubbles-booms-crashes, phillips-2011-explosive-behavior, thompson-2007-tulipmania-artifact]
related: [market-reflexivity, narrative-economics, collective-euphoria, collective-fear, feedback-loops, informational-cascades, limits-to-arbitrage, noise-traders, forced-selling, liquidity-cascades, crypto-cycles, forecasting-and-calibration]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Boundary conditions: a second group with a price-based bubble test added, with its after-the-event dating and the critique its note records (both abstracts opened); Real example: the options reading of the peak tulip prices added and the closing line scoped to quoted prices; glossary: revulsion placed fourth of five stages, from the Saqib 2001 abstract; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "Boundary conditions, Real example and glossary against the abstracts of Phillips 2011 and Saqib 2001 (OpenAlex), Harvey 2016 (EconPapers) and Thompson 2007 (IDEAS), all opened today: mid-1995 start, no false-alarm rate, spurious signals under permanent volatility shifts, option exercise prices, revulsion fourth of five stages: match; fixed in place: the count of two groups now says the price series alone, because greenwood-2019 also uses the shape of the price path, beside turnover and issuance; new sources verified; grade contested unchanged; wording_check --offline --cross: 0 prose hits", verdict: minor}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD: four changed places (Boundary conditions, the 2015 and Fama bullets of Best counter-evidence, the trading bullet) against the goetzmann-2026 note and the abstract opened today at api.openalex.org/works/doi:10.3386/w34903: United States shares 1792 to 2024, the definition of a bubble, extremely rare, analysis carried through 2024, findings repeated out of sample on 1871 to 1938 industry data without being named, booms no reliable predictor of crashes, higher volatility with large gains and large losses both likelier; no number added; abstract only said at each place. Crossref: w34903 is a report of February 2026 with three authors and no update; 10.1016/j.jfineco.2018.09.002 has Greenwood, Shleifer and You, so no shared author; OpenAlex lists no citing work and is_retracted false. The 2015 abstract re-opened: world equity markets, about 10%. Impact bullets L7, L59, L60 cured; L46 and L73 applied without overstating; L87 left as ruled. Units 14 before and 14 after (independence_units). Sibling claim bubbles-are-identifiable-in-advance read as it stands: contested, same weight for the paper. Absence lines (no test of the stage sequence, no credit measure in the tulip trade, no false-alarm rate) tried by library grep. No instruction to buy or sell. wording_check --offline --cross: 0 prose hits.", verdict: pass}
o3_p8: {date: 2026-12-27, added: [goetzmann-2026-bubbles-booms-crashes], changed: "Best counter-evidence: the 2026 working paper is linked in the Fama bullet with both statements of its abstract, the years of the older data and the point that the repeated findings are not named; the 2015 bullet gains the same first author's United States count with its definition of a bubble, as one unit; Boundary conditions names the two counts behind the line on price booms; How to use it adds the two-way widening of outcomes after a share-price boom, as probabilities"}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f. Sign-6 fail cured. The timing line now gives the one held claim of a price signature (sornette-2003) and its two outside tests: 7 of 11 Hang Seng crashes, ranges set after the fact (bree-2013); 1987 result dependent on the information used (chang-2006); no false-alarm rate in either note. shiller-2015 (horizon of ten to twenty years, book not opened), greenwood-2019, garber-2000 and french-2006 (common bulbs, only the opening read) match their notes. Claim bubbles-are-identifiable-in-advance is contested today. Rule 7: no instruction to buy or sell. Carryback at score 3 read. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [greenwood-2019-bubbles-for-fama, goldgar-2007-tulipmania], thin_lines_changed: 1, r2_sign6: {date: 2026-12-27, added: [shiller-2015-irrational-exuberance, sornette-2003-stock-markets-crash, bree-2013-lppl-testing, chang-2006-bayesian-log-periodic, french-2006-dutch-monetary-tulipmania], thin_lines_changed: 0, changed: "the false absence line on timing rules replaced by the one held claim of a price signature before crashes and its two outside tests; the fundamentals reading of the early manias worded as an argument, with the common bulbs it does not cover"}}
glossary:
  displacement: An outside event, such as a new technology or a policy change, that opens a new profit opportunity and starts a boom.
  hedge finance: Borrowing where income covers both interest and principal.
  speculative finance: Borrowing where income covers interest only and the principal must be rolled over.
  Ponzi finance: Borrowing where nothing can be paid unless the asset price keeps rising.
  revulsion: The stage after overtrading, when holders refuse the asset and lenders refuse to lend against it. It is the fourth of the five Kindleberger-Minsky stages; tranquility follows.
  lender of last resort: A central bank that lends freely in a panic to stop the rush for cash.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - Abstracts of Schularick and Taylor (2012) and Greenwood et al. (2022) re-fetched. 14 countries, 1870 to 2008, 40% and 7% all match. The 10% figure is in the verified Goetzmann note.
    - Grade contested stands. Two independent panels support one link only, neither is a replication, meta-analysis or preregistered study, and the stage sequence rests on case histories. Matches the ledger claim bubbles-are-identifiable-in-advance.
    - Softened one sentence in Boundary conditions that claimed the sequence has never been tested anywhere. The library cannot support a universal negative.
---
## Claim
Manias follow a recurring sequence in which a new opportunity and easy credit feed a boom, euphoria makes balance sheets fragile, and a loss of confidence turns the boom into a panic.

## Mechanism
1. Displacement. An outside event opens a new source of profit.
2. Boom. Credit expands to finance it. Prices rise, and rising prices raise the collateral that supports more credit.
3. Euphoria. A calm stretch changes how people borrow. The mix shifts from hedge finance toward speculative and Ponzi finance. Buyers now need rising prices, not income, to pay their debts.
4. Distress. Some event breaks confidence. Insiders sell. Lenders tighten.
5. Panic and revulsion. Holders rush for cash. Forced sales push prices down, which forces more sales (see [[forced-selling]] and [[liquidity-cascades]]). The fall spreads across markets and borders.
6. Backstop. A lender of last resort can shorten the panic. The rescue also teaches the next boom that it will be rescued.

The stages come from Kindleberger's history. Step 3 is Minsky's addition: stability breeds fragility.

## Boundary conditions
- Needs credit. A price boom paid for with cash could fall without a banking crisis; this is an inference from the model, not a tested result.
- Holds as a statement about risk, not about dates. The model gives no timing rule. Two research groups, outside this tradition, claim that bubbles show in the price series alone. The first says they leave a signature before they crash ([[sornette-2003-stock-markets-crash]]). Two outside tests give it partial support at best. On the Hang Seng index the fitted parameters fell inside the stated ranges for only 7 of 11 crashes, and those ranges had been set after the fact ([[bree-2013-lppl-testing]]). For the 1987 crash the result depended on which information was used ([[chang-2006-bayesian-log-periodic]]). Neither note gives a false-alarm rate. The second group runs a recursive test for explosive prices ([[phillips-2011-explosive-behavior]], abstract only). It dated the start of explosive Nasdaq prices to mid-1995, but years after the event, and the abstract gives no false-alarm rate. Another team showed that this test can signal a bubble that is not there when volatility shifts for good (Harvey and colleagues 2016, recorded in that note; no source note of its own).
- Fails as a universal law. Many credit booms end quietly, and most price booms do not crash. The count behind the second half is of national stock markets ([[goetzmann-2015-bubble-investing]]). A later count of United States shares by the same first author, read in abstract only, is set out under Best counter-evidence ([[goetzmann-2026-bubbles-booms-crashes]]). The two are one unit.
- The stage labels are applied after the event. No source in the library tests the sequence itself.

## Evidence
- [[minsky-1986-stabilizing-unstable-economy]]: theory and policy argument from balance sheets. No formal test was read. A later author built a formal model of the idea, logged in that note; a model is not a test.
- [[aliber-2023-manias-panics-crashes]]: narrative history across four centuries, fitted to one stage pattern. No statistics. Cases are chosen because they ended in a crash.
- [[schularick-2012-credit-booms-gone-bust]]: a panel of 14 countries from 1870 to 2008. Credit growth is a strong predictor of financial crises. Effect size not verified. Crisis dates are disputed: a separate chronology logged in that note, from bank share prices in 46 countries, puts large bank losses before the panic.
- [[greenwood-2022-predictable-financial-crises]]: post-war crises across countries. After three years of fast growth in both credit and asset prices, a crisis follows within three years with about 40% probability, against roughly 7% in normal times.

Grade: contested. Two large panels from different first authors agree on one link: credit boom, then higher crisis risk. Neither is a replication, a meta-analysis or a preregistered study. The stages, and the claim that euphoria does the causal work, rest on case histories. The nearest ledger claim, [[bubbles-are-identifiable-in-advance]], is graded contested.

## Best counter-evidence
- [[gorton-2020-good-booms-bad-booms]]: credit booms are common and only some end in crisis. Booms start with a rise in productivity growth. The bad ones are those where productivity then falls faster. The trigger is lenders starting to inspect collateral. No euphoria is needed.
- [[goetzmann-2015-bubble-investing]]: across world equity markets, a boom raises crash risk only a little. After a market doubled, the chance it gave back the gain was about 10%. The same first author, with two co-authors, later counted booms, crashes and bubbles in United States shares from 1792 to 2024 ([[goetzmann-2026-bubbles-booms-crashes]], a working paper, not peer reviewed, read in abstract only). A bubble there needs a large boom and then a crash that takes the gains back. Bubbles so defined are extremely rare. No count or rate was read. The two counts share a first author, so they are one unit. The same abstract also tests the 2019 industry study; see the next bullet.
- [[fama-2014-two-pillars]]: Fama's position in 2014 was that nobody had shown large price declines to be predictable, and that judging warnings by those that came true is selection after the fact. Shiller holds the opposing view, but his valuation ratio is meant for horizons of ten to twenty years and dates no crash ([[shiller-2015-irrational-exuberance]]; the book was not opened). [[greenwood-2019-bubbles-for-fama]] tested Fama's position on industry run-ups. It agrees that average returns afterwards are not low, but finds a substantially higher chance of a crash. A team with no author in common with that paper then carried the industry analysis through 2024 and tested it on older industry data, 1871 to 1938 ([[goetzmann-2026-bubbles-booms-crashes]], abstract only). Its abstract says the 2019 findings were repeated out of sample. It does not name them, so it supports neither the reading that the crash result held nor the reading that only the return result did. The same abstract concludes that booms do not reliably predict crashes. They predict higher volatility afterwards, so large gains and large losses both become more likely. It does not say how the two statements fit together. The paper is therefore neither a confirmation nor a refutation of the 2019 crash finding. The question is open.
- [[garber-2000-famous-first-bubbles]] argues that the three most famous early manias have explanations based on fundamentals. That reading is disputed. A critic says it leaves the January 1637 price spike in common bulbs unexplained, and that Garber concedes this himself ([[french-2006-dutch-monetary-tulipmania]]; only the opening of the article was read).
- Even on the favourable number, most high-risk three-year windows end without a crisis.

## Rival explanations
- Independent people responding to the same signal. A real productivity gain leads many firms and lenders to expand at once. No one copies anyone.
- Selection, not influence. The stage model was built from episodes picked because they crashed. Booms that ended quietly were never written up, so the sequence looks more regular than it is.
- Rational repricing. Prices fall because expected returns or real prospects change.

## Real example
The Dutch tulip episode of 1634 to 1637 is the textbook mania, and it shows the limits of the model. Quoted prices did rise and crash. One economist disputes what the quotes meant: he argues that contracts to buy had in effect become options, so the peak figures were exercise prices nobody had to pay, and there was no bubble ([[thompson-2007-tulipmania-artifact]], abstract only; one author's reading). On damage, the ledger claim [[tulip-mania-as-economic-catastrophe]] is graded dead: archival work found a small circle of traders and limited damage ([[goldgar-2007-tulipmania]]). That historian still accepts that prices were a speculative bubble. [[garber-2000-famous-first-bubbles]] argues that steep falls in the price of rare new varieties were normal for the bulb market. So the founding case shows a boom and a crash in quoted prices without wide ruin. The modern evidence for the model comes from credit data, and no source in the library measures credit in the tulip trade.

## How to use it
- Trading analysis: use the stages as a checklist for where an episode stands, then state the base rate first. Joint credit and price booms raise crisis risk sharply over three years. They do not date the crisis. For a share-price boom on its own the held evidence is split (see Best counter-evidence). One working paper, read in abstract only, says that after a boom large rises and large falls both become more likely and that a boom is no reliable sign of a crash; the same abstract says it repeated the 2019 industry findings without naming them ([[goetzmann-2026-bubbles-booms-crashes]]). On that reading the boom alone does not say which way prices go next. Probabilities only; no instruction to buy or sell follows.
- Ask the Minsky question of any borrower class: can income cover interest and principal, interest only, or nothing without a higher price?
- Marketing and sales: demand built on easy credit can vanish when lenders tighten, with no change in the product.

## How it fails or backfires
- Calling every boom a mania. Most are not, and the person who warns every year is right once by default.
- Reading a stage as a clock. Euphoria can last years.
- Fitting the stages after the fact and counting the fit as a prediction.

## Diagnostic questions
- Has credit grown fast alongside prices for several years, or only prices?
- What share of buyers needs a higher price to meet their debts?
- Are the real gains that started the boom still arriving, or have they slowed?
- Who lends against this asset, and what would make them inspect the collateral?
- What is the base rate of crashes after booms like this one, counting the booms that ended quietly?
