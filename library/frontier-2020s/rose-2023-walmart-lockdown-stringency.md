---
id: rose-2023-walmart-lockdown-stringency
type: source-note
title: "How consumer behaviours changed in response to COVID-19 lockdown stringency measures: A case study of Walmart"
authors: ["Rose, Natalie", "Rowe, Francisco", "Dolega, Les"]
year: 2023
venue: "Applied Geography, 154, article 102948"
doi_or_url: 10.1016/j.apgeog.2023.102948
verified: true
verified_via: https://api.crossref.org/works/10.1016/j.apgeog.2023.102948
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
redteam_round5:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  checked:
    - "Gate 5 red-team round 5, part B (seed 20261221), from scratch. Crossref (verified_via): title, three authors, Applied Geography 154, 102948, May 2023, no update-to or updated-by; the updates filter returns 0 items. OpenAlex: online 2023-03-29, is_retracted false, all three authors at the University of Liverpool, no other version. Full text re-read at Europe PMC (PMC10050284, full-text XML)."
    - "Every Method and Key findings line checked at its section: data and window 1 January 2017 to 17 April 2020 (4.1); challenger, payroll and government cards, young and low-income skew (4.1, 7); OxCGRT bands 0, 1-25, 26-50, 51-75, 76-100 (3.2, Table 1); nested random-intercept models, spline, weekend, public holiday, ACS 2019, store density, weather anomalies (3.1-3.2, 4.2, Table 2); 319,788 observations and 230 state-by-stringency groups, state-level variances 48.02 against 6.05 in-store spend (Table 2, 5.2.2); in-store and online year-on-year patterns, Ohio and West Virginia, early online states (5.1); fewer larger trips, commute or stockpiling, CARES Act and stimulus (6.1); cases, deaths and threat left out for collinearity (6.1); no product data (6.2, 7); Fig. 3 and Fig. 4b slips (5.2.1, 6.1). All match. evidence_type primary-study is right."
    - "Critique search: OpenAlex cites:W4361286022 (17 works listed, all titles read): no comment, reply, correction or replication."
    - "Citing files checked: hypothesis-stockpiling-follows-announcements (What is already tested, Refutes), frontier-pandemic-collective-behaviour, frontier/review.md; all match the note."
  fixes:
    - "Thesis shared a 7-word run with the abstract (the stock phrase on the start of the pandemic); reworded. Remaining shared runs are the band labels, the tracker name and the data consortium name."
    - "Replication and critique: added that section 6.2 describes the national online stringency pattern (fall at moderate bands, uptick at the highest) differently from section 5.2, which Key findings follow. Completeness fix; no finding changed."
review:
  verdict: minor
  date: 2026-12-13
  notes:
    - "skeptic check (work run 2026-12-14 UTC): Crossref record, the Europe PMC abstract and the Europe PMC full-text XML (PMC10050284) opened. Matches the text: Facteus data via the SafeGraph consortium from challenger banks, payroll and government cards, zip-code aggregation, 1 January 2017 to 17 April 2020; sample skewed young and low income; OxCGRT bands; 319,788 observations and 230 state-by-stringency groups per model (Table 2); fewer, larger trips with commute loss or stockpiling as the two readings; CARES Act link; early online risers Idaho, West Virginia, Ohio, Vermont, New Hampshire; Ohio and West Virginia above 2019 in store. Shared 7-word runs are band labels, the tracker name and the data consortium name only. No retraction; 19 citing works, none a critique."
    - "Skeptic check 2026-12-13 (work run 2026-12-14 UTC). Crossref record and OpenAlex abstract re-opened (not retracted, open access, 19 citing works); full text re-read at Europe PMC (PMC10050284, full-text XML). Checked at their locations: Facteus data via SafeGraph, 1 January 2017 to 17 April 2020 (4.1); challenger-bank, payroll and government cards, skew to younger and lower-income (4.1, 7); OxCGRT stringency cut 0, 1-25, 26-50, 51-75, 76+ (3.2, Table 1); three-level nested random-intercept models, linear mixed for spend and negative binomial for counts, natural spline with one knot, ACS covariates, store density, weather anomalies (3.1-3.2, 4.2); 319,788 observations and 230 state-by-stringency groups (Table 2); cases, deaths and perceived threat left out for collinearity (6.1); small pre-announcement rise then fall in in-store transactions, in-store spend with a mid-March peak of similar size (5.1); online take-off in mid-March with the 13 March emergency and early states Idaho, West Virginia, Ohio, Vermont, New Hampshire (5.1); fewer larger trips with commuting or stockpiling as readings (6.1); CARES Act and stimulus (5.1, 6.1); the Fig. 3 and Fig. 4 b labelling slips confirmed. Wording is the note's own; no 7-word run shared with the abstract."
  fixes:
    - "Key findings, stringency models (national): 'Online transactions and spend fell at moderate bands and rose again at the highest' did not match section 5.2. The text reports a steep decline in online transactions across bands, and online spend declining with a level-4 estimate near zero and wide intervals. Reworded to match."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
In the first weeks of the COVID-19 pandemic, Walmart shoppers in the United States made fewer physical trips while keeping in-store spending about level, and moved to online buying across the whole country. How sales tracked lockdown strictness varied a great deal from state to state.

## Method
Record confirmed at Crossref (Applied Geography, volume 154, article 102948, May 2023 issue; three authors, all at the University of Liverpool). Abstract read at OpenAlex (https://api.openalex.org/works/doi:10.1016/j.apgeog.2023.102948), which lists the paper as open access and not retracted. Full text read at Europe PMC (PMC10050284), released under Elsevier's COVID-19 resource-centre permission.

- **Data.** Daily counts of transactions and total spend at Walmart stores and Walmart.com, made by Facteus and shared through the SafeGraph COVID-19 Data Consortium, aggregated to the card holder's zip code (section 4.1). The window runs from 1 January 2017 to 17 April 2020 (section 4.1), so the 2020 part covers only the onset, not the whole year.
- **Who is in the data.** The cards come from online-only "challenger" banks, payroll cards and government benefit cards. The authors say the sample leans to younger and lower-income shoppers and does not represent all Walmart customers (sections 4.1 and 7).
- **Exposure.** The stringency index of the Oxford COVID-19 Government Response Tracker, by state, 0 to 100, cut into five equal bands: 0, 1-25, 26-50, 51-75, 76-100 (section 3.2, Table 1). This is a level of strictness, not the date of an announcement.
- **Model.** Three-level random-intercept models: county-days inside state-by-stringency groups inside states. A linear mixed model for spend and a negative binomial mixed model for transaction counts, one model each for in-store and online transactions and spend. Controls: day of year (natural spline), weekend, public holiday, county demographics from the 2019 American Community Survey, Walmart store density, and temperature and rain anomalies (sections 3.1-3.2, 4.2). Each model uses 319,788 observations and 230 state-by-stringency groups (Table 2).
- Cases, deaths and perceived threat were left out of the models because they moved with stringency early on (section 6.1).

## Key findings
- **Year-on-year, national (section 5.1, Fig. 1).** In-store transactions fell below the trend projected from 2017-2019. There was a small rise just before restrictions were announced, then a fairly sharp fall. In-store spend tracked earlier years closely, including a mid-March peak of about the usual size. Online transactions and spend both rose far above trend into April.
- **Year-on-year, by state (section 5.1, Fig. 2).** In-store patterns differed: some states ran below 2019, a few (Ohio, West Virginia) ran above, and some showed no difference. Online transactions took off in nearly every state in mid-March, around the 13 March 2020 national emergency declaration. A few states (Idaho, West Virginia, Ohio, Vermont, New Hampshire) rose earlier.
- **Stringency models, national (section 5.2, Figs. 4 and 6).** In-store transactions showed almost no change across stringency bands. In-store spend fell as bands got stricter. Online transactions fell steeply across the bands. Online spend also fell, except at the top band, where its estimate sat near the no-restriction level with a wide interval.
- **Stringency models, by state (section 5.2, Figs. 5 and 7).** Large spread between states. The biggest in-store shifts often came between the two lowest bands; the biggest online shifts at the top bands. Variance estimates were far larger at the state-by-stringency level than at the national stringency level (Table 2).
- **Interpretation offered (section 6.1).** The authors read the in-store pattern as fewer but larger trips. They give two possible reasons: lost commute and workday top-up shopping, or stockpiling. The data cannot tell these apart. They link the early-April rise in transactions to the CARES Act signing and stimulus payments.
- No product-level data, so the paper cannot say whether storable goods drove any change (sections 6.2 and 7).

## Replication and critique
No retraction, correction or update notice at Crossref (updates filter, checked 2026-12-13); OpenAlex and Europe PMC both mark it not retracted. Among the 19 citing works listed at OpenAlex, none is a critique or replication.

Limits, from the paper and from reading it:
- The card sample skews young and low income, so the results do not generalise to all shoppers.
- One retailer, and only to 17 April 2020.
- Stringency bands are ordinal levels. They mix how strict a rule was with how long it had been in place, and say nothing about the day a rule was announced.
- "Fewer, larger trips" is inferred from falling transactions with steady spend. It is not measured per basket, and the authors offer commuting loss as an alternative to stockpiling.
- Small labelling slips in the text: the stringency random effects are described as "Fig. 3" where the figure shown is Fig. 4, and the stimulus spending peak is placed in "Fig. 4 b" where it appears in Fig. 1. These do not change the findings.
- The text describes the national online stringency results two ways. Section 5.2 reports a steep decline in online transactions across the bands. Section 6.2 says online transactions and spend fell at moderate bands and then turned up at the highest, and reads the online rise as sparked by the strictest rules. Key findings above follow section 5.2, the results section; the figures were not read as data, so which wording fits them better is not settled here.
- Its in-store trip pattern differs from the household scanner result in [[oconnell-2021-pandemic-panic-buying-uk]], where extra UK demand came mostly from more households buying. Different country, sample and measure, so this is a contrast, not a contradiction.

## What it changes in the map
It is a large regional test of restrictions against purchases, using real transactions rather than surveys. It does not test announcement windows and has no media or peer term. For the stockpiling question it shows two things. First, in this lower-income sample, March 2020 in-store spend did not rise much above the usual seasonal peak. Second, the switch to online buying followed the national emergency declaration rather than each state's own timing.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-pandemic-collective-behaviour]]`, `[[hypothesis-stockpiling-follows-announcements]]`, `[[review]]`.

Earlier plan: Relevant to [[hypothesis-stockpiling-follows-announcements]] (What is already tested) and to cards on panic buying and policy-driven shifts in consumer behaviour.
