---
id: brown-2022-crowded-trades
type: source-note
title: "Crowded Trades and Tail Risk"
authors: ["Brown, Gregory W.", "Howard, Philip", "Lundblad, Christian T."]
year: 2022
venue: "The Review of Financial Studies, 35(7), 3231-3271"
doi_or_url: 10.1093/rfs/hhab107
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/rfs/hhab107
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex or Crossref; metadata, findings and wording compared with the opened abstract; no retraction flag"
    - "added Sias, Turtle and Zykaj 2016 as counter-evidence; reworded one phrase close to the abstract"
---
## Thesis
Hedge funds are a large part of what makes a trade crowded. They trade actively, hold concentrated positions and use leverage and short sales. Stocks they hold in common behave differently, and funds that lean on those stocks lose more when the industry is under stress.

## Method
The authors use a database of hedge fund holdings to score each security for crowdedness. They sort stocks into high and low crowdedness portfolios, compare returns, and measure each fund's exposure to the resulting factor. Only the abstract was read. It does not state the sample period or the number of funds.

## Key findings
- The average return gap between high and low crowdedness portfolios is sizable.
- The variation in that gap is distinct from traditional risk factors.
- Many hedge funds have significant exposure to crowdedness.
- Funds with higher exposure lose more, peak to trough, when the hedge fund industry is under stress.
- The abstract gives no magnitudes.

## Replication and critique
- No retraction (OpenAlex record).
- [[barroso-2022-crowding-momentum]] reaches a different result with different tools. Using institutional holdings and the momentum strategy, it finds a negative relation between crowding and expected crash risk. The two papers differ in the holders measured, the strategy and the outcome, so the conflict is partial.
- Sias, Turtle and Zykaj (Management Science, 2016, 62(3), DOI 10.1287/mnsc.2014.2131; abstract opened at OpenAlex, no note yet) find hedge fund equity portfolios largely independent of each other. When funds do trade the same stocks, later returns are positive on average, and no reversal appears even in periods of extreme market stress. This earlier study uses the same kind of holdings data and reaches the opposite conclusion about crowding.
- The crowdedness score relies on disclosed long holdings. Short positions and derivatives are not visible in such filings. That limit was not checked in the full text.
- The finding matches the leverage channel in [[stein-2009-sophisticated-investors]].

## What it changes in the map
It is the most direct modern evidence that crowding can be measured from holdings and that it shows up as drawdown risk in stressed periods. It supports reading crowding as a conditional risk: quiet in normal times, costly when holders must sell together.

## Cards that depend on it
Positioning and crowded trades; forced selling.
