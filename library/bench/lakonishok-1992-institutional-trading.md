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
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
    - "769 funds and 1985-1989 confirmed in the NBER abstract for DOI 10.3386/w3846"
    - "added to Replication and critique: Frey, Herbst and Walter 2014 on the measure (record only, findings not verified)"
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
- Skeptic addition: later work questions the measure itself. Frey, Herbst and Walter (2014, Journal of International Financial Markets, Institutions and Money 32, 219-239, DOI 10.1016/j.intfin.2014.05.006) propose a structural alternative. The record was confirmed at https://api.openalex.org/works/doi:10.1016/j.intfin.2014.05.006 but no abstract could be opened, so its findings are not verified here. A low reading on this measure is not proof of low herding.

## What it changes in the map
It is the base rate for institutional herding: present, small on average, larger where information is thin. It also undercuts the popular picture of institutions as the main destabilisers.

## Cards that depend on it
Institutional herding; positive-feedback trading; herding measurement; small-stock effects.
