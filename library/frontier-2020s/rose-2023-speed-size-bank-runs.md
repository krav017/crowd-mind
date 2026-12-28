---
id: rose-2023-speed-size-bank-runs
type: source-note
title: "Understanding the Speed and Size of Bank Runs in Historical Comparison"
authors: ["Rose, Jonathan"]
year: 2023
venue: "Economic Synopses, 2023, No. 12, Federal Reserve Bank of St. Louis"
doi_or_url: 10.20955/es.2023.12
verified: true
verified_via: https://api.crossref.org/works/10.20955/es.2023.12
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: review
independence_group: rose-fed-bank-run-history
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: minor
  date: 2026-12-14
  notes:
    - "Crossref and OpenAlex records re-opened (Economic Synopses 2023 no. 12, one author); essay re-read on the St. Louis Fed page: table figures (30% in 10 days; 10.1%, 4.4%; 25% plus 62%; 20% plus 9%; 57% over 7-14 days; 52% possibly 7 days; insured 6, 10, 11, 32 and 15%), wire use since the late 1970s, 1,600 withdrawals averaging $11.6 million, the SEN and Signet networks and the Conclusion all match the sections named. is_retracted false. Fixed in place: the Thesis said technology explains 'only a little'; the essay says it explains some of the speed, mainly for households and small firms, reworded."
---
## Thesis
The 2022-2023 bank runs were faster and larger than any US run since the Depression. Faster technology explains some of that, mostly for households and small firms. The most unusual feature was the depositor base: large depositors at the failed banks were linked to each other or worked in the same sector, so they pulled money at the same time.

## Method
Record confirmed on Crossref (St. Louis Fed, Economic Synopses, 2023, one author) and on OpenAlex (`https://api.openalex.org/works/doi:10.20955/es.2023.12`, `is_retracted: false`, issue 12). Full text read on the St. Louis Fed page dated 26 May 2023 (`https://research.stlouisfed.org/publications/economic-synopses/2023/05/26/understanding-the-speed-and-size-of-bank-runs-in-historical-comparison`, which redirected to the stlouisfed.org On the Economy copy). The PDF link in OpenAlex redirected to an unrelated page.
- A short historical essay. It compares the size, speed and insurance coverage of the worst runs of 1984 (Continental Illinois), 2008 (Washington Mutual, Wachovia) and 2022-2023 (Silvergate, Silicon Valley Bank, Signature, First Republic).
- Sources are regulator reports, earnings releases and older histories. It is not an econometric test.

## Key findings
Locations refer to section headings of the web essay.
- Table "Selected Deposit Runs from 1984 to 2023": Continental Illinois lost 30% of funding over 10 days in 1984. Washington Mutual lost 10.1% over 16 days and Wachovia 4.4% over 19 days in 2008. Silicon Valley Bank lost 25% in one day, with 62% more queued for the next day. Signature lost 20% in one day, with 9% more queued. First Republic lost 57% over about 7 to 14 days. Silvergate lost 52%, possibly within 7 days.
- Same table: insured shares of deposits before the run were 6% at Silicon Valley Bank, 10% at Signature, 11% at Silvergate and 32% at First Republic, against 15% at Continental Illinois.
- "Electronic Withdrawal Technology": large firms could already move money by wire in the late 1970s. The 1984 Continental run was mainly electronic. Newer tools probably cut a few hours to a day or two from withdrawals by households and small firms. The author finds little sign that 1984 or 2008 depositors were held back by days.
- "Large Corporate Depositors": large corporate accounts drove the runs in 1984, 2008 and 2022-2023. At Signature, the run came from about 1,600 withdrawals averaging $11.6 million each.
- "Distinct Depositor Bases": Silvergate and Signature served crypto firms that paid each other in real time through the banks' own payment networks. Silicon Valley Bank depositors shared venture-capital backers and talked to each other during the run.
- "Conclusion": the depositor base is the most unusual feature from a historical view. If depositor ties drive speed, supervisors should gather data on how alike depositors are. If technology drives it, outflow assumptions should rise for all uninsured depositors.

## Replication and critique
- No retraction: OpenAlex `is_retracted` is false and Crossref shows no update notice.
- A short policy essay from one Fed economist, not a peer-reviewed study. It compares a handful of cases and does not estimate effects.
- It weighs all three factors named by regulators (technology, social media, connected depositors), but only by historical comparison. It does not separate them statistically.
- [[kelly-2025-rushing-to-judgment]] extends this argument and shares an author, so the two count as one line of evidence (same `independence_group`).
- [[benmelech-2023-branch-density-runs]] and [[koont-2024-digital-bank-walks]] find that digital channels do change deposit behavior. Their designs speak to deposit flows across many banks, not to the speed of the few big runs.
- [[cipriani-2024-tracing-bank-runs]] (payment data, March 2023) also finds that large rather than small depositors drove the runs, which fits this essay.

## What it changes in the map
It moves the explanation of run speed away from apps and toward depositor networks: a small number of large, connected depositors acting together. That is a crowd mechanism, but the crowd is a few hundred treasurers, not the public.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cases: `[[silicon-valley-bank-run-2023]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[review]]`; other notes: `[[benmelech-2023-branch-density-runs]]`, `[[kelly-2025-rushing-to-judgment]]`.

Earlier plan: Requested for frontier/frontier-retail-investors-and-social-finance.md (the run-speed Unknown).
