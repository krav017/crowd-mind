---
id: liu-2026-terra-luna-run
type: source-note
title: "Anatomy of a run: The Terra Luna crash"
authors: ["Liu, Jiageng", "Makarov, Igor", "Schoar, Antoinette"]
year: 2026
venue: "Journal of Financial Economics, 184, 104359"
doi_or_url: 10.1016/j.jfineco.2026.104359
verified_via: https://api.openalex.org/works/doi:10.1016/j.jfineco.2026.104359
access: open
tier: frontier
evidence_type: primary-study
independence_group:
verified: true
verified_on: 2026-12-13
unverified_reason:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
redteam_r6:
  date: 2026-12-19
  verdict: pass
  auditor: skeptic
  opened:
    - "Crossref and OpenAlex (W7206213537) records for 10.1016/j.jfineco.2026.104359 re-fetched: title, three authors, Journal of Financial Economics 184, article 104359, October 2026; no update relation; is_retracted false. Crossref record for the working paper 10.3386/w31160 re-fetched: NBER, April 2023."
    - "Abstract re-read at OpenAlex. Each Key finding is in it. The abstract has no magnitudes and the note records none."
    - "Later replies and critiques: OpenAlex citing works of the article and of the working paper screened by title for comment, reply, critique, correction and retraction. None found."
    - "Briola and co-authors: Crossref record (Finance Research Letters 51, article 103358) and the arXiv 2207.13914 full text opened; 61 coins and the no-herding result match the note's sentence. It has no note and is context, not support."
    - "Own words: no 7-word run shared with the abstract (script check). No quote."
    - "Citing files checked: frontier/review.md section 4, frontier/frontier-retail-investors-and-social-finance.md, frontier/hypothesis-run-chatter-follows-large-exits.md and cases/markets/crypto-cycle-2021.md say that big, expert holders reacted first and that their exits set the run going, that holders could watch the ledger, and that early growth rested on subsidised deposit rates. Each matches Key findings and none adds a number."
  fixes: []
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Skeptic re-fetched OpenAlex and Crossref for DOI 10.1016/j.jfineco.2026.104359: title, three authors, Journal of Financial Economics 184, article 104359, print October 2026; is_retracted false. NBER w31160, April 2023, confirmed on Crossref. Every finding is in the abstract; the abstract has no magnitudes and the note records none."
    - "Briola and co-authors: arXiv 2207.13914 abstract and Crossref record (Finance Research Letters 51, January 2023) re-opened; 61 coins and the absence-of-herding result match. It has no note and is context, not support."
  fixes:
    - "Reworded three findings that sat close to the abstract's phrasing."
    - "Corrected the replication-package line: the deposit is linked to the journal DOI on Crossref, not the working-paper DOI, and was not opened."
---
## Thesis
The May 2022 collapse of the Terra blockchain was a run, produced by three forces acting together: subsidised money creation, transactions that everyone could watch in real time, and holdings concentrated in a few large investors.

## Method
Forensic study of granular blockchain records for the Terra system, including deposit flows into its Anchor savings protocol. Record and abstract opened on OpenAlex. The paper first circulated in April 2023 as NBER Working Paper 31160 (DOI 10.3386/w31160, seen on Crossref). The abstract reports no sample sizes or magnitudes.

## Key findings
- The stablecoin grew on deposit rates propped up by large subsidies. Depositors came for the rate and used few other services.
- Public ledgers let investors see the fundamentals weaken and see each other leave.
- Big and expert holders were quicker to act on bad news, and their exits set the run going.
- The authors conclude that an open ledger did not make small and large holders equal; combined with concentrated holdings it made the system more fragile.

## Replication and critique
OpenAlex marks the paper as not retracted. Crossref links a Mendeley Data deposit (data.mendeley.com/datasets/j5d8n7hzdy/4) to the journal article. The deposit was not opened, so its contents are not verified. An earlier study by another team, Briola and co-authors (Finance Research Letters 51, 2023, DOI 10.1016/j.frl.2022.103358; arXiv 2207.13914 abstract opened), reviews the trigger events and reports no herding across 61 large cryptocurrencies during the fall. It has no note yet. Wallet labels rest on the authors' own address tagging.

## What it changes in the map
It contests the popular story of a single outside attack on the peg. The abstract's account is internal: weak fundamentals plus visible exits. It also reverses a common claim about transparency. When exits are observable, fast large holders move first and small holders are left behind, as in [[cornelli-2023-crypto-shocks-retail-losses]].

## Cards that depend on it
None yet. Candidate use: the 2020-2022 crypto case, and cards on bank runs and information cascades.
