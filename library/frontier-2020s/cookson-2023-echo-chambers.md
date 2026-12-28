---
id: cookson-2023-echo-chambers
type: source-note
title: "Echo Chambers"
authors: ["Cookson, J. Anthony", "Engelberg, Joseph E.", "Mullins, William"]
year: 2023
venue: "The Review of Financial Studies, 36(2), 450-500"
doi_or_url: 10.1093/rfs/hhac058
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/rfs/hhac058
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: minor
  date: 2026-12-14
  scope: "re-sign after the librarian recast of the kakhbod-2023 link (gate 5 red-team round 2)"
  checked:
    - "OpenAlex W4292113010 (verified_via) and Crossref 10.1093/rfs/hhac058 re-opened: title, three authors, Review of Financial Studies 36(2) 450-500, published online 2022-08-17, is_retracted false, no update-to."
    - "Every number and statement checked against the abstract: 400,000 users, StockTwits, five times, 62 and 24 messages, 50 days, professional investors, strongest among those who trade, lower ex post returns, more siloing, more volume."
    - "Recast kakhbod sentence checked against both kakhbod abstracts (EconPapers SFI 23-30 and CEPR DP20204): homophily is the 2023 reading, engagement-over-skill the 2025 reading; selective following is now offered as one candidate cause only. Resolves the round 2 request."
    - "evidence_type primary-study is right. No retraction, correction or failed replication found."
  fixes:
    - "Key findings bullet 2 shared a 9-word run with the abstract (the 62 and 24 message counts); reworded, numbers unchanged. 7-word scan of the body now finds no shared run."
  history:
    - verdict: pass
      date: 2026-12-13
      checks:
        - "Record and abstract re-fetched by the skeptic on OpenAlex; title, authors, year, venue, volume and pages match; is_retracted false; every statement and number in the note is in the abstract; wording is the note's own."
librarian_fix:
  date: 2026-12-14
  agent: librarian
  reason: "kakhbod-2023 red-team round 2: the 2025 revision of kakhbod-2023 drops homophily for an engagement-first platform, so selective following is recast as one candidate cause of its pattern, not the paper's mechanism."
redteam_round4:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 4, part B (seed 20261220), from scratch"
  checked:
    - "OpenAlex W4292113010 (verified_via) and Crossref re-opened: title, three authors, Review of Financial Studies 36(2) 450-500, online 17 August 2022, print 20 January 2023; no update relations; is_retracted false."
    - "Every number and statement checked against the abstract: about 400,000 StockTwits users; five times; 62 more bullish and 24 fewer bearish messages over 50 days; professionals too; strongest among those who trade; lower ex post returns, more siloing, more volume. evidence_type primary-study is right; no shared lab with the linked notes."
    - "Kakhbod sentence matches the kakhbod-2023 note's two versions."
    - "No 7-word run shared with the abstract."
  fixes:
    - "The 'No independent replication on another platform' line had no searched list. Added the searches run on 2026-12-14 and two Chinese-forum echo-chamber papers (doi 10.1016/j.frl.2026.110006; SSRN 10.2139/ssrn.5625050) whose abstracts no index serves, marked not assessed. A 2025 master's thesis that reuses the paper's StockTwits measures (handle 10400.14/53698) is not an independent replication and is not listed."
librarian_fix_l5:
  date: 2026-12-20
  agent: librarian
  answers: "work/gate5/sweep-r6-g4.md F3-2 (Requests): the 5- and 10-day return result after bullish tags and the data sizes, from a named version."
  opened:
    - "https://osf.io/download/5ede831608aad30131440b64/ (HTTP 200 after redirect to the OSF file store; file name Echo_public_Feb2022.pdf; 541,695 bytes; 71 PDF pages, text layer on all, printed page = PDF page minus 1). Dated 14 February 2022 on the cover. Read: abstract; p. 1; pp. 6-7 (data); pp. 24-25 (return tests, footnote 15); Table 1, p. 46; Table 11, p. 56."
    - "https://api.openalex.org/works/doi:10.1093/rfs/hhac058 (HTTP 200): is_retracted false; lists the OSF file as the submitted version and the publisher copy as not open."
  version_note: "Working-paper version of 14 February 2022, not the Review of Financial Studies text; numbers may differ in print."
  changes:
    - "Method: sample period, filters and data sizes from the February 2022 version."
    - "Key findings: the 5- and 10-day abnormal-return result after bullish declarations, its echo-chamber interaction and the self-declared experience terms."
    - "status verified to draft; reviewer_agent cleared."
  not_confirmed:
    - "Whether the published version prints the same figures (paywalled, not read)."
  wording_check: "Script check of the whole file against the February 2022 text: no run of 7 or more words shared. No quotation added."
review_r6sign:
  date: '2026-12-20'
  verdict: minor
  reviewer: skeptic
  scope: librarian_fix_l5 (February 2022 working-paper figures)
  opened:
  - https://osf.io/download/5ede831608aad30131440b64/ (HTTP 200 after redirect to the OSF file store; Echo_public_Feb2022.pdf; 541,695 bytes; 71 pages, text on all; dated February 14, 2022 on the cover; printed page = PDF page minus 1).
  - 'https://api.openalex.org/works/doi:10.1093/rfs/hhac058 (HTTP 200): is_retracted false; OSF file listed as submittedVersion, publisher copy not open.'
  - 'https://api.crossref.org/works/10.1093/rfs/hhac058 (HTTP 200): RFS 36(2) 450-500, online 17 August 2022, abstract present.'
  - 'Publisher article page academic.oup.com: HTTP 403, not worked around.'
  checked:
  - 'Version: the note labels every added figure as the 14 February 2022 version and says the published text was not read. Published abstract (Crossref and OpenAlex) and working-paper abstract give the same figures and claims (400,000 users, five times, 62 and 24, 50 days, professionals, trading users, lower ex post returns); nothing on the record opened contradicts the added material.'
  - 'p. 6: January 2013 to June 2020. p. 7: tagged messages only, symbols that have 2,000 or more messages, users who ever post over 1,000 messages a day dropped, single-symbol messages; about 33.4 million messages, nearly 400,000 users, 1,208 symbols. p. 1: 14.3 million follower connections.'
  - 'Table 1, p. 46: 395,474 users, Professional 14,997; 33,386,587 messages, 27,090,113 bullish, 6,296,474 bearish; 1,208 symbols; 14,423,982 user-symbol-sentiment days; 2,738 days.'
  - 'p. 25 and Table 11, p. 56: -1.88 (5-day, t+2 to t+6) and -2.48 (10-day); no reversal (Figure 6); misinformed on average; interaction 0.97 and main effect -2.33 in column 2; intermediate 0.66 and professional 1.12 positive, novice -0.00 against the no-experience base; 2,670,753 observations at 5 days, 2,640,068 at 10 days; day, user-by-stock and stock-by-month fixed effects plus stock-level controls. Footnote 15, p. 25: over-reaction to old or under-reaction to new information not distinguished.'
  - 'Own words: no run of 7 or more words shared with the working paper or the abstract after one fix (see fixes). No quotation.'
  - 'evidence_type primary-study, access open (submitted version open), independence_group empty: right; cookson-2024-social-signal shares the first author, which the tools already treat as one group.'
  fixes:
  - 'Method, filter line: "at least 2,000 such messages" changed to "2,000 or more messages"; the paper does not say the count is of tagged messages, and the old wording shared a 7-token run with p. 7.'
  - 'Key findings, returns bullet: "stock, day, user-by-stock and stock-by-month controls" changed to "stock-level controls and day, user-by-stock and stock-by-month fixed effects", as Table 11 and p. 24 state; "about 2.67 million user-stock-day observations" limited to "in the 5-day test" (the 10-day test has 2,640,068).'
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
Investors build their own echo chambers. On an investor social network, people follow voices that agree with their position, and those who do so earn less.

## Method
Observational study of about 400,000 users of the investor network StockTwits. Users declare themselves bullish or bearish on a stock. The authors track whom each user then follows, which messages reach them over 50-day windows, and how beliefs relate to later returns and trading volume. Record and abstract opened via OpenAlex; issue and pages confirmed on Crossref. Published online in August 2022, in print in 2023.

Added 2026-12-20 from the working-paper version dated 14 February 2022 (OSF file, the open copy OpenAlex lists as the submitted version; the published text was not read):
- Data run from January 2013 to June 2020 (p. 6). Only messages the user tagged bullish or bearish are kept, on symbols with 2,000 or more messages, single-symbol messages only, and users who ever posted over 1,000 messages in a day are dropped (p. 7).
- Sizes (Table 1, p. 46): 395,474 users, of whom 14,997 call themselves professional; 33,386,587 tagged messages, 27,090,113 bullish and 6,296,474 bearish; 1,208 symbols; 14,423,982 user-symbol-sentiment days over 2,738 days. The introduction counts 14.3 million follow links (p. 1).

## Key findings
- A self-declared bull is five times more likely than a bear to follow a user who is bullish on the same stock.
- In a matched 50-day window, a bull's feed carries 62 extra bullish posts and 24 fewer bearish posts than a bear's.
- The pattern appears among professional investors too.
- It is strongest among users who trade on their beliefs.
- Beliefs formed this way go with lower later returns, more separated information and more trading volume.
- **Returns after a call** (February 2022 version, p. 25; Table 11, p. 56). A bullish declaration is followed by abnormal returns 1.88 percentage points lower than a bearish one over the next 5 trading days (days t+2 to t+6), and 2.48 points lower over 10 days, with stock-level controls and day, user-by-stock and stock-by-month fixed effects; about 2.67 million user-stock-day observations in the 5-day test. The gap does not reverse at longer windows. The authors read this as StockTwits opinions being wrong on average.
- In the same table the gap is larger where a user's feed was less varied (a positive interaction with the spread of signals received; 2.33 points at 5 days for a feed with no spread). Users who call themselves intermediate or professional show a smaller gap than users who give no experience; novices do not differ.
- Footnote 15 (p. 25): the test cannot tell over-reaction to old news from under-reaction to new news.

## Replication and critique
No retraction or correction (searched: OpenAlex `is_retracted` field and Crossref update relations for the DOI, 2026-12-14). No independent replication on another platform was found (searched: OpenAlex titles of works citing the paper for comment, reply, critique, replication, reexamination, erratum and echo chambers; OpenAlex searches "echo chambers investor social network", "selective exposure investors social media stock" and "investor echo chambers Reddit WallStreetBets", 2026-12-14). Two later studies of echo chambers on Chinese investor forums (doi 10.1016/j.frl.2026.110006 and SSRN doi 10.2139/ssrn.5625050) have no abstract on OpenAlex or Crossref and were not assessed. Follow choices are observed, not assigned, so the study shows selective exposure and its correlates, not that exposure causes the losses. Self-declared sentiment may differ from actual holdings. Work on political echo chambers urges caution about scale: [[ross-arguedas-2022-echo-chambers-review]] concludes they are rarer than claimed, and [[nyhan-2023-like-minded-sources]] found like-minded exposure common but not polarizing. Investor networks may differ because users arrive with money at stake.

## What it changes in the map
It gives one candidate demand-side cause for finfluence. Followers choose confirming sources, so audiences can grow around optimism. That fits the larger followings of low-skill voices in [[kakhbod-2023-finfluencers]], but only as one reading: that paper's March 2023 version named homophily, and its May 2025 revision explains the same pattern by platforms rewarding engagement over skill. It also explains high volume: sorted beliefs mean more disagreement to trade on. Descriptive; not advice.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[echo-chambers]]`, `[[finfluencers]]`, `[[meme-stocks]]`; claims: `[[echo-chambers-enclose-most-users]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[hypothesis-finfluencer-audience-ignores-accuracy]]`, `[[hypothesis-forum-fame-dilutes-signal]]`, `[[review]]`; mind: `[[04-rival-explanations]]`, `[[07-failure-modes]]`; other notes: `[[chen-2014-stock-opinions-social-media]]`, `[[kakhbod-2023-finfluencers]]`, `[[pedersen-2022-game-on]]`.

Finfluencers. Meme stocks. Echo chambers in markets.
