---
id: oconnell-2021-pandemic-panic-buying-uk
type: source-note
title: "Preparing for a pandemic: spending dynamics and panic buying during the COVID-19 first wave"
authors: ["O'Connell, Martin", "de Paula, Áureo", "Smith, Kate"]
year: 2021
venue: "Fiscal Studies, 42(2), 249-264"
doi_or_url: 10.1111/1475-5890.12271
verified: true
verified_via: https://api.crossref.org/works/10.1111/1475-5890.12271
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record re-opened 2026-12-13 at Crossref (Fiscal Studies 42(2), 249-264, three authors) and OpenAlex abstract: UK scanner data, storable-goods spike in the days before lockdown, all groups up with the largest spike for wealthier households, extra demand mainly from more households buying, small rise per trip, unit limits unlikely to prevent stock-outs. All match."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "United Kingdom household scanner data on fast-moving consumer goods during the first"
    - before: "- Most of the extra demand came from more households than usual"
      after: "- Most of the extra demand came because more households than usual"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  answers: "work/gate5/sweep-r6-g2.md, finding 1.1 (note written from the abstract; full text unread)"
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8209877&retmode=xml (HTTP 200, 100,124 bytes): full text, PMC8209877; sections 1 to 6, figure captions and footnotes 1 to 18 read."
  changes:
    - "Method: Kantar panel, 17,093 households, Great Britain, the panel dates, 138 categories; the sentence that the full text was not read is removed."
    - "Key findings rewritten from the full text with a locator on every figure: 14 March peak for staples (over 80%) and household supplies (nearly 75%), end-of-February onset, return to normal at lockdown, 30 of 138 categories above 25%, 70% of the rise from purchase frequency, 54% against 33% by socio-economic group, purchase limits on 18 and 19 March, the policy dates the paper marks."
    - "Absence of the 16 March guidance, of a regional split and of announcement or media variables recorded with the searched terms."
    - "Replication and critique: the sentence that the timing agrees with the search index replaced by the dates of both; the under-recording limit given its locator."
    - "What it changes in the map: one paragraph on the dated peak."
  not_confirmed:
    - "Online appendix not opened: Fig. A.2 (total grocery spending), Table A.4 (the 76% and 90% decomposition figures are quoted from the main text, which cites that table) and Fig. A.4."
  sweep_figures: "All figures the sweep gives for this paper were found at the stated sections."
  wording_check: "No run of 7 or more tokens shared with the full text or its abstract (script check on the body and on this block)."
review_r6sign:
  date: 2026-12-20
  verdict: pass
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8209877&retmode=xml (HTTP 200, 100,124 bytes)"
    - "https://api.crossref.org/works/10.1111/1475-5890.12271 (HTTP 200): Fiscal Studies 42(2) 249-264, three authors, June 2021"
    - "https://api.openalex.org/works/doi:10.1111/1475-5890.12271 (HTTP 200): not retracted"
  checked:
    - "Every Key-findings number read at its section, figure caption or footnote in the PMC full text: 17,093 households, 1 January 2019 to 9 August 2020, Great Britain; 138 categories, 30 above 25% carrying 70% and 53% of the extra spending; 70% of the rise from more households buying, 27 of 30 categories, 5 to 15% more per purchase; 76% and 90% as the text cites Table A.4; 14 March peak over 80% (staples) and nearly 75% (household supplies), rise from end of February; total grocery peak two weeks before lockdown (Fig. A.2 as cited); AB 54% against E 33%, and 31 against 18, 27 against 18; Sainsbury 18 March and Tesco 19 March (footnote 17); two-unit cap 44 to 34 and 66 to 55, stated as an upper bound; policy dates 30 January, 23 February, 9 March, 3 March, 23 March, 11 May; footnotes 2, 9 and 13."
    - "Absence statement re-run on the full text: no 16 March, no guidance, no social distancing; announc occurs once, in the Fig. 1 caption. Holds."
    - "Own words: no 7-word run shared with the abstract or the full text outside the title and a quoted before-string in librarian_wording_r6. evidence_type primary-study, access open, no independence_group: right."
    - "Online appendix (Tables A.1 to A.4, Figs A.1 to A.4) not opened; the note marks figures taken from the text that cites it."
---
## Thesis
The UK pre-lockdown buying spike came mostly from many more households buying storable goods, not from a few households buying huge amounts. Per-transaction limits therefore do little to prevent empty shelves.

## Method
United Kingdom household scanner data on fast-moving consumer goods during the first COVID-19 wave. The source is the Kantar FMCG Purchase Panel, whose members scan every barcoded item they bring home, whether bought in a shop or online (section 2, Data set). The authors use 17,093 households that form a balanced panel. They live in Great Britain, so Northern Ireland is not covered, and they are observed from 1 January 2019 until 9 August 2020 (same subsection). Each 2020 period is set against the same period of 2019. The authors follow daily spending on four product groups (staples, household supplies, discretionary calories, perishables), then quantities in 138 product categories over the four weeks ending 22 March, and split the results by socio-economic group (sections 3 and 4). The work is descriptive: no model, no policy variable.

Full text read on 2026-12-19 at PMC8209877 (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8209877&retmode=xml): sections 1 to 6, all figure captions and footnotes 1 to 18. The online appendix (Tables A.1 to A.4, Figs A.1 to A.4) was not opened, so figures the text attributes to it are marked. The abstract is also in the Crossref record and in OpenAlex (https://api.openalex.org/works/doi:10.1111/1475-5890.12271).

## Key findings
The abstract gives no percentages. Every figure below was read in the full text at the place named.
- Peak date and size, staples (section 1; section 3, text on Fig. 1 panel a). Daily spending on staples (canned goods, rice, pasta, grains) matched 2019 until the end of February 2020. It then climbed steeply and peaked on 14 March 2020 at more than 80% above the same day of 2019.
- Peak date and size, household supplies (section 1; section 3, panel b). Non-food supplies (toiletries, soap, cleaning products) took the same path and peaked on 14 March at nearly 75% above 2019.
- Onset and end (sections 1 and 3). The authors place the surge in the four weeks before the lockdown of 23 March. When lockdown began, spending on staples had dropped back close to normal and spending on household supplies was level with 2019.
- Total grocery spending in the panel peaked two weeks before lockdown started (section 2, Data set, which points to appendix Fig. A.2, not opened).
- Discretionary calories and perishables moved differently: for both, the March bump was smaller than the rise during lockdown (section 3).
- Breadth across products (section 1; section 4, first subsection). Of 138 categories, 30 rose by more than 25% in quantity over the four weeks ending 22 March against the same weeks of 2019. All 30 are staples or household supplies. Soap more than doubled; ambient soup rose 75%, cold treatments 64%, rice and noodles 54%, dried pasta 49%. The 30 categories account for 70% of the extra spending on household supplies and 53% of that on staples.
- Purchase frequency, not basket size (section 4, subsection on the two margins). Across the 30 categories, on average 70% of the rise came from the category being bought on more household-days. In 27 of the 30, that margin supplied at least half. Quantity per purchase rose by roughly 5% to 15% in most categories.
- Inside the frequency rise (same section, citing appendix Table A.4, not opened): on average 76% came from more distinct households buying the category at all, and 90% from a higher chance of buying it on a shop visit, not from more visits.
- Whole distribution moved (section 3, Fig. 2). Household spending on staples and on supplies shifted to the right across the board in the four weeks to 23 March. The authors read this as many households buying moderately more, not a few buying huge amounts.
- Socio-economic split (section 1; section 4, subsection on socio-economic groups). Across the 30 categories the top group (AB) bought 54% more and the bottom group (E) 33% more. Over the four weeks to 23 March, daily spending on staples ran 31% above the average for earlier in 2020 in AB households, against 18% in E households; for household supplies the figures are 27% and 18%. Almost all of the gap is on the frequency side.
- Retailer purchase limits came late (section 5; footnote 17). Supermarkets brought in per-transaction limits in the last few days before lockdown: Sainsbury's on 18 March and Tesco on 19 March 2020, the latter at three of any item. By then demand was already returning to normal. A two-unit cap held for all four weeks would have cut the average rise in the 30 categories from 44% to 34%, and in the eight categories that rose by more than half from 66% to 55%. The authors call this an upper bound, since it assumes nobody works around the cap (sections 1 and 5).
- Policy dates the paper marks (section 2, Timeline; Fig. 1 caption). First UK case, 30 January 2020. Lockdown in Lombardy, 23 February, extended to all of Italy on 9 March. The UK coronavirus action plan, 3 March. UK lockdown, 23 March. England's move to the next phase, 11 May. Fig. 1 draws lines at 3 March and 23 March only. Two footnotes add a minister's appeal of 21 March to shop responsibly and a newspaper report of 15 March (footnotes 2 and 13).
- The 16 March guidance on social contact is not mentioned, and no other official advice between 3 March and 23 March is named (searched the PMC full text for: 16 March, 12 March, 13 March, guidance, announc, social distanc, press conference, work from home, worked from home. The string announc occurs once, in the Fig. 1 caption on the action plan. The phrases about working from home all refer to the lockdown period.)
- No regional split of the timing, no announcement variable and no media-coverage variable appear in the paper (searched: region, regional, media, press. Region occurs as a panel recruitment target and for Lombardy; media and press occur only in passing references to news stories).

## Replication and critique
No retraction or correction in Crossref or OpenAlex (checked 2026-12-13). One country, one wave, national series only. The comparison is with the same days of 2019, not a causal design, so the paper dates the surge but does not test what set it off. The panel records less spending than the official household survey, partly because items without barcodes are under-recorded; the authors give the median weekly food spend in 2018 as four fifths of the survey figure (section 2, Data set; footnote 9).

Timing against other sources. [[keane-2021-consumer-panic-covid]] puts the peak of its search index for Europe and North America on 11 March and says the UK index peaked before domestic restrictions were announced. The purchase peak here, 14 March, is nine days before the lockdown of 23 March (this note's subtraction). Agrees with [[bentall-2021-pandemic-buying]] that higher income goes with more over-buying, from a separate survey.

## What it changes in the map
It corrects the hoarder image of panic buying. The crowd effect is a wide, small shift by many people, which is what a cascade or a common signal predicts.

It also dates the UK surge. Spending on storable goods peaked on 14 March 2020, after the action plan of 3 March and before the lockdown of 23 March. The paper marks no policy event between those dates and has no regional or announcement variable, so it cannot say which signal the peak followed.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[collective-fear]]`; frontier: `[[frontier-pandemic-collective-behaviour]]`, `[[hypothesis-stockpiling-follows-announcements]]`, `[[review]]`; other notes: `[[bentall-2021-pandemic-buying]]`, `[[keane-2021-consumer-panic-covid]]`, `[[rose-2023-walmart-lockdown-stringency]]`.

Panic buying. Precautionary demand. Rationing and purchase limits.
