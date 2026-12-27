---
id: fsoc-2022-digital-asset-risks
type: source-note
title: "Report on Digital Asset Financial Stability Risks and Regulation"
authors: ["Financial Stability Oversight Council"]
year: 2022
venue: "Financial Stability Oversight Council, U.S. Department of the Treasury"
doi_or_url: https://home.treasury.gov/system/files/261/FSOC-Digital-Assets-Report-2022.pdf
verified_via: https://home.treasury.gov/system/files/261/FSOC-Digital-Assets-Report-2022.pdf
access: open
tier: frontier
evidence_type: report
independence_group:
verified: true
verified_on: 2026-12-13
unverified_reason:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Skeptic re-downloaded the Treasury PDF and extracted the text. Traced: about 200 billion dollars in April 2020; nearly 3 trillion in November 2021, about 1 percent of global financial assets; about 900 billion by July 2022; TerraUSD third largest, over 18 billion; Luna 41 billion in early April 2022; Anchor over 17 billion by one data source; 9 May fall below peg, then nearly zero; Tether low of 0.94 dollars on 11 May, 83 to 74 billion by 18 May; Celsius and Voyager froze withdrawals and filed for bankruptcy."
    - "The report itself marks these as reported, second-hand figures and says the proximate cause of the Terra collapse is uncertain; the note carries both caveats. evidence_type report is right."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
Crypto markets in 2022 were too small and too weakly linked to banks to threaten the wider system, but inside the sector the same old weaknesses were present: runs, leverage and tight interconnection.

## Method
An official report by the council of US financial regulators. The PDF was opened on the Treasury site and the market background, Box B (Three Arrows Capital) and Box C (TerraUSD) were read. The report relies on industry data and press accounts and says so; many figures are marked as reported. Its market figures run to July 2022; the FTX failure of November 2022 is not covered.

## Key findings
All figures are from the opened PDF.
- Total market value was about 200 billion US dollars in April 2020, peaked near 3 trillion in November 2021 (about 1% of global financial assets), and fell to about 900 billion by July 2022.
- At the start of May 2022, TerraUSD ranked third among stablecoins by size, above 18 billion dollars. Luna had a reported value of 41 billion in early April 2022.
- The Anchor protocol held more than 17 billion dollars by early May 2022, by one data source.
- On 9 May 2022 TerraUSD fell well below its peg, then to nearly zero within days.
- Tether traded as low as 0.94 dollars on 11 May; its value fell from roughly 83 billion to about 74 billion by 18 May.
- Lenders Celsius and Voyager then froze withdrawals and filed for bankruptcy.

## Replication and critique
The report states that public accounts are uncertain about the proximate cause of the Terra collapse. Its numbers are second-hand. The forensic account is [[liu-2026-terra-luna-run]].

## What it changes in the map
It gives the dated chain of failures for the 2022 leg of the cycle and an official size estimate. It supports reading the episode as contagion through exposures, not only through mood.

## Cards that depend on it
Cited, as of 2026-12-27, by: cases [[crypto-cycle-2021]]; frontier [[hypothesis-run-chatter-follows-large-exits]].
Earlier plan: Candidate use: the 2020-2022 crypto case.
