---
id: market-reflexivity
type: model-card
title: Reflexivity in markets
branch: 6
grade: contested
sources: [soros-1987-alchemy-finance, hommes-2013-reflexivity-expectations-feedback, heemeijer-2009-expectations-feedback, bond-2012-real-effects-financial-markets, delong-1990-positive-feedback-trading, brunnermeier-2004-hedge-funds-bubble, notturno-2013-soros-popper, fama-2014-two-pillars, cross-2013-reflections-soros, griffin-2011-tech-bubble, greenwood-2019-bubbles-for-fama, goetzmann-2026-bubbles-booms-crashes]
related: [reflexivity, feedback-loops, minsky-kindleberger-anatomy, narrative-economics, noise-traders, limits-to-arbitrage, informational-cascades, threshold-models, positioning-and-crowding, forced-selling, meme-stocks]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence, hedge fund bullet: the second hedge fund study is described as a separate team on the same kind of holdings record, with both sample sizes, and the clearing records named as its only separate source"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "hedge fund bullet against Brunnermeier and Nagel, section I.B, opened today at the author's page (CDA/Spectrum database of Thomson Financial, 13F filings, 53 managers), and Griffin and colleagues, section I, saved copy of 2026-12-28 (Thomson Financial 13f database, 688 hedge fund firms; Nasdaq clearing records): match; two teams, one episode still right; grade contested untouched", verdict: pass}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD: one changed bullet (Best counter-evidence, Fama) against the goetzmann-2026 note and the abstract opened today at api.openalex.org/works/doi:10.3386/w34903: older industry data 1871 to 1938, findings repeated out of sample without being named, booms no reliable predictor of crashes, higher volatility with large rises and large falls both likelier; working paper, not peer reviewed, abstract only; no number added. Crossref author lists of w34903 and 10.1016/j.jfineco.2018.09.002 share no name, so the outside-team line holds. Impact bullets L7 and L62 cured. Units 10 before and 11 after (independence_units); the note sits under Best counter-evidence and tests no part of the loop, so the grade line and contested stand. Sibling claim bubbles-are-identifiable-in-advance read as it stands: contested, same weight for the paper. Absence lines tried by library grep: no replication or meta-analysis among the notes on reflexivity or expectations feedback; Fehr and Tyran 2008 has no note. wording_check --offline --cross: 0 prose hits.", verdict: pass}
o3_p8: {date: 2026-12-27, added: [goetzmann-2026-bubbles-booms-crashes], changed: "Best counter-evidence, Fama bullet: the 2026 working paper is linked; the sentence now gives the years of the older data, both statements of the abstract, the two-way volatility finding and the point that the repeated findings are not named; it is weighed as neither a confirmation nor a refutation of the 2019 crash result"}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: cross-2013 (friendly critique, learning agents, simulations, no field data), griffin-2011 (separate team and data, hedge funds the most aggressive buyers, institutional selling at the turn), greenwood-2019, and Fehr and Tyran 2008 as the heemeijer-2009 note records it. Replication and critique sections of all 11 notes, carryback at score 3, the reflexivity card and the ledger claim bubbles-are-identifiable-in-advance (contested today) read. Absence line (no independent replication, no meta-analysis) tried by library grep for reflexivity and expectations feedback. wording_check --offline --cross: 0 prose hits. Fixed in place: the grade line still counted one model after the sweep added a second model with simulations.", verdict: minor}
carryback_p8: {date: 2026-12-27, added: [cross-2013-reflections-soros, griffin-2011-tech-bubble, greenwood-2019-bubbles-for-fama], thin_lines_changed: 1}
glossary:
  expectations feedback: A market where the realised price depends on what participants forecast the price to be.
  positive feedback: A loop in which a higher expected price produces a higher realised price.
  negative feedback: A loop in which a higher expected price produces a lower realised price, as when it raises supply.
  almost self-fulfilling equilibrium: A state where wrong beliefs are nearly confirmed by the prices they produce.
  feedback effect: The influence of market prices on the real decisions of managers, lenders and regulators.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - Abstracts of Hommes (2013) and Bond, Edmans and Goldstein (2012) re-fetched. Both say what the card claims.
    - Fixed an attribution. The 21 to 32 person experiment is Bao et al. (2019), which a 2013 review cannot report. Numbers confirmed in that paper's abstract.
    - Grade contested stands. The boom-bust claim rests on one laboratory group, one model and one field episode.
    - "Red-team 2026-12-13, verdict minor. Abstracts of Hommes 2013, Bond 2012, Brunnermeier 2004, De Long 1990 and Notturno 2013 (OpenAlex), Heemeijer 2009 and Bao 2019 (Semantic Scholar) re-fetched; all statements and the 21 to 32 and six of seven figures match. Fix: accepted in academic finance rested on one review abstract; reworded."
---
## Claim
Market prices do not only reflect fundamentals but also change them, so a biased belief can confirm itself for a time and then reverse.

## Mechanism
1. Participants hold a view of an asset. The view is imperfect.
2. They trade on it. The price moves toward the view.
3. The new price changes real conditions. Higher collateral values unlock more credit. A higher share price lets a firm raise money cheaply. Managers and lenders read the price as information.
4. The changed conditions look like confirmation. The view strengthens.
5. Trend-following rules now pay, so more traders adopt them. Informed traders may buy ahead of the trend-followers instead of leaning against them.
6. The gap between belief and what the asset can earn widens until the flow of new money or credit stops.
7. The same loop then runs downward: lower prices, less credit, weaker fundamentals.

This card applies the general [[reflexivity]] loop to prices. Steps 1 to 4 are the two-way link. Steps 5 to 7 are the boom-bust claim, which is the disputed part.

## Boundary conditions
- Needs positive feedback. In laboratory markets with negative feedback, prices settled quickly at the equilibrium value.
- Needs a channel from price to fundamentals: collateral lending, share issuance, or decisions that read the price.
- Gives no date for the reversal. That is the main limit on testing it.
- It is a lens as much as a model.

## Evidence
- [[soros-1987-alchemy-finance]]: the founding statement. A practitioner's book with cases and a trading diary. No formal model, no statistics.
- [[heemeijer-2009-expectations-feedback]]: laboratory markets where the price is computed from participants' forecasts. Positive feedback made large fluctuations likely. Negative feedback did not. Effect sizes not verified.
- [[hommes-2013-reflexivity-expectations-feedback]]: a review that restates reflexivity as expectations feedback. Its source note records a later experiment from the same laboratory (Bao and colleagues, 2019) with markets of 21 to 32 people, where large bubbles formed in six of seven markets.
- [[cross-2013-reflections-soros]]: a friendly critique from the same journal issue. It restates the loop as learning by agents with limited information. In simulations that learning drives prices far from equilibrium. No field data.
- [[bond-2012-real-effects-financial-markets]]: a mainstream review. Prices feed back into real decisions because decision makers learn from them. This supports the two-way link, through rational learning and not bias.
- [[delong-1990-positive-feedback-trading]]: a model, not data. Rational speculators can profit by buying ahead of trend-followers, which destabilises prices.
- [[brunnermeier-2004-hedge-funds-bubble]]: hedge funds held technology stocks heavily during the technology bubble and cut positions before the falls. A separate team agrees that hedge funds were the most aggressive buyers, from the same kind of record: both read 13F filings in Thomson Financial databases, 53 managers in the first study and 688 firms in the second. It adds that broad institutional selling came with the turn, which it also traced in Nasdaq clearing records that the first study did not use ([[griffin-2011-tech-bubble]]). Two teams, one episode.

Grade: contested. The two-way link has mainstream support: a review in academic finance treats feedback from prices to real decisions as established theory with some empirical backing ([[bond-2012-real-effects-financial-markets]]). Only its abstract was read. The boom-bust claim rests on one laboratory group, models and simulations, and one field episode. The library holds no independent replication and no meta-analysis. The nearest outside support is a price-setting experiment from another laboratory, logged in the heemeijer-2009 note (Fehr and Tyran 2008, no note of its own): prices adjusted slowly when actions reinforced each other and fast when they offset each other. It is a different task, not a repeat. No ledger claim covers reflexivity itself; the nearest, [[bubbles-are-identifiable-in-advance]], is graded contested.

## Best counter-evidence
- [[fama-2014-two-pillars]]: Fama's position in 2014 was that nobody had shown large price declines to be predictable. [[greenwood-2019-bubbles-for-fama]] tested it and split the verdict. After sharp industry run-ups average returns are not low, but a crash is substantially more likely. A team with no author in common with that paper tested the industry analysis again on older data, 1871 to 1938 ([[goetzmann-2026-bubbles-booms-crashes]], a working paper, not peer reviewed, read in abstract only). Its abstract says the 2019 findings were repeated out of sample, without saying which findings. The same abstract concludes that booms do not reliably predict crashes, only higher volatility afterwards, with large rises and large falls both more likely. So it neither confirms nor refutes the 2019 crash result. The question is open.
- Feedback does not imply mispricing. In the models reviewed by [[bond-2012-real-effects-financial-markets]], prices can move fundamentals and still be efficient.
- Laboratory stakes are small, horizons are short, and participants forecast without trading. Field relevance is argued, not shown.
- [[notturno-2013-soros-popper]]: a sympathetic Popper scholar accepts that reflexivity matters but rejects the claim that it is special to social science or needs its own method. This attacks the philosophy and leaves the loop standing.
- The theory does not say when a loop reverses. Any boom, bust or flat market can be described in its terms.

## Rival explanations
- Independent people responding to the same signal. Good news about earnings arrives. Investors buy and lenders lend, each on the news itself. Price and fundamentals rise together with no loop between them.
- Selection, not influence. We remember the firms and markets where a high price was followed by real growth or by collapse. Run-ups where nothing followed go untold.
- Rational learning. Managers use prices as information. Feedback exists, yet nobody's belief is biased.

## Real example
The technology stock bubble, with the United States market peak in 2000 (date from [[fama-2014-two-pillars]]). [[brunnermeier-2004-hedge-funds-bubble]] examined hedge fund stock holdings in that period. The funds were heavily invested in technology stocks. They captured the rise and reduced holdings in stocks shortly before those stocks fell. That matches step 5: informed money joined the trend. It is one episode, and funds that timed it badly and closed may be missing.

## How to use it
- Trading analysis: map the loop before judging the price. Name the channel from price to fundamentals, and ask what would cut it. Treat the result as a description of fragility, not a forecast of direction or date.
- Marketing: real popularity can feed itself. Visible adoption brings partners, reviews and better terms, which improve the product. Use only true adoption figures.

## How it fails or backfires
- Used after the fact, it explains everything and predicts nothing.
- Spotting a loop says nothing about how long it runs. Acting early against it can be ruinous.
- Mistaking shared news for feedback. Check whether price leads the fundamental or both follow a third cause.

## Diagnostic questions
- Does the price change any input used to justify the price?
- Is the feedback positive or negative? Does a higher price draw in buyers or draw out supply?
- Are trend-following rules paying, and who has switched to them?
- Are informed holders leaning against the move or riding it?
- What outside flow of money or credit keeps the loop running, and what would stop it?
