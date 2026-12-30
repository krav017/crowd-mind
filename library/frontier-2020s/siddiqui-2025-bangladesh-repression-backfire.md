---
id: siddiqui-2025-bangladesh-repression-backfire
type: source-note
title: "A Mixed-Methods Analysis of Repression and Mobilization in Bangladesh's July Revolution Using Machine Learning and Statistical Modeling"
authors: ["Siddiqui, Md. Saiful Bari", "Roy, Anupam Debashis"]
year: 2025
venue: "arXiv preprint (stat.AP), version 1, 5 October 2025; the authors state it was submitted to Social Forces"
doi_or_url: https://arxiv.org/abs/2510.06264
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2510.06264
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
  verdict: pass
  date: 2026-12-14
  notes:
    - "Record re-opened at the arXiv API and full text at arxiv.org/pdf/2510.06264v1: ACLED 1 June to 5 August 2024, total_fatalities as the death count (Sec. III.A); 8 divisions, 488 observations (Tables II, III); pooled OLS 0.157; TWFE 0.2221 (robust SE 0.0489); pre-break -0.0720 (SE 0.1229); 16 July interaction 0.3278 (SE 0.1258, p 0.0095); 19 July 0.2169, p < 0.1; VAR lag 10; out-of-sample R-squared 0.65. All match."
    - "Critique search: arXiv and OpenAlex, 2026-12-14; no comment or replication. The note states its causal-language and break-date limits fairly. No 7-word run shared with the PDF or abstract."
---
## Thesis
In Bangladesh's July 2024 uprising, state killings fed later protest instead of stopping it. The authors argue this backfire was not present from the start. It switched on around 16 July 2024, after the first widely shared video of a student being killed, which they call a catalytic moral shock.

Record: the arXiv API entry (verified_via) gives title, two authors, posting date 5 October 2025, categories stat.AP, cs.CY, cs.LG, stat.ME and stat.ML, and the comment that it was submitted to Social Forces. Not peer reviewed. arXiv has no DOI for it and no retraction mechanism of the journal kind; no withdrawal notice appears on the record. Full text read in the arXiv PDF (https://arxiv.org/pdf/2510.06264v1). Locations below are the paper's section and table numbers.

## Method
- Data: ACLED events for Bangladesh, 1 June to 5 August 2024 (Section III.A). Mobilisation is a daily count of protest, riot and violent-demonstration events. Repression is measured mainly as a daily count of deaths from political violence; ACLED arrest and excessive-force categories are also used (Section III.A).
- Two data shapes: a national daily series, and a panel of the 8 administrative divisions by day (Section III.B). The panel models report 488 observations (Tables II and III).
- Models, in order: pooled OLS and negative binomial; a panel with division and day fixed effects with prior-day local deaths as the key predictor; the same panel with a break dummy interacted at 16 July or 19 July; a two-variable VAR on the national series with impulse responses; and an XGBoost predictive model (Sections III.C and III.D).
- Variables are square-root transformed in the panel models (Section III.C, equations 3 to 5).

## Key findings
- Pooled models disagree. OLS shows a positive link from prior-day local deaths to events; the negative binomial does not, and shows deaths elsewhere linked to fewer events (Section IV.A).
- Two-way fixed effects: prior-day local deaths have a positive coefficient, 0.2221 (robust SE 0.0489, p < 0.001); prior-day local events are not significant once day effects are in (Section IV.B, Table II).
- Break at 16 July: the pre-break effect of local deaths is near zero and not significant (-0.0720, SE 0.1229); the post-break interaction is 0.3278 (SE 0.1258, p about 0.01). With the break at 19 July, the peak day of deaths, the interaction is 0.2169 and only significant at p < 0.1 (Section IV.C, Table III). The authors read the earlier date's stronger result as the effect of the viral video, not of the death count.
- National VAR (lag length 10, first differences): a jump in deaths is followed by a significant rise in protest events the next day, with a possible dip around day 3 (Section IV.D, Figure 2).
- The predictive model ranks ACLED's excessive-force category as the strongest predictor of national escalation; the abstract gives out-of-sample R-squared 0.65.

## Replication and critique
No replication or published comment was found (OpenAlex and arXiv searched 2026-12-13). Limits a reader should weigh:
- Only 8 divisions, about 61 days each. Division-level counts are coarse for a claim about local backfire.
- The repression measure counts all deaths from political violence in ACLED, not only those caused by security forces.
- The paper uses causal language ("clear causal evidence") for a fixed-effects panel with a one-day lag. Reverse timing within a day and common shocks inside a division are not ruled out.
- The break date was chosen from the authors' own reading of events, then tested; two dates were tried and the result depends on which.
- Internet shutdowns and curfews changed how events were reported, which may bias ACLED counts in exactly the weeks that matter.
- It agrees with a backlash reading in other settings ([[castro-2022-deterrence-or-defiance]]) and runs against cross-national evidence that arrests delay later protest ([[onursal-2026-arrests-delay-protest]]). [[steinert-threlkeld-2021-state-protester-violence]] predicts the sign should flip at high severity; here the most lethal phase still shows backfire, which, if it holds, cuts against that n-shape in this case.

## What it changes in the map
It is the closest within-wave, local, short-lag test found of the idea that force at protests raises protest soon after. It adds a timing condition: backfire may need a public, vivid moral shock before it appears. It is one preprint, one country, one authoritarian setting.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[elaborated-social-identity-model]]`, `[[policing-legitimacy]]`, `[[riot-escalation]]`; claims: `[[indiscriminate-policing-escalates-crowd-conflict]]`; frontier: `[[frontier-crowd-safety-and-dynamics]]`, `[[frontier-movements-and-mobilization]]`, `[[hypothesis-police-force-next-week-turnout]]`, `[[review]]`; other notes: `[[steinert-threlkeld-2021-state-protester-violence]]`.

Related test for [[riot-escalation]], [[policing-legitimacy]] and [[elaborated-social-identity-model]]. Bears on the deterrence reading in [[political-opportunity]]. Cited as a related test in frontier/hypothesis-police-force-next-week-turnout.
