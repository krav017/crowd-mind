---
id: du-2018-cip-deviations
type: source-note
title: "Deviations from Covered Interest Rate Parity"
authors: ["Du, Wenxin", "Tepper, Alexander", "Verdelhan, Adrien"]
year: 2018
venue: "The Journal of Finance, 73(3), 915-957"
doi_or_url: 10.1111/jofi.12620
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/jofi.12620
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "record and abstract re-fetched at OpenAlex; a citing-works search found no failed replication"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'wording-flags-2 (W44)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1111/jofi.12620 (200): abstract read; the correlations "appear" significant.'
  changed:
  - 'Key findings: the hedge in the abstract on the correlations is restored.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Restored hedge checked against the OpenAlex abstract for doi 10.1111/jofi.12620, fetched 2026-12-26: the deviations 'also appear significantly correlated' with other fixed-income spreads and nominal interest rates. Reworded first bullet says the same.", verdict: pass}
---
## Thesis
A textbook arbitrage relation in currency markets has been broken for years. The gap is large, lasting and tied to limits on bank balance sheets.

## Method
Observational study of covered interest rate parity for major currencies. The authors measure deviations, test whether credit risk or transaction costs account for them, and examine contracts that cross quarter-end reporting dates for banks. Record and abstract opened at OpenAlex; record also at Crossref. The abstract gives no sample period or sizes of the deviations.

## Key findings
- The deviations imply arbitrage opportunities that are large, lasting and systematic, and they sit in what is among the world's biggest asset markets.
- Credit risk and transaction costs do not explain them.
- Deviations are especially strong for forward contracts that sit on bank balance sheets at quarter end, which points to a causal role for banking regulation.
- The deviations also appear to be significantly correlated with nominal interest rates and with other fixed-income spreads.

## Replication and critique
No retraction (OpenAlex, Crossref). Heavily cited (853 on OpenAlex). No failed replication was found in this search; follow-up work was not opened. The mechanism here is regulatory balance-sheet cost on intermediaries, which matches the capital-limit channel in [[shleifer-1997-limits-of-arbitrage]] and the survey in [[gromb-2010-limits-of-arbitrage]]. Noise traders play no part in the abstract's account, which points to bank regulation.

## What it changes in the map
Shows a known price gap persisting in a deep, professional market with no retail crowd. It supports the persistence and capital-limit parts of the claim from a setting unrelated to equity case studies, and it weakens the idea that noise traders are needed for a gap to open.

## Cards that depend on it
Limits to arbitrage. Intermediary balance-sheet constraints. Law of one price violations.
