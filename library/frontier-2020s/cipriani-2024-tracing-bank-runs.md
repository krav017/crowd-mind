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
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
critscan_fix:
  date: 2026-12-14
  found: "A revised version, Federal Reserve Bank of Richmond Working Paper 24-10 (doi 10.21144/wp24-10, September 2024), abstract read at https://api.openalex.org/works/doi:10.21144/wp24-10. Its abstract reframes the result: a small number of large depositors drove the runs, shifting money into the biggest banks or out of banks altogether; run banks show both fundamental and non-fundamental drivers (solvency, liquidity, deposit concentration, coordination on public signals); survivors bridged outflows with Federal Home Loan Bank and discount-window borrowing and later replaced uninsured with insured deposits at higher rates."
  changed: "Method names both versions. Key findings add the revised framing and mark which statements come from which abstract. Replication and critique notes the revision and narrows the absence claims with searched lists. Status lowered to draft for skeptic re-check."
  resolved: "2026-12-14, skeptic, verdict minor. Both versions re-opened at OpenAlex: Staff Report 1104 (W4398147229, report, 2024-05-01, three authors, 69 citing works) and Richmond Fed WP 24-10 (W4402742187, 2024-09-23, pages 1-46); Crossref for 10.21144/wp24-10 gives 23 September 2024. Same title and authors, so the second is a revision, as the note says. Every statement about the revised abstract matches it (22 runs, ten times the two failures, few but large depositors, flows to the largest banks and out of the system, fundamental and non-fundamental drivers, FHLB and discount-window borrowing, insured deposits at higher rates). The three points absent from the revised abstract are indeed absent. No later version or journal article found: OpenAlex title search and works by Eisenbach since June 2024 re-run; a 2026 NBER paper with a similar title is by other authors (Correia, Luck, Verner). Fixed in place: the first five findings now say they come from the Staff Report abstract; three runs of seven or more words shared with the two abstracts reworded; retraction line given a searched list."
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
librarian_fix:
  date: 2026-12-14
  agent: librarian
  reason: "Read the June 2026 revision in full (NY Fed SR 1104 revised June 2026, and the identical Richmond Fed WP 24-10R). Added Section 5.1 and Tables 6 and 7 (printed pp. 27-29): uninsured-deposit effect of 1.7 to 2.1 pp against a 3.5% base, HTM losses not significant. Replaced the abstract-only statement; stated that earlier versions were not compared. Status set to draft for skeptic re-check."
review_gate5_recheck:
  verdict: minor
  date: 2026-12-19
  reviewer: skeptic
  scope: "Full skeptic check from scratch on the version of this note that cites the June 2026 full text. The 2026-12-13 review blocks above cover abstract-only text and do not count for it."
  checks:
    - "Sources opened 2026-12-19: New York Fed PDF (sr1104.pdf, 77 pages, cover 'May 2024; revised June 2026'; printed page = PDF page minus 2) and Richmond Fed WP 24-10R PDF, both read as text and compared; Crossref and OpenAlex records for both DOIs (no update-to or updated-by, is_retracted false); OpenAlex abstracts of the May 2024 and September 2024 versions; the May 2024 text at EconStor (see fixes)."
    - "Section 5.1 (p. 28): 1.7 to 2.1 pp against an unconditional 3.5%, confirmed. Table 7 (p. 29) read cell by cell: uninsured share 0.017, 0.020, 0.020 (each p < 0.05); HTM losses 0.003, 0.007, 0.007, not significant; interaction significant only in columns 4 to 6; publicly traded 0.062, 0.058, 0.052 (p < 0.01); number of uninsured accounts -0.017 (p < 0.1, column 3); adjusted R-squared 0.044, 0.053, 0.065; area under the ROC curve 0.766, 0.783, 0.833; N = 624."
    - "Table 6 (p. 27): 22 run banks, 602 others, 624 in all; uninsured share 0.490 against 0.394 (p = 0.034); HTM losses 0.099 against 0.053 (p = 0.278); tier-1 ratio 0.089 against 0.100; cash 0.037 against 0.066. Confirmed."
    - "Other locators confirmed: 18 of 22 public (p. 31); deposit concentration (Section 5.2, p. 30); FedACH (pp. 2, 11-12); Signature, 1,600 withdrawals and USD 18.6 billion (p. 17); stock returns a poor proxy (p. 8); securities holdings (p. 36); Appendix E (pp. 71-75); global-game framing (p. 26)."
    - "Abstract-based statements re-checked against the two OpenAlex abstracts: all supported."
    - "Critique search: titles of all 70 OpenAlex works citing W4398147229 and those citing W4402742187 screened for comment, critique, replication and correction; none found. No journal version (OpenAlex and Crossref title searches; Crossref also lists SSRN 4834983, which returned 403 and was not opened)."
    - "evidence_type primary-study is right (original data, staff report, not peer reviewed). independence_group empty is right: no other library note uses these payments data."
    - "Copying: no 7-word run shared with the June 2026 text, the May 2024 text or either abstract."
    - "Not opened: the September 2024 full text. A Wayback Machine capture exists (20240929044103) but three download attempts ended in a connection reset; SSRN returned 403."
  fixes:
    - "The absence claim on versions was too wide. The note said earlier versions could not be compared and that nothing could be said about changed numbers. The May 2024 text is openly archived at EconStor (hdl 10419/300494, listed on the OpenAlex record). It was opened and compared; the Method section now states what is the same and what differs. The claim is narrowed to the September 2024 text, which was not opened."
    - "A mismatch inside the June 2026 revision is now flagged: Section 5.1 says 1.7 to 2.1 pp, but the largest Table 7 coefficient for the run dummy is 0.020. The May 2024 table had 0.021 in column 3, so the sentence seems to be carried over from the older table."
    - "Retail bullet narrowed from 'no visible part' to the authors' wording (did not meaningfully contribute), with their caveats."
    - "Model-fit statements balanced. The note called the model weak; the authors read an area under the curve of about 0.8 as relatively high against about 0.7 in the crisis-prediction literature (Section 5.4, p. 33), while saying much stays unexplained. Both readings are now given. 'They do not pick the victims' softened to 'pick them only in part'."
    - "Added the panel VAR result (Section 5.3, pp. 31-32, Table 8), which bears on the order of public signals and outflows."
    - "Citing-work count updated from 69 to 70."
---
## Thesis
The March 2023 bank runs were wider than the two failures suggest and narrower than stock prices suggest. Large institutional depositors drove them.

## Method
An observational study that uses high-frequency interbank payments data (Fedwire, with a check on FedACH) to follow deposit flows bank by bank in March 2023. It is a central bank staff report, not a peer-reviewed article.

Versions. New York Fed Staff Report 1104 first appeared in May 2024 (doi 10.59576/sr.1104). A Richmond Fed Working Paper 24-10 followed in September 2024 (doi 10.21144/wp24-10). Both series now carry a revision dated June 2026.

What was read on 2026-12-14. The full PDF of the June 2026 revision, from two URLs:
- https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1104.pdf (cover: "May 2024; revised June 2026", 77 pages);
- https://www.richmondfed.org/-/media/RichmondFedOrg/publications/research/working_papers/2024/wp24-10.pdf (labelled WP 24-10R; its cover says it was revised in June 2026 in Staff Report 1104).
Apart from the cover and acknowledgements, the two texts are the same, with the same printed page numbers. Page numbers below are printed pages of this revision. Crossref (https://api.crossref.org/works/10.59576/sr.1104) still gives May 2024 as the publication date and points to the same PDF URL, so the URL now serves the revision.

Earlier versions. The New York Fed and Richmond Fed URLs now serve the June 2026 file. The May 2024 text is still openly archived at EconStor (https://www.econstor.eu/bitstream/10419/300494/1/1889659010.pdf, handle 10419/300494, cover "May 2024; revised May 2024"; opened 2026-12-19; printed page = PDF page minus 3). The September 2024 full text was not opened (a Wayback Machine capture exists but could not be downloaded; SSRN returned 403), so nothing here says what that version's tables showed. Statements below marked "abstract" come from the two earlier abstracts on OpenAlex.

May 2024 against June 2026, for the results this note uses:
- Same: 624 banks, 22 run and 602 not; the sentence giving 1.7 to 2.1 pp against 3.5% (May 2024, p. 23); the run-bank and non-run-bank means for uninsured share, HTM losses, tier-1 ratio and cash; the statement that HTM losses do not significantly predict a run (May 2024, p. 23).
- Different: tables are renumbered (means were Table 4, the regression Table 5). The column 3 coefficient on the uninsured share was 0.021 in May 2024 and is 0.020 now, because column 3 uses different controls (property-loan shares then; the number of uninsured accounts and corporate deposits now). The publicly traded coefficients were 0.061, 0.058 and 0.058; adjusted R-squared was 0.044, 0.054 and 0.057. The May 2024 table has no row for the area under the ROC curve. The chance of a run for a public bank was given as 7.5% and is 7.6% now.

Sample (Tables 6 and 7, pp. 27-29): 624 banks with payment z-scores on the run days of 9 to 14 March 2023, of which 22 were run banks and 602 were not.

## Key findings
From the June 2026 revision, Section 5 and Tables 6 and 7 (pp. 26-29):
- Uninsured deposits predict a run. A one standard deviation rise in the uninsured share of deposits adds 1.7 to 2.1 percentage points to the chance of a run, depending on the specification; the base rate of runs is 3.5% (Section 5.1, p. 28; Table 7 columns 1 to 3, coefficients 0.017, 0.020, 0.020, each p < 0.05, p. 29). The text and the table do not quite agree: the largest coefficient in the current table is 0.020, so the range it supports is 1.7 to 2.0 pp. The 2.1 matches the May 2024 table. In Table 6, uninsured deposits are 49.0% of deposits at run banks and 39.4% at non-run banks (p. 27).
- Unrealized losses on securities held to maturity (HTM) do not. Run banks had higher unrealized HTM losses relative to tier-1 capital (0.099 against 0.053), but the gap is not significant (p = 0.278, Table 6, p. 27), and in Table 7 their coefficients (0.003 to 0.007) are not significant (p. 29). The authors state this in Section 5.1 (p. 28). Their interaction with uninsured deposits becomes significant only when the outcome is the lowest payment z-score (columns 4 to 6).
- Run banks had lower tier-1 capital ratios (8.9% against 10.0%) and less cash (3.7% against 6.6% of assets) (Table 6, p. 27).
- Being publicly traded predicts a run in every column of Table 7 (run-dummy coefficients 0.052 to 0.062, p < 0.01, p. 29). 18 of the 22 run banks were public; the chance of a run was 7.6% for public banks and 1.0% for private ones (Section 5.3, p. 31).
- Order of signal and outflow: in a panel VAR on daily data from January to March 2023, lagged stock returns predict payment outflows (Granger p < 0.05) and outflows do not predict returns (Section 5.3, pp. 31-32, Table 8). The authors read stock prices as the public signal depositors coordinated on. The test covers publicly traded banks only and uses daily data.
- Uninsured deposits held in fewer accounts (more concentrated) also predict a run, after controlling for the uninsured share (Section 5.2, p. 30; Table 7 column 3, p < 0.1).
- Model fit: area under the ROC curve 0.766 to 0.833, adjusted R-squared 0.044 to 0.065 (Table 7, p. 29). The authors call an area of about 0.8 relatively high, against about 0.7 in studies that predict financial crises, and add that much stays unexplained: some weak banks were not run on and some stronger ones were (Section 5.4, p. 33).
- Retail depositors: the authors find that run days look much like other days in the retail FedACH system and conclude that retail depositors did not contribute in any meaningful way (pp. 2, 11-12). This is a proxy, not a count of retail customers. FedACH is one of two ACH systems and carries about 60% of ACH value (p. 7, footnote 4). The authors also report a moderate dip at the first percentile of net ACH flows in the week of 13 March, which they say could reflect some retail withdrawals started on the run days (p. 12). The May 2024 text added that slower retail runs might have followed without the deposit guarantee announced on Sunday 12 March (May 2024, p. 1); that sentence was not found in the June 2026 text. Signature Bank's outflow is cited from a New York state report as 1,600 withdrawals totalling USD 18.6 billion, which the authors read as large institutional depositors (p. 17).
- The revision keeps three points that the September 2024 abstract left out: stock-price falls are a poor proxy for runs (p. 8), run banks did not change their securities holdings during the run (p. 36), and several groups of weak banks were not run on (Appendix E, pp. 71-75; 9 of the 22 run banks were in the worst tenth on none of the four weakness measures, p. 71).

From the Staff Report 1104 abstract (May 2024):
- Twenty-two banks suffered a run. That is far more than the two that failed, and fewer than the number with large stock price falls.
- Large institutional depositors, not masses of small retail customers, drove the runs. The abstract gives no count or share of small depositors who stayed put, so none is claimed here.
- Run banks had weak fundamentals, but many banks with similarly weak fundamentals were not run on.
- Run banks were disproportionately publicly traded, which the authors read as evidence of coordination on a public signal.
- Surviving banks first borrowed new money and then paid more for deposits. They did not get through by selling their liquid securities.
- The revised abstract (Richmond Fed WP 24-10) restates the results. It calls the 22 runs ten times the two failures. It says a fairly small number of large depositors drove them, shifting funds into the biggest banks or out of banks altogether. It reads run banks' traits as showing both fundamental and non-fundamental drivers: solvency, liquidity, how concentrated deposits were, and coordination on public signals. Survivors covered the outflow with loans from the Federal Home Loan Banks and the Fed's discount window. Over the medium term they swapped the uninsured deposits they had lost for insured ones, paying higher rates.
- The September 2024 abstract does not repeat three points of the first: the comparison with stock-price falls, the remark that many similarly weak banks were not run on, and the "not by selling securities" wording. The June 2026 full text still contains all three (see above), so they were left out of that abstract, not dropped from the paper.
- Dollar sizes of outflows bank by bank: not reported in the June 2026 text, apart from the Signature figure above (searched: every amount stated in billions in the PDF text, 2026-12-19).

## Replication and critique
- No retraction for either version (searched: OpenAlex `is_retracted` field and Crossref update relations for both DOIs, 2026-12-14). A September 2024 revision and a June 2026 revision exist (see Method). No journal version was found (searched: OpenAlex works by the second author since June 2024 and OpenAlex title search, 2026-12-14); the June 2026 PDF names no journal.
- How well the model predicts is a matter of reading. Adjusted R-squared is below 0.07 for the run dummy, which is low. The authors stress the area under the ROC curve of about 0.8, which they call relatively high (Section 5.4, p. 33), and read the unexplained part as consistent with a global-game model in which observables are noisy proxies (Section 5, p. 26). With 22 run banks among 624, the run-dummy regressions rest on few events, and an area under the curve computed in-sample on so few events can flatter a model.
- No independent replication was found; the payments data are confidential, so outside checks are hard (searched: OpenAlex works citing the staff report, 70 records, titles scanned on 2026-12-19; 69 on 2026-12-14).
- It contests the popular account of a mass retail panic, on proxy evidence (FedACH flows and payment sizes), not on a count of depositors.
- It qualifies [[cookson-2026-social-media-bank-run]]: if a few large depositors moved the money, social media is at most a coordination signal among professionals.
- It agrees with [[jiang-2024-bank-fragility-2023]] that fundamentals set the risk, and adds that they pick the victims only in part.

## What it changes in the map
A modern bank run is a small-number coordination event among large, connected depositors watching the same public signals.

## Cards that depend on it
None yet. Intended for the Silicon Valley Bank run 2023 case autopsy.
