---
id: jiang-2024-bank-fragility-2023
type: source-note
title: "Monetary tightening and U.S. bank fragility in 2023: Mark-to-market losses and uninsured depositor runs?"
authors: ["Jiang, Erica Xuewei", "Matvos, Gregor", "Piskorski, Tomasz", "Seru, Amit"]
year: 2024
venue: "Journal of Financial Economics, 159, 103899"
doi_or_url: 10.1016/j.jfineco.2024.103899
verified: true
verified_via: https://ideas.repec.org/a/eee/jfinec/v159y2024ics0304405x24001223.html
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
  verdict: pass
  date: 2026-12-13
  notes:
    - "journal abstract re-fetched on IDEAS/RePEc: 10% and about $2 trillion match; Crossref confirms volume 159, article 103899, 2024, four authors"
    - "NBER w31048 abstract re-fetched on OpenAlex: the 10%, 10%, 1%, 190 banks and $300 billion figures match and are labelled as working-paper figures"
    - "Drechsler et al. (10.1111/jofi.70034) abstract re-opened; the summary matches"
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0237 (L-B optional)'
  opened:
  - 'https://api.openalex.org/works/doi:10.21033/wp-2025-04 (200): Kelly and Rose, abstract read.'
  changed:
  - 'Replication and critique: one bullet added for the Kelly and Rose 2025 working paper, which argues against the balance-sheet account.'
  - 'Cards that depend on it: the line that nothing cites the note is replaced by the case that cites it.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; Kelly and Rose abstract at OpenAlex and the kelly-2025-rushing-to-judgment note (fact 3, pp. 3-4; predictive power, p. 17). The case silicon-valley-bank-run-2023 lists the note in sources.", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Rising interest rates cut the market value of US bank assets. A bank with large losses, thin capital and many uninsured depositors can then suffer a self-fulfilling run even when its assets are fully liquid.

## Method
The authors re-value the assets of US banks at market prices after the rate rises from the first quarter of 2022 to the first quarter of 2023. The journal abstract was read on IDEAS/RePEc and the 2023 working-paper abstract (NBER w31048) on OpenAlex.

## Key findings
- Journal abstract: bank assets lost about 10% on average, about $2 trillion in total.
- Fragility depends on three things together: asset losses, low capital and, above all, uninsured leverage.
- Working-paper abstract: 10% of banks had larger unrecognised losses than Silicon Valley Bank and 10% had lower capital, but only 1% had higher uninsured leverage.
- Working-paper abstract: if half of uninsured depositors left, almost 190 banks with $300 billion in assets could not cover insured deposits.

## Replication and critique
- No retraction on the Crossref record.
- The paper contests the simple account that the bank failed because of unusually bad bond bets.
- [[cipriani-2024-tracing-bank-runs]] adds that many banks with similarly weak fundamentals were not run on, so fundamentals alone do not pick the victims.
- Drechsler, Savov, Schnabl and Wang (DOI 10.1111/jofi.70034) locate the run risk elsewhere: in the value of paying depositors below-market rates, which vanishes if uninsured depositors leave (abstract read on OpenAlex).
- [[kelly-2025-rushing-to-judgment]], a working paper, argues against a balance-sheet account of the kind given here. On its reading, unrealized losses and uninsured deposits do not pick out well which banks were run on, and a business model built on crypto and venture-capital clients does better. Per that note it is a critique and synthesis, not a new test, and it grants that the standard ratios keep some predictive power.

## What it changes in the map
It makes the run a coordination problem with multiple equilibria: beliefs about what other depositors will do decide the outcome.

## Cards that depend on it
The case [[silicon-valley-bank-run-2023]] cites it as of 2026-12-20.
