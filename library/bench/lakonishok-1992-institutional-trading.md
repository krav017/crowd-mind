---
id: lakonishok-1992-institutional-trading
type: source-note
title: "The impact of institutional trading on stock prices"
authors: ["Lakonishok, Josef", "Shleifer, Andrei", "Vishny, Robert W."]
year: 1992
venue: "Journal of Financial Economics, 32(1), 23-43"
doi_or_url: 10.1016/0304-405x(92)90023-q
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/0304-405x(92)90023-q
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: 
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
    - "769 funds and 1985-1989 confirmed in the NBER abstract for DOI 10.3386/w3846"
    - "added to Replication and critique: Frey, Herbst and Walter 2014 on the measure (record only, findings not verified)"
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 L-C; Appendix A'
  opened:
  - 'https://econpapers.repec.org/article/eeeintfin/v_3a32_3ay_3a2014_3ai_3ac_3ap_3a219-239.htm (200): Frey, Herbst and Walter, abstract read.'
  changed:
  - 'Replication and critique: the sentence that no abstract could be opened is replaced by what the abstract at EconPapers says; the name-and-DOI citation is now a link to the note.'
skeptic_resign_p8:
  date: 2026-12-20
  agent: skeptic
  verdict: fail
  checked: "git diff ebc3b01 read line by line. Rewritten sentence on frey-2014-measuring-fund-herding checked against the EconPapers abstract, fetched today (200), and against that note as it stands today. wording_check offline: 0 prose hits, 0 quote-rule hits"
  reasons:
    - "The first new sentence passes: structural alternative, bias shown under a simple trading model, bias depends on the data. All in the EconPapers abstract."
    - "The second new sentence fails: it says the linked note does not hold the direction of the bias. Since today's edit that note does hold it: Key findings give a downward bias from the authors' 2012 working paper, section 2.2.1, p. 7. The skeptic opened that PDF today (University of Stirling repository, 200) and read p. 7: the expected value of the traditional measure sits below the true herding parameter unless the trades in a stock-quarter are very many."
    - "Correction for the librarian: replace that sentence with the direction as the frey-2014 note records it, with its locator (working-paper version, section 2.2.1, p. 7; size in real samples not read), or cut the sentence. Start from the opened page, not from this record (W55)."
---
## Thesis
Money managers are often accused of moving in herds and chasing past winners, and so of pushing prices around. In pension fund data the authors find little of either, except in small stocks.

## Method
The data are the portfolios, reported each quarter, of 769 pension funds invested wholly in equities, from 1985 to 1989. They measure herding as managers buying, or selling, the same stock in the same quarter more often than chance would give. They measure positive-feedback trading as buying past winners and selling past losers. The journal record has no abstract online. The abstract read was that of the NBER working paper version (DOI 10.3386/w3846), which has a different title.

## Key findings
- At the level of single stocks and quarters, no substantial herding by pension fund managers.
- No substantial positive-feedback trading either.
- Small stocks are the exception on both counts.
- Changes in pension fund holdings of a stock are not strongly correlated with its abnormal return.
- The size of the herding measure was not read on an opened page. Not verified.

## Replication and critique
- No retraction (OpenAlex record).
- This paper introduced the herding measure that later studies reuse. [[wermers-1999-mutual-fund-herding]] applies the same idea to mutual funds over 20 years and again finds little herding in the average stock.
- [[sias-2004-institutional-herding]] argues that a same-quarter measure misses following across quarters, and finds clear herding with a different test.
- [[bikhchandani-2000-herd-behavior-financial-markets]] reviews what such measures can and cannot identify. Trading together is not proof of imitation: shared news produces the same pattern.
- Later work questions the measure itself. [[frey-2014-measuring-fund-herding]] proposes a structural alternative and shows, under a simple model of trading, that the traditional measure is biased, with a bias that depends on the data set. That note does not hold the direction of the bias. A low reading on this measure is not proof of low herding.

## What it changes in the map
It is the base rate for institutional herding: present, small on average, larger where information is thin. It also undercuts the popular picture of institutions as the main destabilisers.

## Cards that depend on it
Institutional herding; positive-feedback trading; herding measurement; small-stock effects.
