---
id: hale-2018-futures-bitcoin-prices
type: source-note
title: "How Futures Trading Changed Bitcoin Prices"
authors: ["Hale, Galina", "Krishnamurthy, Arvind", "Kudlyak, Marianna", "Shultz, Patrick"]
year: 2018
venue: "FRBSF Economic Letter 2018-12, Federal Reserve Bank of San Francisco"
doi_or_url: https://www.frbsf.org/research-and-insights/publications/economic-letter/2018/05/how-futures-trading-changed-bitcoin-prices/
verified_via: https://www.frbsf.org/research-and-insights/publications/economic-letter/2018/05/how-futures-trading-changed-bitcoin-prices/
access: open
tier: bench
evidence_type: report
independence_group:
verified: true
verified_on: 2026-12-13
unverified_reason:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Skeptic re-opened the San Francisco Fed page: Economic Letter 2018-12, 7 May 2018, four authors match. Traced on the page: under 1,150 dollars until 22 February 2017; about 10 months of rise; peak 19,511 dollars on 17 December 2017; CME futures 17 December; CBOE 10 December with thin trading; about six times the daily volume; about 12,000 against 200,000 bitcoins; the post-peak fall larger than two earlier 2017 reversals, which recovered in about a month."
    - "evidence_type report is right: descriptive letter, no formal test, and the note says so. The two later formal tests are named as unopened. Wording is the note's own."
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the Augustin 2023 abstract (opened today) is summarised and the Hattori record is marked as having no abstract; deps line names the case that cites the note"}
redteam_refix_r1: {date: 2026-12-27, changed: "Replication and critique: two later papers that test this claim directly now carry their results from abstracts opened on IDEAS, and they disagree (Hattori and Ishida find no link, Liu and colleagues find one)"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Full diff against ebc3b01, note read whole. San Francisco Fed page re-opened today and every figure found on it; Hattori and Ishida and Liu and colleagues abstracts opened on IDEAS (no link against a link); Augustin 2023 abstract opened. Shared runs are names and addresses only.", verdict: pass}
---
## Thesis
The 2017 peak was not a random change of mood. Bitcoin could be bought but not easily sold short, so only optimists set the price. Futures gave pessimists a way in, and the price turned.

## Method
A short central-bank research letter dated 7 May 2018, opened on the San Francisco Fed site. It gives a price timeline from Bloomberg data, compares the three largest price falls of 2017, and applies the Fostel and Geanakoplos account of how new instruments let pessimists trade. It is descriptive; there is no formal test.

## Key findings
All figures are from the opened letter.
- The price stayed under 1,150 US dollars until 22 February 2017, then rose for about ten months.
- It peaked at 19,511 US dollars on 17 December 2017.
- That was the day futures began trading on the Chicago Mercantile Exchange. The Chicago Board Options Exchange had opened futures on 10 December, with thin trading.
- Daily futures volume in the following month was about six times the level when only the first exchange was open.
- The fall after the peak was deeper and longer than the two earlier falls of 2017.

## Replication and critique
The argument rests on one coincidence in time. First-week futures volume was small beside spot turnover, by the letter's own figures (about 12,000 against 200,000 bitcoins). Two later papers test the claim directly, and they disagree. Neither has a note here; both abstracts were opened on IDEAS on 2026-12-27. Hattori and Ishida (2021, North American Journal of Economics and Finance 56, 101322, DOI 10.1016/j.najef.2020.101322; https://ideas.repec.org/a/eee/ecofin/v56y2021ics1062940820302096.html) use high-frequency data. They find no significant link between futures trading and returns, and conclude that the futures did not cause the crash. Liu, Wan, Zhang and Zhao (2020, Finance Research Letters 34, 101259, DOI 10.1016/j.frl.2019.08.007; https://ideas.repec.org/a/eee/finlet/v34y2020ics1544612319302211.html) find that bitcoin returns fell with the launch, while seven other large coins showed no such fall. They hold the launch partly responsible. The two use different data and different comparisons, so the question is open. A third paper asks about market quality. Augustin, Rubtsov and Shin (2023, Management Science 69(11), DOI 10.1287/mnsc.2023.4900; abstract opened on OpenAlex on 2026-12-26) compare the bitcoin-dollar pair with other pairs after the December 2017 launch. They report that prices on different exchanges moved together more closely, and that price efficiency, market quality and liquidity rose. They read the futures as letting investors get round limits on short selling. Their abstract does not test whether the launch caused the price fall. A rival supply-side account is [[griffin-2020-bitcoin-untethered]].

## What it changes in the map
It adds a market-structure rival to herding: one-sided markets overprice until short selling arrives. It also fixes the dates of the 2017 peak. Descriptive; not advice.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[crypto-cycles]]`; cases: `[[bitcoin-bubble-2017]]`.
