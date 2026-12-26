---
id: dejong-2009-dual-listed-arbitrage
type: source-note
title: "The Risk and Return of Arbitrage in Dual-Listed Companies"
authors: ["De Jong, Abe", "Rosenthal, Leonard", "Van Dijk, Mathijs A."]
year: 2009
venue: "Review of Finance, 13(3), 495-520"
doi_or_url: 10.1093/rof/rfn031
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/rof/rfn031
verified_on: 2026-12-13
unverified_reason:
access: paywalled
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
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
    - "12 companies, 1980-2002 and almost 10% a year confirmed in the OpenAlex abstract"
    - "removed an unverified statement of the Froot and Dabora 1999 result (record confirmed, abstract not opened)"
  redteam:
    - "red-team 2026-12-13: record re-fetched at OpenAlex and Crossref; 12 companies, 1980-2002 and almost 10% confirmed; two bullets reworded because they still ran verbatim with the abstract"
    - "red-team 2026-12-13 (second pass): record and abstract re-fetched at OpenAlex and Crossref; numbers match; flagged that the Froot 1999 records opened do not list the co-author the note names"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 L-C; Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.3386/w6572 (200): Froot and Dabora, working-paper abstract read; both authors listed.'
  changed:
  - 'Replication and critique: the Froot and Dabora study is now linked to its note and its main result is stated from the working-paper abstract; three stale sentences (abstract not opened, second author unconfirmed, no note) are cut.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Froot and Dabora sentence checked against the OpenAlex working-paper abstract for doi 10.3386/w6572, fetched 2026-12-26: a twin's relative price rises when the market where it is traded more intensively rises; two authors listed. The link's DOI matches the froot-1999 note. The three cut sentences were stale. Reworded returns bullet keeps 'up to almost 10% a year'.", verdict: pass}
---
## Thesis
Twin shares of a dual-listed company are claims on the same cash flows, yet their prices drift apart. Trading on the gap pays on paper. The path is so uncertain and volatile that arbitrageurs are deterred.

## Method
The authors study 12 dual-listed companies from 1980 to 2002. They test simple trading rules that exploit departures from the theoretical price parity. Returns are measured net of market risk, trading costs and the margin a trader must post. Record note: OpenAlex lists the source under the journal's former name, European Finance Review; Crossref gives Review of Finance. Only the abstract was read.

## Key findings
- After the adjustments, simple rules earn abnormal returns as high as nearly 10% a year.
- Arbitrageurs cannot know when prices will converge.
- The gap between the twin prices swings a lot.
- The trade's returns swing widely for reasons specific to each pair, and big losses are frequent.
- The authors conclude these features probably hold arbitrageurs back.

## Replication and critique
- No retraction (OpenAlex record).
- It extends the twin-share evidence of [[froot-1999-location-of-trade]]: each twin tends to gain against its pair when the market where it trades most goes up. This is an extension to more companies by a different team, not a formal replication.
- It agrees with [[mitchell-2002-limited-arbitrage]] from a separate setting and separate authors.
- Tax and ownership differences between the twins could explain part of a gap. The abstract does not say how much.
- Twelve companies is a small sample.

## What it changes in the map
It gives independent confirmation that a known mispricing can last for years because betting against it is risky. It matches the mechanism in [[delong-1990-noise-trader-risk]]: the gap can widen before it closes.

## Cards that depend on it
Limits to arbitrage; dual-listed companies; law of one price violations; convergence risk.
