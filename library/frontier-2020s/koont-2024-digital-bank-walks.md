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
last_checked: 2026-12-27
review:
  verdict: minor
  date: 2026-12-14
  notes:
    - "Crossref record re-opened (report, NBER, June 2024, Koont, Santos, Zingales); OpenAlex abstract re-read and matches the Thesis and Key findings; is_retracted false. SSRN versions 4443273, 4874245 and 5393266 confirmed on Crossref, 4891224 on OpenAlex. The 14% to 22% figure and the critique were checked in the Kelly and Rose PDF, p. 29, footnote 90. Fixed in place: two Key findings lines shared 7-word runs with the abstract, reworded."
redteam_r7:
  date: '2026-12-20'
  auditor: skeptic
  part: gate 5 red-team round 7, part C
  verdict: minor
  opened:
  - 'Crossref record re-fetched (report, NBER, June 2024, no update notice). OpenAlex: is_retracted false, 43 citations, abstract matches the Thesis and Key findings. NBER full text returned 403 and was not retried.'
  - 'Kelly and Rose PDF footnote 90 re-read: the 14% to 22% figure is there; they call the finding very important, with fewer implications for runs.'
  - Citing-works screen found a contrary SSRN study, Fascione et al. 2025 (doi 10.2139/ssrn.5388190), abstract read on OpenAlex. A 2026 Economics Letters paper (Rivero Leiva) is theory, not a reply.
  fixes:
  - 'Kelly sentence said they call the finding important for deposit pricing; the footnote does not name deposit pricing. Reworded to: a very important finding but one with fewer implications for runs.'
  - 'Added the Mind the App study to Replication and critique as an outside find (not a library note, not support): in ECB-supervised banks online banking slightly amplified extreme outflows, a mobile app added nothing, and neither moved deposit volatility in calm periods.'
  - last_checked moved from 2026-12-14 to 2026-12-20.
second_key_r7:
  agent: librarian
  date: '2026-12-20'
  scope: 'Second key on the two redteam_r7 additions: the Kelly and Rose wording (Replication and critique, third bullet) and the Fascione et al. 2025 outside find (fifth bullet).'
  opened:
  - 'https://www.chicagofed.org/publications/working-papers/2025/2025-04 (HTTP 200) and the PDF it links, https://www.chicagofed.org/-/media/publications/working-papers/2025/wp2025-04.pdf?sc_lang=en (HTTP 200, 1,265,375 bytes): footnote 90 found on PDF p. 30, printed p. 29.'
  - 'https://api.openalex.org/works/doi:10.2139/ssrn.5388190 (HTTP 200): title, five authors, SSRN Electronic Journal 2025, preprint, is_retracted false; abstract rebuilt and read.'
  items:
  - 'Footnote 90, printed p. 29: Kelly and Rose call the Koont finding very important and say it has fewer implications for how bank runs behave; they add that the 2023 runs did not come from banks unwilling to raise deposit rates and that deposit betas did not rise above trend after the runs, citing Luck and Plosser 2024. The 14% to 22% figure for a digital bank with brokerage is there. The note matches. Deposit pricing is not named in the footnote, so the redteam_r7 reword was right.'
  - 'Wording flag, not a correction: the note''s phrase shares a 5-word run with the footnote (a very important finding but) and is close to it in structure, unquoted. Under the 7-word line, but a future copy check may flag it; quote marks or a looser paraphrase would close it.'
  - 'Fascione, Jacoubian, Scheubel, Stracca and Wildmann, Mind the App: Do European Deposits React to Digitalisation?, SSRN 2025, doi 10.2139/ssrn.5388190: names and title match. Abstract: in large ECB-supervised banks, more online banking use gives a small amplification of extreme outflows (deposits-at-risk, quantile regressions); a mobile app adds no further effect; neither has a causal effect on deposit volatility in normal times. The note matches. The abstract says large banks; the note says banks supervised by the ECB, which is not wrong. The abstract also says social media matter only in idiosyncratic cases; the note omits that, which is fine.'
  - 'Marked as not a library note and not support: right. No run of 6 or more words shared with the Fascione abstract.'
  verdict: pass
  corrected: none
redteam_fix_r1: {date: 2026-12-26, changed: "Thesis direction corrected from the abstract opened today on OpenAlex and IDEAS: franchise value effect ambiguous, duration always longer, which the authors link to less stability; working-paper status re-checked and dated; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full fresh review. Crossref 10.3386/w32601 and OpenAlex opened (200): report, June 2024, three authors, no update notice, not retracted. Abstract read on OpenAlex and IDEAS: outflows and pass-through both larger where a bank offers an app and brokerage; franchise value effect ambiguous, depending on servicing cost; franchise duration unambiguously up, undermining stability. Thesis and Key findings now match it, so the wrong direction is cured. No journal version: OpenAlex title search returns the NBER report and four SSRN versions. Kelly and Rose PDF re-opened (printed p. 29, footnote 90): 14-22% less valuable at the most extreme, fewer implications for runs, no above-trend rise in betas. Fascione 2025 abstract re-opened on OpenAlex: matches. benmelech-2023 line matches that note. Fixed in place, map section: 'Apps make many small savers more rate-sensitive' named a group no opened page names and read as cause; it now restates the bank-level result in Key findings. 7-word scan against the abstract, Fascione and Kelly: no run. NBER full text not opened.", verdict: minor}
---
## Thesis
Digital banking makes deposits less sticky. When policy rates rise, banks with mobile apps lose deposits faster and must pass more of the rate rise to savers. The effect on what the deposit franchise is worth is ambiguous. Its duration always gets longer, and the authors say the longer duration undermines bank stability. The abstract does not spell out the step from longer duration to less stability, and the full text was not opened.

## Method
Record confirmed on Crossref (report, NBER, June 2024, three authors) and on OpenAlex (`https://api.openalex.org/works/doi:10.3386/w32601`, `is_retracted: false`). Abstract read on OpenAlex and on IDEAS/RePEc (`https://ideas.repec.org/p/nbr/nberwo/32601.html`). The NBER full text returned 403 here, so design details beyond the abstract are not verified.
- A model of deposit stickiness predicts that digital access raises the response of deposit levels and deposit rates to the Fed funds rate.
- The test uses US bank data. It compares banks with and without mobile apps and brokerage services.
- Earlier and later versions exist on SSRN (doi 10.2139/ssrn.4443273 from 2023; 10.2139/ssrn.4874245 and 10.2139/ssrn.4891224 from 2024; 10.2139/ssrn.5393266 from 2025, records seen on Crossref). No journal version was found: an OpenAlex title search on 2026-12-26 returned the NBER report and the four SSRN versions only.

## Key findings
- Abstract: as rates rise, banks that offer a mobile app and brokerage lose more deposits ("walks") and pass more of the rate rise on to savers; the abstract calls both gaps significant.
- Abstract: whether digital service raises or lowers what the deposit franchise is worth is ambiguous. It depends on how much digital service lowers the cost of handling deposits.
- Abstract: digitalization always lengthens the franchise's duration, which the authors say undermines stability.
- Size of effect, second-hand only: [[kelly-2025-rushing-to-judgment]] (p. 29, footnote 90) reports that, in the most extreme case, a digital bank that also offers brokerage has a deposit franchise 14% to 22% less valuable. This number was read in Kelly and Rose, not in the paper itself.

## Replication and critique
- No retraction: OpenAlex `is_retracted` is false and Crossref shows no update notice.
- Working paper, not peer reviewed (checked 2026-12-26, see Method).
- [[kelly-2025-rushing-to-judgment]] (p. 29, footnote 90) calls it a very important finding but one with fewer implications for runs. They argue: the 2023 runs did not come from banks refusing to raise rates, and deposit betas did not rise above trend after the runs (their reading of Luck and Plosser 2024, not opened here).
- [[benmelech-2023-branch-density-runs]] reaches a related result with a different proxy for digital banking (branch density).
- Contrary outside find, recorded by the skeptic on 2026-12-20 (not a library note, not cited as support): Fascione, Jacoubian, Scheubel, Stracca and Wildmann, "Mind the App: Do European Deposits React to Digitalisation?", SSRN 2025, doi 10.2139/ssrn.5388190 (record and abstract read on OpenAlex). In banks supervised by the ECB, they find that online banking slightly amplified extreme deposit outflows, a mobile app added nothing beyond that, and in calm periods neither online banking use nor a mobile app caused deposits to swing more. This is a different market and a different outcome (volatility and tail outflows, not rate pass-through), so it limits how far the US result can be generalized rather than refuting it.
- The study is about slow outflows driven by rates ("walks"), not about the hour-by-hour panic of a run. It should not be cited as direct evidence on run speed.

## What it changes in the map
It shows that the deposit channel itself changes how depositors move money. At banks with apps and brokerage, deposits respond more to rates. The link to crowd panic is indirect: a walk is many people acting on a price signal, not on each other.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cases: `[[silicon-valley-bank-run-2023]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[review]]`; other notes: `[[benmelech-2023-branch-density-runs]]`, `[[kelly-2025-rushing-to-judgment]]`, `[[rose-2023-speed-size-bank-runs]]`.
