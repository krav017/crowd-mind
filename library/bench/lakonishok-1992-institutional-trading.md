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
last_checked: 2026-12-26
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
  followup_2026_12_26:
    agent: librarian
    triage: 'work/resign-l-p-fails.md, Fail (the one failed sentence); phase 8 step 2, R1 follow-up item 1'
    opened:
    - 'http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf (200, 431,306 bytes, 36 pages), fetched 2026-12-26: Frey, Herbst and Walter, working paper dated 27 June 2012; section 2.2.1, pp. 6-8 read.'
    - 'library note frey-2014-measuring-fund-herding, Key findings, as re-signed by the skeptic on 2026-12-26.'
    changed:
    - 'Replication and critique: the false absence sentence about the frey-2014 note is replaced by the direction of the bias, with its working-paper locator, and by what stays unread for this sample.'
    - 'Key findings, last bullet: the overall measure of 0.027 and the 52.7% against 47.3% reading are added as a secondary report from the same working paper (section 2.1, p. 4), marked as not checked against the primary text. Not asked for in the fails file; found while reading the working paper.'
skeptic_resign_p8:
  date: 2026-12-20
  agent: skeptic
  verdict: fail
  checked: "git diff ebc3b01 read line by line. Rewritten sentence on frey-2014-measuring-fund-herding checked against the EconPapers abstract, fetched today (200), and against that note as it stands today. wording_check offline: 0 prose hits, 0 quote-rule hits"
  reasons:
    - "The first new sentence passes: structural alternative, bias shown under a simple trading model, bias depends on the data. All in the EconPapers abstract."
    - "The second new sentence fails: it says the linked note does not hold the direction of the bias. Since today's edit that note does hold it: Key findings give a downward bias from the authors' 2012 working paper, section 2.2.1, p. 7. The skeptic opened that PDF today (University of Stirling repository, 200) and read p. 7: the expected value of the traditional measure sits below the true herding parameter unless the trades in a stock-quarter are very many."
    - "Correction for the librarian: replace that sentence with the direction as the frey-2014 note records it, with its locator (working-paper version, section 2.2.1, p. 7; size in real samples not read), or cut the sentence. Start from the opened page, not from this record (W55)."
  superseded_by: 'skeptic_resign_followup_p8, 2026-12-26: the failed sentence was replaced and the note passes'
skeptic_resign_followup_p8: {date: 2026-12-26, agent: skeptic, checked: "git diff 385627e read line by line: two changed passages, both substance. Working paper fetched by the skeptic on 2026-12-26 from the Stirling repository URL in the librarian record (HTTP 200, 431,306 bytes, pdfinfo 36 pages, dated 27 June 2012; printed page numbers equal PDF page numbers) and read at each locator. Section 2.1, p. 4: gives this paper's overall herding measure as 0.027 and quotes the authors' reading of it, 52.7% of managers one way and 47.3% the other when the expected buy share is 0.5; the Key findings bullet matches, names the working paper as a secondary report and says it was not checked against the primary text. Section 2.2.1, pp. 6-7: when funds herd, the measure's expected value sits below the true parameter unless trades in a stock-quarter are extremely many, because the adjustment factor overcorrects; the result holds under the authors' model. The four new sentences in Replication and critique match, with the hedge kept, and the size for this pension fund sample is correctly marked as not read (no page read gives it). The 2026-12-20 fail asked for exactly this replacement. No run of six or more words is shared with the working-paper text (own n-gram check; wording_check offline holds no text for this note: 0 prose hits, 0 quote-rule hits). Frontmatter parses; required fields kept.", verdict: pass}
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
- The size of the herding measure was not read in this paper or in its abstract. A secondary report exists: the 2012 working-paper version of [[frey-2014-measuring-fund-herding]] gives this paper's overall measure as 0.027 and repeats the authors' own reading of it. With an even split expected, 52.7% of managers moved one way in an average stock and 47.3% the other way (section 2.1, p. 4). Not checked against the primary text.

## Replication and critique
- No retraction (OpenAlex record).
- This paper introduced the herding measure that later studies reuse. [[wermers-1999-mutual-fund-herding]] applies the same idea to mutual funds over 20 years and again finds little herding in the average stock.
- [[sias-2004-institutional-herding]] argues that a same-quarter measure misses following across quarters, and finds clear herding with a different test.
- [[bikhchandani-2000-herd-behavior-financial-markets]] reviews what such measures can and cannot identify. Trading together is not proof of imitation: shared news produces the same pattern.
- Later work questions the measure itself. [[frey-2014-measuring-fund-herding]] proposes a structural alternative and shows, under a simple model of trading, that the traditional measure is biased, with a bias that depends on the data set. The 2012 working-paper version gives the direction (section 2.2.1, pp. 6-7; see that note). When funds do herd, the measure is expected to read below the true level unless a stock has a very large number of trades in the quarter, because the term that removes chance dispersion takes off too much. That is a result under the authors' model. How far the reading for this pension fund sample falls short was not read. A low reading on this measure is not proof of low herding.

## What it changes in the map
It is the base rate for institutional herding: present, small on average, larger where information is thin. It also undercuts the popular picture of institutions as the main destabilisers.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[institutional-herding]]`; claims: `[[institutional-herding-is-modest]]`; other notes: `[[cai-2019-bond-herding]]`, `[[frey-2014-measuring-fund-herding]]`, `[[hsieh-2020-attention-herding]]`, `[[sias-2004-institutional-herding]]`, `[[wermers-1999-mutual-fund-herding]]`.

Institutional herding; positive-feedback trading; herding measurement; small-stock effects.
