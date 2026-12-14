---
id: koont-2024-digital-bank-walks
type: source-note
title: "Destabilizing Digital \"Bank Walks\""
authors: ["Koont, Naz", "Santos, Tano", "Zingales, Luigi"]
year: 2024
venue: "NBER Working Paper 32601, National Bureau of Economic Research"
doi_or_url: 10.3386/w32601
verified: true
verified_via: https://api.crossref.org/works/10.3386/w32601
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: minor
  date: 2026-12-14
  notes:
    - "Crossref record re-opened (report, NBER, June 2024, Koont, Santos, Zingales); OpenAlex abstract re-read and matches the Thesis and Key findings; is_retracted false. SSRN versions 4443273, 4874245 and 5393266 confirmed on Crossref, 4891224 on OpenAlex. The 14% to 22% figure and the critique were checked in the Kelly and Rose PDF, p. 29, footnote 90. Fixed in place: two Key findings lines shared 7-word runs with the abstract, reworded."
---
## Thesis
Digital banking makes deposits less sticky. When policy rates rise, banks with mobile apps lose deposits faster and must pass more of the rate rise to savers. That shortens the life of the deposit franchise and makes banks less stable.

## Method
Record confirmed on Crossref (report, NBER, June 2024, three authors) and on OpenAlex (`https://api.openalex.org/works/doi:10.3386/w32601`, `is_retracted: false`). Abstract read on OpenAlex and on IDEAS/RePEc (`https://ideas.repec.org/p/nbr/nberwo/32601.html`). The NBER full text returned 403 here, so design details beyond the abstract are not verified.
- A model of deposit stickiness predicts that digital access raises the response of deposit levels and deposit rates to the Fed funds rate.
- The test uses US bank data. It compares banks with and without mobile apps and brokerage services.
- Earlier and later versions exist on SSRN (doi 10.2139/ssrn.4443273 from 2023; 10.2139/ssrn.4874245 and 10.2139/ssrn.4891224 from 2024; 10.2139/ssrn.5393266 from 2025, records seen on Crossref). No journal version was found as of 2026-12-13.

## Key findings
- Abstract: as rates rise, banks that offer a mobile app and brokerage lose more deposits ("walks") and pass more of the rate rise on to savers; the abstract calls both gaps significant.
- Abstract: whether digital service raises or lowers what the deposit franchise is worth is ambiguous. It depends on how much digital service lowers the cost of handling deposits.
- Abstract: digitalization always lengthens the franchise's duration, which the authors say undermines stability.
- Size of effect, second-hand only: [[kelly-2025-rushing-to-judgment]] (p. 29, footnote 90) reports that, in the most extreme case, a digital bank that also offers brokerage has a deposit franchise 14% to 22% less valuable. This number was read in Kelly and Rose, not in the paper itself.

## Replication and critique
- No retraction: OpenAlex `is_retracted` is false and Crossref shows no update notice.
- Working paper, not peer reviewed as of the check date.
- [[kelly-2025-rushing-to-judgment]] (p. 29, footnote 90) calls the finding important for deposit pricing. They argue it says little about runs: the 2023 runs did not come from banks refusing to raise rates, and deposit betas did not rise above trend after the runs (their reading of Luck and Plosser 2024, not opened here).
- [[benmelech-2023-branch-density-runs]] reaches a related result with a different proxy for digital banking (branch density).
- The study is about slow outflows driven by rates ("walks"), not about the hour-by-hour panic of a run. It should not be cited as direct evidence on run speed.

## What it changes in the map
It shows that the deposit channel itself changes how depositors move money. Apps make many small savers more rate-sensitive. The link to crowd panic is indirect: a walk is many people acting on a price signal, not on each other.

## Cards that depend on it
None yet. Requested for frontier/frontier-retail-investors-and-social-finance.md (the run-speed Unknown).
