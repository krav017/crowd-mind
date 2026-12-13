---
id: aslett-2023-online-search-misinformation
type: source-note
title: "Online searches to evaluate misinformation can increase its perceived veracity"
authors: ["Aslett, Kevin", "Sanderson, Zeve", "Godel, William", "Persily, Nathaniel", "Nagler, Jonathan", "Tucker, Joshua A."]
year: 2023
venue: "Nature, 625(7995), 548-556"
doi_or_url: 10.1038/s41586-023-06883-y
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41586-023-06883-y
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: nyu-csmap-fresh-news
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-13
---
## Thesis
Telling people to search online before judging a fresh false news story made them more likely to believe it. The effect came from people whose searches returned low-quality sources, which tend to dominate results for new, fringe claims.

## Method
Five experiments (plus a sixth on instruction wording) built on the same real-time article pipeline as [[godel-2021-crowdsourced-fact-checking]]. Preregistration covers Studies 1 and 2 (OSF akemx); the text states that Studies 3 and 4 had no pre-analysis plan, and that all studies follow the methods of that preregistration (Methods). The article pipeline itself was preregistered. Each day, a preregistered rule picked the most popular articles from five streams (liberal and conservative mainstream, liberal and conservative low-quality, low-quality with no clear lean). Respondents saw articles within 24 to 48 hours of publication; in the COVID-19 study (Study 4) and Study 5 the window was up to 72 hours, because articles were held 24 hours for the fact-checkers' verdict (Methods, Article-selection process; Results). Truth was set by the modal rating of six professional fact-checkers from national outlets, who rated each article in the same 24-hour window as respondents (Methods, Determining the veracity of articles). Treatment: being asked to search online before rating. Studies 1 and 5 compared separate treatment and control groups; Studies 2 to 4 had people rate, search, then rate again. Study 3 repeated Study 2 with the same articles 3 to 5 months after publication (Methods, Study 3). Study 5 used a browser extension to record the top ten Google results each treated person saw, scored with NewsGuard ratings.

Sources opened on 2026-12-13. Record: Crossref (above): 6 authors, Nature 625(7995), 548-556, issued 20 December 2023, CC BY 4.0, no update notice. Abstract: OpenAlex, https://api.openalex.org/works/doi:10.1038/s41586-023-06883-y (is_retracted false). Full text: PMC10794132, read through https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10794132. Year correction: the brief gave 2024, which is the date of the print issue; Crossref and OpenAlex give 20 December 2023 as the publication date, so the note uses 2023.

## Key findings
- Study 1: 3,006 US respondents over 10 days. Being asked to search raised by 0.057 the chance that a false or misleading article was judged true (P = 0.037, n = 2,275 evaluations), which the authors describe as a 19% increase. On the 7-point scale the shift was 0.16 and not significant (Results, Measuring the online search effect).
- Study 4 (COVID-19, 386 respondents shown one false article each): search raised by 0.067 the chance it was judged true (P = 0.0452, n = 772), described as 20% (Results).
- Across Studies 1 to 4 the effect held in the preregistered model specification, all P < 0.0001 (Extended Data Fig. 8). Studies 3 and 4 use that specification without their own preregistration.
- Study 5 (1,677 MTurk respondents, 17 false or misleading articles): searches about false articles were more likely to return unreliable news than searches about true ones; 38% versus 15% of people saw at least one unreliable link (Results, Fig. 2a).
- Using the article's headline or URL as the query greatly raised the chance of unreliable results (Results).
- Among people whose results were at least 10% unreliable sources, search raised belief in the false story (P = 0.0035); among people who saw only very reliable sources, it did not (P = 0.926) (Results, Fig. 2c).
- True news: search also raised correct belief in true articles in Study 1 by 0.072 (P = 0.0001), but split by source, the rise held for true stories from low-quality outlets and was inconsistent for mainstream outlets (abstract; Results, Search effect on belief in true news).
- Control-group rating levels: the main text gives treatment effects, not the control group's raw rate of believing fresh false articles; those figures are in the Supplementary Information and Source Data, which were not opened.

## Replication and critique
No retraction (OpenAlex flag false; no Crossref update). Among 197 citing works in OpenAlex, none has a title marking it as a comment, matters-arising reply or failed replication (searched 2026-12-13). Related context, not a critique: Robertson and colleagues 2025 (arXiv 2502.17542, abstract read at the arXiv API) audited Google's data-void warning banners and found them on about 1% of queries.

Limits stated in the text: no pre-analysis plan for Studies 3 and 4; researchers were not blinded to hypotheses; no sample size was set in advance; Study 5 tracking covered 73% of treated and 91% of control evaluations, a gap the authors trace to technical differences between extensions; analyses by search-result quality are post-treatment and not causal (Results; Methods). Further limits: the fact-checker panel did a quick rating, and [[godel-2021-crowdsourced-fact-checking]], from the same pipeline, found fact-checkers agreed with each other's mode only about 73% of the time on low-quality-source articles. Data come from late 2019 to mid 2020 Google results, which may have changed since.

Independence: same NYU team, same article pipeline and overlapping collection dates as [[godel-2021-crowdsourced-fact-checking]]. Count the two as one source, independence_group nyu-csmap-fresh-news.

## What it changes in the map
It shows that the fresh-item protocol (articles judged within 48 to 72 hours, truth set by fact-checkers at the same time) has been run at scale, with a preregistered article pipeline. Study 3, which re-used the articles months later, is the closest thing here to a fresh-versus-old contrast, but it measures the search effect, not discernment, and in different people. It finds that a standard media-literacy tip can backfire for brand-new claims, because search results for them are thin and low quality. Like Godel, it does not compare fresh with older fact-checked items in the same readers.

## Cards that depend on it
[[misinformation-spread]], [[debunking]].
