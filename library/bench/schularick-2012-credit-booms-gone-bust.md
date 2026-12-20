---
id: schularick-2012-credit-booms-gone-bust
type: source-note
title: "Credit Booms Gone Bust: Monetary Policy, Leverage Cycles, and Financial Crises, 1870-2008"
authors: ["Schularick, Moritz", "Taylor, Alan M."]
year: 2012
venue: "American Economic Review, 102(2), 1029-1061"
doi_or_url: 10.1257/aer.102.2.1029
verified: true
verified_via: https://api.openalex.org/works/doi:10.1257/aer.102.2.1029
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - Record and abstract re-fetched on OpenAlex and Crossref. 14 countries and 1870 to 2008 are in the abstract.
    - Added the crisis-dating critique (Bordo and Meissner 2016; Baron, Verner and Xiong 2020), both opened via OpenAlex.
    - Removed "advanced economies" and "historians'", which the abstract does not state.
  redteam:
    - "red-team 2026-12-13: record and abstract re-fetched at OpenAlex; 14 countries and 1870-2008 confirmed; Bordo-Meissner and Baron-Verner-Xiong abstracts re-opened and match; one sentence reworded away from the Baron abstract; Minsky-Kindleberger attribution marked as not in the abstract"
    - "red-team 2026-12-13 (second pass): record and abstract re-fetched at OpenAlex; numbers match; a loose phrase about the Greenwood comparison baseline corrected to match that note"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
Financial crises are not random accidents. They tend to follow periods of fast credit growth. The link to Minsky and Kindleberger is this repository's reading; the abstract does not name them. Policymakers who watch money and ignore credit miss the main warning sign.

## Method
The authors built a new long-run dataset of money, credit and macroeconomic indicators for 14 countries from 1870 to 2008. They then tested which variables forecast financial crises. Only the abstract was read for this note.

## Key findings
- Credit growth is a strong predictor of financial crises.
- Total credit rose sharply relative to both output and money during the twentieth century's second half.
- Central banks have responded to crises more forcefully over time, yet the output cost of crises has stayed large.
- The size of the predictive effect and the count of crises were not read on an opened page. Not verified.

## Replication and critique
- No retraction (OpenAlex record).
- [[greenwood-2022-predictable-financial-crises]] confirms and sharpens the result with post-war data: credit growth plus asset-price growth gives a much higher crisis probability than in normal times.
- [[gorton-2020-good-booms-bad-booms]] is the main qualifier: many credit booms end without a crisis, so credit growth alone gives false alarms.
- Crisis dating is disputed. The abstract of Bordo and Meissner (2016, NBER working paper, DOI 10.3386/w22059, opened via OpenAlex) says the leading crisis data sets differ. Baron, Verner and Xiong (2020, DOI 10.1093/qje/qjaa034, abstract opened via OpenAlex) built a separate chronology from bank equity falls in 46 countries from 1870 to 2016 and report that panics tend to follow large bank equity losses. On that reading the losses come first and the panic follows.
- The sample covers 14 countries; the abstract does not describe them further. Crises are rare events, and crisis dates rest on judgment.

## What it changes in the map
It gives the Minsky-Kindleberger sequence a testable core: credit expansion comes before the crash. It turns a narrative of displacement, boom and panic into a measurable lead indicator. It says nothing about timing within the boom.

## Cards that depend on it
Minsky-Kindleberger anatomy of a mania; credit expansion as the fuel of manias; bubble identification.
