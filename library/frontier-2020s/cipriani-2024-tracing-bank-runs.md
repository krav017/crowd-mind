---
id: cipriani-2024-tracing-bank-runs
type: source-note
title: "Tracing Bank Runs in Real Time"
authors: ["Cipriani, Marco", "Eisenbach, Thomas M.", "Kovner, Anna"]
year: 2024
venue: "Federal Reserve Bank of New York Staff Reports, no. 1104"
doi_or_url: 10.59576/sr.1104
verified: true
verified_via: https://api.openalex.org/works/doi:10.59576/sr.1104
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-14
critscan_fix:
  date: 2026-12-14
  found: "A revised version, Federal Reserve Bank of Richmond Working Paper 24-10 (doi 10.21144/wp24-10, September 2024), abstract read at https://api.openalex.org/works/doi:10.21144/wp24-10. Its abstract reframes the result: runs were driven by relatively few but large depositors moving to the largest banks and out of the banking system; run banks show both fundamental and non-fundamental drivers (solvency, liquidity, deposit concentration, coordination on public signals); survivors bridged outflows with Federal Home Loan Bank and discount-window borrowing and later replaced uninsured with insured deposits at higher rates."
  changed: "Method names both versions. Key findings add the revised framing and mark which statements come from which abstract. Replication and critique notes the revision and narrows the absence claims with searched lists. Status lowered to draft for skeptic re-check."
previous_review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "record and abstract re-fetched on OpenAlex: authors, 2024, Staff Reports series; twenty-two banks and all five findings are in the abstract; not retracted"
    - "staff report, not peer reviewed: stated in the note; evidence_type primary-study kept because it reports original data"
    - "no untraced numbers"
librarian_change: "2026-12-13: narrowed the depositor finding to the abstract wording (large rather than small depositors drove the runs); status lowered from verified to reviewed until the skeptic re-checks."
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Re-check of the narrowed depositor wording. OpenAlex abstract and Crossref record re-opened (Staff Reports, May 2024, three authors). 'Driven by large (institutional) depositors, rather than many small (retail) depositors' matches the note; twenty-two banks and the other findings match; no untraced numbers."
---
## Thesis
The March 2023 bank runs were wider than the two failures suggest and narrower than stock prices suggest. Large institutional depositors drove them.

## Method
An observational study that uses high-frequency interbank payments data to follow deposit flows bank by bank in March 2023. It is a central bank staff report, not a peer-reviewed article. Two versions exist: New York Fed Staff Report 1104 (May 2024, the version cited here) and a revised Richmond Fed Working Paper 24-10 (September 2024, doi 10.21144/wp24-10). Only the two abstracts were read, both on OpenAlex.

## Key findings
- Twenty-two banks suffered a run. That is far more than the two that failed, and fewer than the number with large stock price falls.
- The runs were driven by large, institutional depositors rather than by many small, retail ones. The abstract gives no count or share of small depositors who stayed put, so none is claimed here.
- Run banks had weak fundamentals, but many banks with similarly weak fundamentals were not run on.
- Run banks were disproportionately publicly traded, which the authors read as evidence of coordination on a public signal.
- Banks that survived did so by borrowing new funds and then raising deposit rates, not by selling liquid securities.
- The revised abstract (Richmond Fed WP 24-10) restates the results. It calls the 22 runs ten times the two failures. It says relatively few but large depositors drove them, moving money to the largest banks and out of the banking system. It reads run banks' traits as showing both fundamental and non-fundamental drivers: solvency, liquidity, deposit concentration and coordination through public signals. Survivors bridged the outflow by borrowing from the Federal Home Loan Banks and the discount window, and later replaced lost uninsured deposits with insured deposits at higher rates.
- The revised abstract does not repeat three points of the first: the comparison with stock-price falls, the remark that many similarly weak banks were not run on, and the "not by selling securities" wording. The full text was not read, so whether those results were dropped or only left out of the abstract is not verified.
- Dollar sizes of outflows: not read on an opened page. Not verified.

## Replication and critique
- No retraction on the OpenAlex record for either version (checked 2026-12-14). A September 2024 revision exists (see Method); its abstract adds deposit concentration as a run driver and names where the money went. No journal version was found (searched: OpenAlex works by the second author since June 2024 and OpenAlex title search, 2026-12-14).
- No independent replication was found; the payments data are confidential, so outside checks are hard (searched: OpenAlex works citing the staff report, 69 records, titles scanned on 2026-12-14).
- It contests the popular account of a mass retail panic.
- It qualifies [[cookson-2026-social-media-bank-run]]: if a few large depositors moved the money, social media is at most a coordination signal among professionals.
- It agrees with [[jiang-2024-bank-fragility-2023]] that fundamentals set the risk, and adds that they do not pick the victims.

## What it changes in the map
A modern bank run is a small-number coordination event among large, connected depositors watching the same public signals.

## Cards that depend on it
None yet. Intended for the Silicon Valley Bank run 2023 case autopsy.
