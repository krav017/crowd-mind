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
shares_authors_with: [cipriani-2005-herd-behavior-laboratory-market]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
critscan_fix:
  date: 2026-12-14
  found: "A revised version, Federal Reserve Bank of Richmond Working Paper 24-10 (doi 10.21144/wp24-10, September 2024), abstract read at https://api.openalex.org/works/doi:10.21144/wp24-10. Its abstract reframes the result: a small number of large depositors drove the runs, shifting money into the biggest banks or out of banks altogether; run banks show both fundamental and non-fundamental drivers (solvency, liquidity, deposit concentration, coordination on public signals); survivors bridged outflows with Federal Home Loan Bank and discount-window borrowing and later replaced uninsured with insured deposits at higher rates."
  changed: "Method names both versions. Key findings add the revised framing and mark which statements come from which abstract. Replication and critique notes the revision and narrows the absence claims with searched lists. Status lowered to draft for skeptic re-check."
  resolved: "2026-12-14, skeptic, verdict minor. Both versions re-opened at OpenAlex: Staff Report 1104 (W4398147229, report, 2024-05-01, three authors, 69 citing works) and Richmond Fed WP 24-10 (W4402742187, 2024-09-23, pages 1-46); Crossref for 10.21144/wp24-10 gives 23 September 2024. Same title and authors, so the second is a revision, as the note says. Every statement about the revised abstract matches it (22 runs, ten times the two failures, few but large depositors, flows toward the largest banks and flows leaving the system, fundamental and non-fundamental drivers, FHLB and discount-window borrowing, insured deposits at higher rates). The three points absent from the revised abstract are indeed absent. No later version or journal article found: OpenAlex title search and works by Eisenbach since June 2024 re-run; a 2026 NBER paper with a similar title is by other authors (Correia, Luck, Verner). Fixed in place: the first five findings now say they come from the Staff Report abstract; three runs of seven or more words shared with the two abstracts reworded; retraction line given a searched list."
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
librarian_fix_2026_12_19:
  date: 2026-12-19
  agent: librarian
  reason: "Second reading for the two-key rule. The skeptic's recheck of the case silicon-valley-bank-run-2023 used pages of this paper that the note did not record. All three PDFs were downloaded again and read at those pages: the June 2026 revision at the New York Fed (77 PDF pages; printed page = PDF page minus 2) and at the Richmond Fed (PDF pages 3 to 77 give the same extracted text), and the May 2024 text at EconStor (49 PDF pages; printed page = PDF page minus 3)."
  changes:
    - "Method: new paragraph on sample treatment (pp. 9, 11, 25, 27, 34) and on what the paper does and does not say about which banks are among the 22."
    - "Method: the 7.5% against 7.6% line corrected. The May 2024 text prints both on p. 23; the June 2026 text prints 7.6% only."
    - "Key findings: Table 6 p-values added, with the Table 7 result for tier-1 capital and cash; panel VAR p-values added (0.021 and 0.718)."
    - "Key findings: new bullets on the order of runs across banks (pp. 1, 11, 24-25), policy events (pp. 15, 24, 37), the share-price proxy (pp. 8, 13-15), securities holdings (pp. 35-36, 42-43), the social-media remark (pp. 3-4) and delayed and retail runs (pp. 11, 45)."
    - "The words 'poor proxy' are gone. The paper says the proxy has serious limits and also finds a significant relation on the first three run days."
    - "Cards that depend on it: the case is now linked."
  status_note: "Status set to draft and reviewer cleared for a skeptic re-check of the added lines."
review_2026_12_19b:
  verdict: minor
  date: 2026-12-19
  reviewer: skeptic
  scope: "Every statement that librarian_fix_2026_12_19 added or changed, checked at its stated page. Older text was covered by review_gate5_recheck on the same day and was re-read only for agreement with the additions."
  checks:
    - "Sources opened 2026-12-19: New York Fed PDF of the June 2026 revision (HTTP 200, 77 pages; printed page = PDF page minus 2); Richmond Fed WP 24-10R PDF (HTTP 200, 77 pages; text of PDF pages 3 to 77 identical to the New York Fed file after whitespace is collapsed); the May 2024 text at EconStor (HTTP 200, 49 pages; printed page = PDF page minus 3); Crossref for 10.59576/sr.1104 (report, May 2024, three authors, no update-to or relation); OpenAlex W4398147229 (verified_via; is_retracted false, 70 citing works)."
    - "Sample treatment: 663 banks and the 30-payment filter (p. 9; also p. 7); z-score below -5 on 9 to 14 March with two filters (p. 11); Silicon Valley Bank out from 10 March and Signature from 12 March, with the reason given (pp. 9, 11); Silvergate left out (pp. 9-10; footnote 30, p. 34); no customer identity (p. 7); 22 runs against two failures (pp. 1, 34); the Friday result with or without Signature (p. 25); Tables 1 and 5 use the 10 and 13 March run dummies (pp. 16-17, 24-25). All confirmed."
    - "Absence claims, searched with line breaks ignored: no list of the 22 run banks in the text, tables or appendix captions; no sentence that places Silicon Valley Bank among the 22 or the 624 (every mention of SVB and Silicon Valley read); no Deposit Insurance Fund or DIF; First Republic and First Citizens only as left-out observations; social media, Twitter and tweet only on pp. 3, 4 and 46. All hold."
    - "May 2024 against June 2026: the May text prints 7.5% and 7.6% (18 of 238) on its p. 23; the June text prints 7.6% only (pp. 3, 31). The May p. 1 sentence on slower retail runs is there and is not in the June text. Confirmed."
    - "Table 6 (p. 27): p-values 0.034, 0.005, 0.038, 0.001 and three printed as 0.000; 19 rows; footnote 26 on the Bonferroni factor of about 20 (pp. 26, 28). Table 7 (p. 29): cash -0.007 and -0.004, tier-1 -0.007, none starred. Table 8 (p. 32): return lags 0.058, 0.033, 0.014; Granger p 0.021 and 0.718; 13,870 observations; three left-out bank-days. Confirmed."
    - "Order of runs and policy events: 25% and 20% (p. 1); five banks on 10 March and 19 on 13 March (pp. 1, 11); afternoon share 28.21 pp higher, to about 90% (pp. 24-25, Table 5); no shift on 13 March (p. 25); closure shortly before 12 p.m. with footnote 22 (11:39 and 11:58 a.m.); 6:15 p.m. statement with footnote 23; 93% and footnote 32 (USD 153 billion and 12 billion, p. 37); all run banks (p. 3) against almost all (p. 37) for Home Loan Bank borrowing; footnotes 12 to 14 (p. 15). Confirmed."
    - "Share-price proxy (pp. 8, 13, 15): important limits, slope significant on the first three run days, 43.2 with p < 0.01, R-squared 23% to 42%, 9 of 30, 9 run banks without a 20% fall, link broken on 14 March, correlation only. Securities (pp. 35-36, 42-43, Table 9a): 308 banks, -0.919, 1.3%, average share about 19%, -0.292 and -0.187. Delayed runs (p. 11) and the closing remark on retail depositors (p. 45). Confirmed."
    - "Agreement inside the note: Thesis, Key findings and Replication and critique do not contradict the additions. evidence_type primary-study kept."
    - "Copying: script check for 7-word runs against the June 2026 and May 2024 texts; none in the body."
  fixes:
    - "Table 6 bullet: the list of gaps that clear the stricter marks left out the dummy for assets over USD 250 billion, which carries three circles. Added."
    - "Absence line on First Republic and First Citizens: p. 62 is a table note and names First Republic only. Page list split by bank; the null result for Deposit Insurance Fund and DIF stated."
  not_opened: "The September 2024 full text, as before."
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
librarian_twin_r7: {date: 2026-12-27, changed: "Key findings: the Table 5 figure for 13 March (4.67 points, not significant, p. 25) now stands beside the one for 10 March; deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Staff report PDF opened: Table 5, 4.67 with standard error 3.62, not significant; match. wording_check offline: 0 prose hits", verdict: pass}
librarian_twin_r8: {date: 2026-12-27, changed: "author rule of 2026-12-27 (DECISIONS.md): link set to the two Cipriani laboratory studies and stated in the text; author lists and author IDs opened today at OpenAlex"}
skeptic_twin_r8: {date: 2026-12-27, checked: "OpenAlex author lists opened for this note and the notes it is joined to: same first author, link right under the author rule; joined unit recomputed with the validator's functions, no solid grade touched, and no citing card or claim states a count that turns false. Dependents list checked. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
The March 2023 bank runs were wider than the two failures suggest and narrower than stock prices suggest. Large institutional depositors drove them.

## Method
An observational study that uses high-frequency interbank payments data (Fedwire, with a check on FedACH) to follow deposit flows bank by bank in March 2023. It is a central bank staff report, not a peer-reviewed article.

Versions. New York Fed Staff Report 1104 first appeared in May 2024 (doi 10.59576/sr.1104). A Richmond Fed Working Paper 24-10 followed in September 2024 (doi 10.21144/wp24-10). Both series now carry a revision dated June 2026.

What was read on 2026-12-14. The full PDF of the June 2026 revision, from two URLs:
- https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1104.pdf (cover: "May 2024; revised June 2026", 77 pages);
- https://www.richmondfed.org/-/media/RichmondFedOrg/publications/research/working_papers/2024/wp24-10.pdf (labelled WP 24-10R; its cover says it was revised in June 2026 in Staff Report 1104).
Apart from the cover and acknowledgements, the two texts are the same, with the same printed page numbers. Page numbers below are printed pages of this revision. Both files were downloaded again on 2026-12-19 for a second reading; the extracted text of PDF pages 3 to 77 is identical in the two. Crossref (https://api.crossref.org/works/10.59576/sr.1104) still gives May 2024 as the publication date and points to the same PDF URL, so the URL now serves the revision.

Earlier versions. The New York Fed and Richmond Fed URLs now serve the June 2026 file. The May 2024 text is still openly archived at EconStor (https://www.econstor.eu/bitstream/10419/300494/1/1889659010.pdf, handle 10419/300494, cover "May 2024; revised May 2024"; opened 2026-12-19; printed page = PDF page minus 3). The September 2024 full text was not opened (a Wayback Machine capture exists but could not be downloaded; SSRN returned 403), so nothing here says what that version's tables showed. Statements below marked "abstract" come from the two earlier abstracts on OpenAlex.

May 2024 against June 2026, for the results this note uses:
- Same: 624 banks, 22 run and 602 not; the sentence giving 1.7 to 2.1 pp against 3.5% (May 2024, p. 23); the run-bank and non-run-bank means for uninsured share, HTM losses, tier-1 ratio and cash; the statement that HTM losses do not significantly predict a run (May 2024, p. 23).
- Different: tables are renumbered (means were Table 4, the regression Table 5). The column 3 coefficient on the uninsured share was 0.021 in May 2024 and is 0.020 now, because column 3 uses different controls (property-loan shares then; the number of uninsured accounts and corporate deposits now). The publicly traded coefficients were 0.061, 0.058 and 0.058; adjusted R-squared was 0.044, 0.054 and 0.057. The May 2024 table has no row for the area under the ROC curve. On the chance of a run for a public bank, the May 2024 text prints two figures on the same page: 7.5% in the first lines of p. 23, and 7.6% (18 of 238) further down. The June 2026 text prints 7.6% only (pp. 3, 31). So this is an inconsistency inside the May 2024 text, not a change between versions.

Sample (Tables 6 and 7, pp. 27-29): 624 banks with payment z-scores on the run days of 9 to 14 March 2023, of which 22 were run banks and 602 were not.

Sample treatment (read 2026-12-19):
- The z-score sample is the 663 banks that send 30 or more Fedwire payments a day on average (p. 9). A run bank is one whose net-payment z-score falls below -5 on a day from 9 to 14 March, after filters for banks with earlier extreme scores (p. 11).
- Silicon Valley Bank is taken out of the data from Friday 10 March. Signature is taken out from its failure on 12 March, so its first missing business day is Monday 13 March. The stated reason is to keep payments made under FDIC control out of the results (pp. 9, 11). Table and figure notes repeat that failed banks leave at their failure date.
- Silvergate is left out of the sample entirely. It had announced a voluntary liquidation on 8 March (pp. 9-10; p. 34, footnote 30).
- The paper does not list or name its 22 run banks (searched: the full text for a list of run banks and for the names SVB, Silicon Valley, Signature and Silvergate, 2026-12-19).
- It sets the 22 runs against two failures in the same days (pp. 1, 34). The natural reading is that both failed banks are among the 22, but the paper does not say so in terms. It does say that its Friday result holds with or without Signature (p. 25), which places Signature among the five banks run on 10 March.
- It never states that Silicon Valley Bank is one of the 22 or one of the 624. The data hold that bank up to 9 March, so of the four run days it appears on 9 March only. The run-day tests of Tables 1 and 5 use banks run on 10 March and on 13 March (pp. 16-17, 24-25), days when Silicon Valley Bank is already out. Those tests therefore measure other banks' runs, not that bank's.
- The study has no information on the customer behind a payment (p. 7).

## Key findings
From the June 2026 revision, Section 5 and Tables 6 and 7 (pp. 26-29):
- Uninsured deposits predict a run. A one standard deviation rise in the uninsured share of deposits adds 1.7 to 2.1 percentage points to the chance of a run, depending on the specification; the base rate of runs is 3.5% (Section 5.1, p. 28; Table 7 columns 1 to 3, coefficients 0.017, 0.020, 0.020, each p < 0.05, p. 29). The text and the table do not quite agree: the largest coefficient in the current table is 0.020, so the range it supports is 1.7 to 2.0 pp. The 2.1 matches the May 2024 table. In Table 6, uninsured deposits are 49.0% of deposits at run banks and 39.4% at non-run banks (p. 27).
- Unrealized losses on securities held to maturity (HTM) do not. Run banks had higher unrealized HTM losses relative to tier-1 capital (0.099 against 0.053), but the gap is not significant (p = 0.278, Table 6, p. 27), and in Table 7 their coefficients (0.003 to 0.007) are not significant (p. 29). The authors state this in Section 5.1 (p. 28). Their interaction with uninsured deposits becomes significant only when the outcome is the lowest payment z-score (columns 4 to 6).
- Run banks had lower tier-1 capital ratios (8.9% against 10.0%) and less cash (3.7% against 6.6% of assets) (Table 6, p. 27). Both gaps are significant in the two-group comparison: p = 0.001 for tier-1 capital and p printed as 0.000 for cash. Neither measure is significant once the other traits are controlled for: in Table 7 the cash coefficients are -0.007 and -0.004 (columns 2 and 3) and the tier-1 coefficient is -0.007 (column 3), none marked significant (p. 29).
- Other Table 6 p-values (p. 27): uninsured share 0.034; number of uninsured accounts per dollar of deposits 0.005; corporate share of deposits 0.038; publicly traded 0.000 as printed. The table makes 19 comparisons, and footnote 26 says a Bonferroni correction would multiply each p-value by about 20 (pp. 26-28). The table marks the gaps that clear the stricter levels: cash, tier-1 capital, public listing and the dummy for assets over USD 250 billion (no run bank is that large) do; the uninsured-share gap (p = 0.034) carries only the ordinary 5% mark.
- Being publicly traded predicts a run in every column of Table 7 (run-dummy coefficients 0.052 to 0.062, p < 0.01, p. 29). 18 of the 22 run banks were public; the chance of a run was 7.6% for public banks and 1.0% for private ones (Section 5.3, p. 31).
- Order of signal and outflow: in a panel VAR on daily data from January to March 2023, lagged stock returns predict payment outflows (Granger p = 0.021 in Table 8; the text says p < 5%) and outflows do not predict returns (Granger p = 0.718) (Section 5.3, pp. 31-32, Table 8). The three lags of returns enter the z-score equation at 0.058, 0.033 and 0.014; no lag of the z-score is significant in the return equation. The authors read stock prices as the public signal depositors coordinated on. The test covers publicly traded banks only, uses daily data, drops failed banks at their failure date and leaves out three bank-days with special announcements (see policy events below); it has 13,870 observations.
- Uninsured deposits held in fewer accounts (more concentrated) also predict a run, after controlling for the uninsured share (Section 5.2, p. 30; Table 7 column 3, p < 0.1).
- Model fit: area under the ROC curve 0.766 to 0.833, adjusted R-squared 0.044 to 0.065 (Table 7, p. 29). The authors call an area of about 0.8 relatively high, against about 0.7 in studies that predict financial crises, and add that much stays unexplained: some weak banks were not run on and some stronger ones were (Section 5.4, p. 33).
- Retail depositors: the authors find that run days look much like other days in the retail FedACH system and conclude that retail depositors did not contribute in any meaningful way (pp. 2, 11-12). This is a proxy, not a count of retail customers. FedACH is one of two ACH systems and carries about 60% of ACH value (p. 7, footnote 4). The authors also report a moderate dip at the first percentile of net ACH flows in the week of 13 March, which they say could reflect some retail withdrawals started on the run days (p. 12). The May 2024 text added that slower retail runs might have followed at other banks without the deposit guarantee announced on Sunday 12 March (May 2024, p. 1); that sentence was not found in the June 2026 text. The same May 2024 page names the two failed banks, Silicon Valley Bank and Signature, when it compares them with the 22 runs. Signature Bank's outflow is cited from a New York state report as 1,600 withdrawals totalling USD 18.6 billion, which the authors read as large institutional depositors (p. 17).
- Order of runs across banks (read 2026-12-19). On Thursday 9 March Silicon Valley Bank lost a quarter of its deposits (25%), and Signature lost 20% the day after (p. 1). Five banks were run on Friday 10 March and 19 on Monday 13 March, some on both days (pp. 1, 11). On the Friday the outflows came late: for banks run that day, the afternoon share of payment value sent was 28 percentage points above normal, at about 90% (pp. 24-25, Table 5). The authors read that as a reaction to the closure news. On the Monday there was no such shift: Table 5 gives 4.67 points with a standard error of 3.62, not significant (p. 25, re-opened 2026-12-27). So they find no sign that Monday's withdrawals had been queued before the Sunday guarantee (p. 25).
- Policy events the paper records (read 2026-12-19):
  - Closure. The FDIC made Silicon Valley Bank's closure public on Friday 10 March shortly before 12 p.m. Eastern (p. 24; p. 1 rounds this to 12 p.m.). Footnote 22 adds that California's Department of Financial Protection and Innovation closed the bank and made the FDIC receiver, and that the news ran at 11:39 a.m. on Bloomberg and at 11:58 a.m. on Dow Jones.
  - Guarantee. On Sunday 12 March at 6:15 p.m. Eastern the Treasury, the Federal Reserve and the FDIC said deposit insurance would cover every depositor at Silicon Valley Bank and Signature (p. 24). Footnote 23 adds that the Federal Reserve announced the Bank Term Funding Program (BTFP) in a statement at the same time.
  - Emergency lending. The BTFP was open from 13 March, yet on Wednesday 15 March the discount window still accounted for 93% of what banks had drawn from the Federal Reserve as emergency credit (p. 37). Footnote 32 cites the Federal Reserve's H.4.1 release of 16 March: USD 153 billion of primary credit and USD 12 billion of BTFP loans on 15 March.
  - Home Loan Banks. The introduction says all run banks borrowed from the Federal Home Loan Banks and only some from the Federal Reserve (p. 3); Section 6.1 says almost all (pp. 37-39).
  - Later events appear only as observations left out of the returns regressions: First Republic on 16 March, when the FDIC announced USD 30 billion of deposits from 11 large banks; New York Community Bank on Monday 20 March, after the Sunday 19 March announcement that it would buy Signature's assets; and First Citizens on Monday 27 March, after the Sunday 26 March announcement that it would buy Silicon Valley Bank's assets (pp. 14-15, footnotes 12 to 14; Table 8 note, p. 32). There are three such bank-days, not two.
  - Not in the paper: the cost to the Deposit Insurance Fund and the later failure of First Republic (searched: full text of the June 2026 PDF for Deposit Insurance Fund, DIF, First Republic and First Citizens, 2026-12-19; with line breaks ignored, First Republic occurs only on pp. 14, 15 and 32 and in an appendix table note on p. 62, and First Citizens only on pp. 14, 15 and 32, each time as an observation left out; Deposit Insurance Fund and DIF do not occur).
- Share prices as a proxy for runs (Section 3.3, pp. 13-15; summary on p. 8; read 2026-12-19). The authors do not dismiss the proxy; they say it has serious limits. On ordinary days daily returns and payment z-scores are unrelated. On the first three run days the slope turns positive and significant; summed over the four run days the coefficient is 43.2 (p < 0.01). Even then returns explain under half of the variation in flows: R-squared runs from 23% to 42% (p. 15). Of 30 banks whose shares lost more than 20% from Thursday to Tuesday, 9 were run on, and 9 run banks had no fall that large (p. 15). Four run banks are not listed at all (p. 1). The link broke on 14 March, when prices recovered and outflows went on (p. 15). The authors say this regression shows correlation only (p. 13).
- Securities holdings, two horizons (read 2026-12-19). Short run: weekly balance sheets for 8 and 15 March exist for 308 of the sample banks, with failed banks left out; in them run banks show no material change in securities (pp. 35-36, Figure 6). Quarter end: on the full sample from regulatory filings, run banks' securities fell by about 0.9 percentage points of assets relative to other banks by 31 March (Table 9a, column 2: -0.919, p < 0.01; the text rounds to 1 point), a 1.3% drop in the holdings themselves. The authors call it economically small next to an average securities share of about 19% of assets, and suggest settlement lags or the different samples as reasons for the gap between the two results (pp. 42-43). The later quarters show no significant difference (-0.292 and -0.187).
- Social media (read 2026-12-19). The introduction suggests that a falling share price may be amplified by social-media commentary tied to a listed bank's ticker symbol, citing [[cookson-2026-social-media-bank-run]] (p. 3), and the literature review describes that study and the branch-density study [[benmelech-2023-branch-density-runs]] (p. 4). The paper has no social-media data and runs no test of the link (searched: full text for social media, Twitter and tweet with line breaks ignored, 2026-12-19; hits on pp. 3, 4 and in the references on p. 46 only).
- Delayed and retail runs (read 2026-12-19). By Tuesday 14 March the low percentiles of Fedwire z-scores were back to normal, which the authors take as no sign of sizeable runs arriving late (p. 11). The conclusion says the results do not fit a picture of informed retail depositors watching bank fundamentals, and leaves open whether a shock of any size would set off widespread retail runs (p. 45).
- The revision keeps three points that the September 2024 abstract left out: share-price falls identify run banks only loosely (pp. 8, 15), run banks did not materially change their securities holdings in the week of the run (p. 36), and several groups of weak banks were not run on (Appendix E, pp. 71-75; 9 of the 22 run banks were in the worst tenth on none of the four weakness measures, p. 71).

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
- Cipriani is also first author of two laboratory studies of herding, [[cipriani-2005-herd-behavior-laboratory-market]] and [[cipriani-2009-herding-professionals]]. Data and question differ, but the notes are linked and count as one independent unit.
- It contests the popular account of a mass retail panic, on proxy evidence (FedACH flows and payment sizes), not on a count of depositors.
- It qualifies [[cookson-2026-social-media-bank-run]]: if a few large depositors moved the money, social media is at most a coordination signal among professionals.
- It agrees with [[jiang-2024-bank-fragility-2023]] that fundamentals set the risk, and adds that they pick the victims only in part.

## What it changes in the map
A modern bank run is a small-number coordination event among large, connected depositors watching the same public signals.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[narrative-economics]]`; cases: `[[silicon-valley-bank-run-2023]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[hypothesis-run-chatter-follows-large-exits]]`, `[[review]]`; other notes: `[[cookson-2026-social-media-bank-run]]`, `[[federal-reserve-2023-svb-review]]`, `[[jiang-2024-bank-fragility-2023]]`, `[[kelly-2025-rushing-to-judgment]]`, `[[rose-2023-speed-size-bank-runs]]`.
