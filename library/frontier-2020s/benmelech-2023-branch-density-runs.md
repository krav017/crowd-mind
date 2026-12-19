---
id: benmelech-2023-branch-density-runs
type: source-note
title: "Bank Branch Density and Bank Runs"
authors: ["Benmelech, Efraim", "Yang, Jun", "Zator, Michal"]
year: 2023
venue: "NBER Working Paper 31462, National Bureau of Economic Research"
doi_or_url: 10.3386/w31462
verified: true
verified_via: https://api.crossref.org/works/10.3386/w31462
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
    - "Crossref record re-opened (report, NBER, July 2023, Benmelech, Yang, Zator); OpenAlex abstract re-read: density defined as branches over deposits, deposits almost doubled 2016-2022, low-density banks drew inflows, then larger uninsured outflows and steeper stock falls in the 2023 crisis, read as hot money from digital banking. All Key findings match; is_retracted false. SSRN copy 10.2139/ssrn.4512496 confirmed on Crossref. The second-hand 4.4% figure and the critique were checked in the Kelly and Rose PDF, p. 28, footnote 85. Fixed in place: a 7-word run shared with that footnote, reworded."
---
## Thesis
Banks that hold many deposits per branch grew fast on deposits gathered through digital channels. That money proved flighty: in the 2023 banking crisis these banks lost more uninsured deposits and their shares fell harder.

## Method
Record confirmed on Crossref (report, NBER, July 2023, three authors) and on OpenAlex (`https://api.openalex.org/works/doi:10.3386/w31462`, `is_retracted: false`). Abstract read on OpenAlex and on IDEAS/RePEc (`https://ideas.repec.org/p/nbr/nberwo/31462.html`). The NBER full text returned 403 here, so design details beyond the abstract are not verified.
- Branch density is defined as the number of branches divided by total deposits. Low density is the authors' proxy for digital banking.
- The abstract covers US banks: deposit growth from 2016 to 2022, then uninsured outflows and stock prices in the 2023 crisis, compared by branch density. Sample size and estimation details are not verified.
- A same-title SSRN version exists (doi 10.2139/ssrn.4512496, record seen on Crossref). No journal version was found on Crossref or OpenAlex as of 2026-12-13.

## Key findings
- Abstract: branch density fell over the decade because branches closed and total deposits almost doubled between 2016 and 2022.
- Abstract: low-density banks drew large deposit inflows, which pushed their density lower still.
- Abstract: in the 2023 crisis, low-density banks saw steeper stock falls and larger outflows of uninsured deposits.
- Abstract: the authors read this as digital banking letting banks grow fast on uninsured deposits that behaved like hot money once conditions worsened.
- Size of effect, second-hand only: [[kelly-2025-rushing-to-judgment]] (p. 28, footnote 85) reports that, in this paper, one standard deviation lower branch density went with 4.4% more of uninsured deposits leaving in 2023 Q1. This number was read in Kelly and Rose, not in the paper itself.

## Replication and critique
- No retraction: OpenAlex `is_retracted` is false and Crossref shows no update notice.
- Working paper, not peer reviewed as of the check date.
- [[kelly-2025-rushing-to-judgment]] (p. 28, footnote 85) calls the 4.4% effect notable but not large enough to change the 2023 outcome. They argue low branch density may proxy for a narrow, undiversified client base rather than internet deposits. Silicon Valley Bank, Signature and First Republic had very low branch density, yet grew through high-touch service to niche clients.
- [[koont-2024-digital-bank-walks]] is an independent team that reaches a related result with a different proxy (mobile apps), on rate-driven outflows rather than the 2023 runs.
- [[rose-2023-speed-size-bank-runs]] argues that most run money comes from large corporate depositors, whose wire access predates digital retail banking. That limits how much a retail-channel proxy can explain.

## What it changes in the map
It is evidence that the way a bank raises deposits, here through digital channels, shaped which banks lost uninsured money in 2023. It does not separate mobile banking from social media or from depositor concentration. Branch density can stand in for all three.

## Cards that depend on it
- [[silicon-valley-bank-run-2023]] (case autopsy): cited in the Strongest counter-account as evidence for a digital-banking channel, from the abstract.

Also requested for frontier/frontier-retail-investors-and-social-finance.md (the run-speed Unknown).
