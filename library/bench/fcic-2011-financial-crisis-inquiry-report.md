---
id: fcic-2011-financial-crisis-inquiry-report
type: source-note
title: "The Financial Crisis Inquiry Report: Final Report of the National Commission on the Causes of the Financial and Economic Crisis in the United States"
authors: ["Financial Crisis Inquiry Commission"]
year: 2011
venue: "U.S. Government Publishing Office, official government edition (SuDoc Y 3.2:F 49/2/C 86)"
doi_or_url: https://www.govinfo.gov/app/details/GPO-FCIC
verified: true
verified_via: https://www.govinfo.gov/wssearch/getContentDetail?packageId=GPO-FCIC
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: report
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "govinfo record re-fetched: title, SuDoc number, issue date, 20 May 2009, ten members, 700 witnesses, 19 hearing days and 126 dissent pages all match"
    - "report PDF opened (pages 1-60): six adopting and four dissenting commissioners, the six conclusions and the GSE finding match"
    - "fix: derivatives and rating agencies were described with one phrase; reworded to match the report's two separate conclusions; source of the vote stated in Method"
    - "no dollar figures in the note; none added"
    - "skeptic 2026-12-13, second key on the librarian's dated list in Method: re-downloaded the govinfo PDF; PDF page 4 (title leaf) says the report was submitted by the commission pursuant to Public Law 111-21, January 2011, with no day; PDF page 2 says the printing includes the errata found on the FCIC website as of February 25, 2011; re-fetched the govinfo detail record (Date Issued February 25, 2011; dateIssued 25 Feb. 2011; origDateIssued 2011-02-25). The list states each date at the place given and keeps submission apart from issue. Status verified stands."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
The official US inquiry into the 2008 crisis concludes that the crisis could have been avoided.

## Method
A statutory commission of ten members, created by the Fraud Enforcement and Recovery Act signed on 20 May 2009. According to the govinfo record, its work comprised 19 days of public hearings, interviews with over 700 witnesses, and a review of documents running to millions of pages.

Dates, kept apart because they mean different things:
- Submitted: January 2011. The title page of the report PDF (PDF page 4, the unnumbered title leaf) says the Commission submitted the report under Public Law 111-21 in January 2011. It gives the month only, no day.
- Issued: 25 February 2011. This is the govinfo issue date. The govinfo record lists "Date Issued" as February 25, 2011 (record field `origDateIssued`: 2011-02-25).
- The same date appears on PDF page 2 of the printed edition, which says the printing includes the errata posted on the FCIC website as of 25 February 2011. So the govinfo date matches the corrected printing, not the submission.

The vote, the dissenters' names and the list of conclusions come from the front matter of the report PDF (https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf).

## Key findings
- The majority lists its conclusions as: the crisis was avoidable; regulation and supervision failed widely; governance and risk management failed at systemically important firms; excess borrowing and opacity made the system fragile; government was unprepared; accountability and ethics broke down.
- Falling lending standards and the securitization pipeline spread the damage. The majority says over-the-counter derivatives contributed significantly, and that the failures of credit rating agencies were essential to the crisis.
- Fannie Mae and Freddie Mac contributed but were not a primary cause, in the majority's view.
- Dollar figures in the report: the text layer of the PDF dropped digits when extracted. Not verified.

## Replication and critique
- Six commissioners adopted the report. Four dissented: Hennessey, Holtz-Eakin, Thomas and Wallison. The record says the volume holds 126 pages of dissenting views.
- Academic work disputes parts of the lending story. [[mian-2009-mortgage-credit-expansion]] supports a credit-supply account. [[adelino-2016-middle-class-mortgage-crisis]] finds the boom and the defaults ran across all income groups. [[cheng-2014-wall-street-housing-bubble]] finds securitization insiders did not act as if they saw a bubble.

## What it changes in the map
It supplies the official timeline and the list of institutional actors for the housing-bubble case.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cases: `[[us-housing-bubble-2008]]`; other notes: `[[cheng-2014-wall-street-housing-bubble]]`.

Earlier plan: Intended for the US housing bubble 2008 case autopsy and the mania anatomy cards.
