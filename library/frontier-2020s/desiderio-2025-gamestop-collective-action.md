---
id: desiderio-2025-gamestop-collective-action
type: source-note
title: "The dynamics of the Reddit collective action leading to the GameStop short squeeze"
authors: ["Desiderio, Antonio", "Aiello, Luca Maria", "Cimini, Giulio", "Alessandretti, Laura"]
year: 2025
venue: "npj Complexity, 2(1), 5"
doi_or_url: 10.1038/s44260-025-00029-z
verified: true
verified_via: https://api.openalex.org/works?per-page=4&search=The%20role%20of%20Reddit%20in%20the%20GameStop%20short%20squeeze
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: reddit-gamestop-shared-authors
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_change: "2026-12-13: removed the claim that lucchini-2022 is an independent comparison; it shares Aiello and Alessandretti; status lowered from verified to reviewed until the skeptic re-checks the change."
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Re-check of the independence wording. Crossref record re-opened: authors Desiderio, Aiello, Cimini, Alessandretti; npj Complexity 2, 5, February 2025. verified_via OpenAlex search re-run and returns this record. Abstract re-read: anticipation of volume, abrupt onset a few weeks before, waning with Twitter visibility, positions tracking market cap, GameStop then AMC, Nokia and BlackBerry. All match. Author overlap with both other notes correct."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- A few weeks before the event, the effect appeared abruptly."
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_fix_l5:
  date: 2026-12-20
  agent: librarian
  answers: "work/gate5/sweep-r6-g4.md F4-3 (Requests): the lead from 13 January, index 0.47, about 12 days, gone by 27 January, with page."
  opened:
    - "https://www.nature.com/articles/s44260-025-00029-z.pdf (HTTP 200, 852,556 bytes, application/pdf; 9 pages, 6.4k to 13.6k characters per page, none near-empty). Read: Results, pp. 3-4 (Granger set-up, the three phases), and the Figure 1 and Figure 2 captions."
  changes:
    - "Method: full text now read; hourly data in market hours, 15-day rolling windows, one-hour lag."
    - "Key findings: phase dates and values with pages; the abstract-only caveat replaced. Thesis: a few weeks narrowed to about two weeks."
    - "status verified to draft; reviewer_agent cleared."
  not_confirmed:
    - "Supplementary Materials, Section 5 (p values per window): not opened."
  wording_check: "Script check of the whole file against the PDF text: no run of 7 or more words shared in the body. No quotation used."
review_r6sign:
  date: '2026-12-20'
  verdict: minor
  reviewer: skeptic
  scope: librarian_fix_l5 (phase dates, 0.47, about 12 days)
  opened:
  - 'https://api.crossref.org/works/10.1038/s44260-025-00029-z (HTTP 200): title, Desiderio, Aiello, Cimini, Alessandretti; npj Complexity 2(1); 3 February 2025.'
  - 'verified_via OpenAlex search URL (HTTP 200): returns this work; is_retracted false; abstract read.'
  - 'https://www.nature.com/articles/s44260-025-00029-z.pdf (HTTP 200, 852,556 bytes, application/pdf; 9 pages, 3.5k to 9.0k characters per page, none near-empty). Read: pp. 2-4 (Granger set-up, three phases), Figure 1 and Figure 2 captions.'
  checked:
  - 'pp. 2-3: Granger pairs drawn from trading volume and Reddit and Twitter activity (no price); hourly values in market hours; 15-day windows; lag of 1 hour (Figure 2a).'
  - 'p. 3: before 13 January no significant link (p > 0.1) for any pair. 13 January: Reddit-to-volume index 0.47 (p < 0.05), size effects up to 1.5, about three times the reverse direction. p. 4: significant while declining for about 12 days; 27 January (Musk tweet) not significant, size effects vanish, Reddit then leads Twitter; a larger crowd joined after 27 January, with citations to other work.'
  - 'Thesis narrowed to about two weeks, 13 to 27 January: matches pp. 3-4.'
  - 'Own words: no run of 7 or more words shared with the PDF or the abstract. No quotation.'
  - 'evidence_type primary-study, access open, independence_group reddit-gamestop-shared-authors: right.'
  fixes:
  - 'Key findings: label "From the abstract:" added above the first five bullets, so the abstract wording "a few weeks" is not read as the full-text span (about two weeks, below). No content changed.'
---
## Thesis
Reddit discussion led GameStop trading volume for about two weeks before the January 2021 peak (13 to 27 January, by the full text). That lead faded once the forum became widely visible through Twitter.

## Method
The authors apply high-resolution statistical time-series tools to Reddit activity, Twitter visibility and market data. They also track posts in which users show their own positions and treat the total as the community's collective stake. Abstract first read at OpenAlex; metadata checked at Crossref. Full text read on 2026-12-20 in the open publisher PDF (https://www.nature.com/articles/s44260-025-00029-z.pdf), Results pp. 3-4. For the lead-lag test the authors use hourly values during market hours, fit Granger models in rolling 15-day windows, and report a Granger index for a one-hour lag (p. 3).

## Key findings
From the abstract:
- Rising Reddit discussion anticipated high trading volume.
- A few weeks before the event, the effect appeared abruptly.
- It weakened after the community gained wide visibility on Twitter.
- The community's posted positions closely tracked the stock's market capitalisation.
- The paper covers GameStop first, then AMC, Nokia and BlackBerry.
- **Three phases** (Results, pp. 3-4; Figure 2):
  - Before 13 January 2021, no pair of signals showed any predictive link (p values above 0.1).
  - On 13 January the index for Reddit activity predicting GameStop trading volume jumped to 0.47 (p below 0.05), about three times the reverse direction, and the size effects rose to about 1.5. The link stayed significant while declining for about 12 days.
  - On 27 January, the day of Elon Musk's tweet, the Reddit-to-volume link was no longer significant and the size effects vanished. Reddit activity then led Twitter activity instead.
- So the forum's lead lasted about two weeks, 13 to 27 January 2021, and concerned hourly trading volume; the Granger tests pair Reddit and Twitter activity with trading volume and do not include price (p. 3). The authors add, citing other work, that a much larger crowd joined the forum after 27 January and changed its discussions (p. 4).

## Replication and critique
No retraction flag at OpenAlex. Lead and lag in time series do not prove that Reddit caused the trading. Posted positions are self-selected and may be untrue. The paper keeps the short squeeze label that [[sec-2021-gamestop-staff-report]] disputes as the main driver. It shares authors with [[mancini-2022-gamestop-consensus]] (Desiderio and Cimini) and with [[lucchini-2022-reddit-committed-minorities]] (Aiello and Alessandretti). It is independent of neither, so the three notes carry one independence group. Only Mancini 2022 and Lucchini 2022 share no author. An unrelated team's study of the same forum is [[bradley-2024-wallstreetbets-research]], which tests post content against returns rather than timing.

## What it changes in the map
It answers who moved first: the forum led, and the wider public followed after the story spread. A forum's predictive lead ends when the crowd outside it joins.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[meme-stocks]]`, `[[narrative-economics]]`; cases: `[[gamestop-2021]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[hypothesis-forum-fame-dilutes-signal]]`, `[[review]]`; other notes: `[[lucchini-2022-reddit-committed-minorities]]`, `[[mancini-2022-gamestop-consensus]]`.

Retail attention cascades; committed minorities; leading indicators from social data. Case: GameStop 2021.
