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
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: minor
  date: 2026-12-13
  checks:
    - "Record re-fetched at Crossref (6 authors, Nature 625(7995) 548-556, online 20 December 2023, print 18 January 2024, CC BY 4.0, no update notice) and OpenAlex (is_retracted false). Year 2023 is correct."
    - "Full text re-opened at PMC10794132. Checked at location: OSF akemx and the analysis-plan statements for Studies 3, 4 and 5; five streams and the 24 to 48 hour window, Study 4 delay (Article-selection process); six fact-checkers and their timing (Determining the veracity of articles); Study 1: 3,006 respondents over 10 days, 0.057 (P = 0.037, n = 2,275), 19%, 0.16 on the seven-point scale not significant; Study 4: 386 respondents, 0.067 (P = 0.0452, n = 772), 20%; Extended Data Fig. 8 caption; Study 5: 1,677 MTurk respondents, 17 false articles, 38% versus 15%, P = 0.0035 and P = 0.926; true news 0.072 (P = 0.0001); 73% and 91% trace coverage; no blinding and no sample-size planning (Methods)."
    - "Robertson and colleagues 2025 re-opened at the arXiv API (2502.17542): banners on about 1% of queries. Context only, correctly not cited as a critique."
    - "Retraction and comment search: 197 citing works in OpenAlex screened by title, plus an OpenAlex title search; no Matters Arising, reply, reanalysis or failed replication."
    - "Close wording: the only 7-word run shared with the full text is a section heading used as a locator."
  fixes:
    - "Study 5 also had no preregistration (Study 5, Analysis plan); the note said only Studies 3 and 4. Corrected in Method and Limits."
    - "Fact-checker timing: in Studies 4 and 5 they rated 24 hours before respondents; the note said all ratings were in the same window. Corrected."
    - "Wrong date range: the note said late 2019 to mid 2020; the text gives late 2019 (Study 1) to late 2021 (Study 5). Corrected."
    - "Added the robust-mode check from the same Methods section: direction held, but significance was lost in 2 of 4 studies on the categorical measure, and the effect was weaker where fact-checkers agreed most. This is the strongest qualifier in the paper and was missing."
    - "Noted that the Extended Data Fig. 8 preregistered model clusters errors by respondent only, which is why its P values are smaller."
librarian_fix_r6:
  date: 2026-12-19
  answers: gate 5 red-team round 6 request for Studies 2 and 3, the true-news counts and the availability statement
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10794132 (HTTP 200): full text, PMC10794132."
    - "https://api.crossref.org/works/10.1038/s41586-023-06883-y (HTTP 200): six authors, Nature 625(7995), 548-556, no update notice."
    - "https://api.openalex.org/works/doi:10.1038/s41586-023-06883-y (HTTP 200): not retracted."
    - "https://api.github.com/repos/SMAPPNYU/Do_Your_Own_Research (HTTP 403 from the session proxy): repository not opened."
  changes:
    - "Method: Study 2 first rating precedes the request to search; Study 3 used the same materials with different respondents, 16 March to 28 April 2020, 3 to 5 months after publication by the Methods and 3 to 6 by the Results; true articles are in every study."
    - "Method: the preregistration sentence narrowed. The registration is said to cover Studies 1 and 2, but for Study 2 no hypothesis was preregistered; the design was an exploratory question in the Study 1 registered report."
    - "Key findings: Study 2 and Study 3 effects on false and on true news; evaluation counts of true and false news for all five studies; the Fig. 4a caption discrepancy (5,098 against 5,908), confirmed by the Fig. 4b sum; headcount and day-count mismatches between Methods and Results."
    - "Data and code availability statement added to the sources paragraph."
    - "What it changes in the map: a paragraph stating that the paper reports no discernment score, no formal Study 2 against Study 3 test and no contrast by respondent age, with the searched list."
  not_confirmed:
    - "The GitHub repository named in the Data availability statement (proxy refused the request)."
    - "Supplementary Information, including Supplementary Tables 6 to 12 (the Study 2 and 3 articles) and 96 and 97 (respondent summaries), not opened; the number of true articles per study is therefore not recorded, only the number of evaluations."
    - "Why the Methods and Results headcounts for Studies 2 and 3 differ."
  wording_check: "No run of 7 or more tokens shared with the full text or the abstract in the added text (script check, body and this block)."
review_r6_fix:
  date: 2026-12-19
  reviewer: skeptic
  verdict: minor
  answers: "librarian_fix_r6"
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10794132 (HTTP 200): full text, PMC10794132, read whole, with the Extended Data captions."
    - "https://api.crossref.org/works/10.1038/s41586-023-06883-y and https://api.openalex.org/works/doi:10.1038/s41586-023-06883-y (both HTTP 200): six authors, Nature 625(7995), 548-556, online 20 December 2023, CC BY 4.0, no update-to, not retracted."
    - "https://export.arxiv.org/api/query?id_list=2502.17542 (HTTP 200): Robertson and colleagues, banners on about 1% of queries."
    - "OpenAlex cites filter for W4389991891 (HTTP 200): 207 works, titles screened."
  checked:
    - "Every body statement at its stated place. Evaluation counts (Results, true-news section): Study 1 6,269 and 2,275; Study 2 6,046 and 2,020; Study 3 5,908 and 1,964; Study 4 1,420 and 772; Study 5 3,141 and 1,485. All match."
    - "Caption discrepancy confirmed: the Results text prints 5,908 and the Fig. 4a caption prints 5,098; the Fig. 4b split, 2,490 and 3,418, sums to 5,908. The Extended Data Fig. 6 caption repeats 5,098."
    - "Study 2: first rating precedes the request to search (Methods, Study 2 and Procedure); no hypothesis preregistered, posed as an exploratory question in the Study 1 registered report; 4,252 recruited over 33 days, 1,010 rated a false article; 0.071, 22%, 0.24, 17.6% and 5.8%. Study 3: 16 March to 28 April 2020; 3 to 5 months in the Methods, 3 to 6 in the Results; 4,042, 982, 0.066, 18%, 0.23. Internal mismatches as recorded: 1,054 and 1,011 respondents and 33 articles in the Methods against 1,010 and 982 in the Results; 29 days against 33. True-news effects: 0.0212 (P = 0.083), 0.047 (P = 0.0001), 0.081, minus 0.024, 0.115, P = 0.84, with their n. All match."
    - "Data availability statement: GitHub repository, OSF akemx for Studies 1 and 2, source data with the paper, other data on request. Matches. The repository itself was not opened here."
    - "Absence statement re-run on the full text with the listed terms: discern 1 hit (a reference title); older 0 (one false match inside the word holder in the licence text); younger 1; years old, age group and by age 0; months after 9, none a discernment contrast. Age as a word: 4 hits in the text (twice as a covariate, once among the predictors of exposure, once in the complier comparison) and 1 in a reference title. No discernment score and no formal Study 2 against Study 3 test is reported. The statement holds."
    - "Other statements re-checked: Study 1 (3,006; 10 days; 0.057; P = 0.037; 19%; 0.16); Study 4 (386; 0.067; P = 0.0452; 20%); Study 5 (1,677; 17 articles; 38% and 15%; P = 0.0035 and 0.926); Extended Data Fig. 8; the robust-mode check; no blinding; no sample-size planning; late 2019 to late 2021."
    - "Wording: no run of 7 tokens shared with the full text, the abstract or the Robertson abstract. No quote."
    - "Critique check: Crossref update-to empty; OpenAlex not retracted; 207 citing titles screened, no comment, Matters Arising, reply, correction or failed replication."
  fixes:
    - "What the paper does not report: the age sentence was a little wide. Age is also a demographic predictor in the Study 5 models of exposure to unreliable results and of headline queries (Results; Fig. 3). Narrowed to no contrast of belief or of the search effect by age, with that locator."
    - "Limits: the 73% tracking figure is from the Results; the Methods section on digital trace data prints 508 of 653 treated evaluations, 78%, and the Results count 608 treated evaluations. Both now stated, with the place of each."
    - "Key findings, control-group bullet: the note said the raw control rates are in the Supplementary Information and Source Data, which were not opened. Reworded so it no longer asserts the contents of unopened files."
  advisory:
    - "Further small mismatches inside the paper, not recorded in the body: Study 4 P = 0.0452 in the text and 0.0451 in the Fig. 1 caption; Fig. 2c caption P = 0.004 and 0.927 against 0.0035 and 0.926 in the text; Study 4 Cohen D printed as 0.14 and as 0.21."
  not_checked:
    - "Supplementary Information, Source Data and the GitHub repository."
---
## Thesis
Telling people to search online before judging a fresh false news story made them more likely to believe it. The effect came from people whose searches returned low-quality sources, which tend to dominate results for new, fringe claims.

## Method
Five experiments (plus a sixth on instruction wording) built on the same real-time article pipeline as [[godel-2021-crowdsourced-fact-checking]]. The OSF registration (akemx) is described as covering Studies 1 and 2 (Methods; Data availability). For Study 2 the Methods are narrower: no hypothesis was preregistered, and the re-rating design was posed as an exploratory question in the Study 1 registered report (Methods, Study 2). The hypothesis that search would also raise belief in true news was preregistered (Results, true-news section; Methods, Study 1). The text states that Studies 3 and 4 had no pre-analysis plan and Study 5 had no preregistration, and that all studies follow the methods of that preregistration (Methods). The article pipeline itself was preregistered. Each day, a preregistered rule picked the most popular articles from five streams (liberal and conservative mainstream, liberal and conservative low-quality, low-quality with no clear lean). Respondents saw articles within 24 to 48 hours of publication; in the COVID-19 study (Study 4) and Study 5 the window was up to 72 hours, because articles were held 24 hours for the fact-checkers' verdict (Methods, Article-selection process; Results). Truth was set by the modal rating of six professional fact-checkers from national outlets, who rated each article in the same 24-hour window as the survey takers, except that in Studies 4 and 5 their ratings came a day ahead of the respondents' (Methods, Determining the veracity of articles). Treatment: being asked to search online before rating. Studies 1 and 5 compared separate treatment and control groups; Studies 2 to 4 had people rate, search, then rate again. In Study 2 the first rating came before any request to search: people in the Study 1 control arm rated their third article as usual, and only then were told to look for evidence online and rate it again (Methods, Study 2 and its Procedure paragraph). The authors call this the harder test, because people are anchored to their first answer (Methods, Study 2). Study 3 repeated Study 2 with the same materials and procedure but different respondents, between 16 March and 28 April 2020, which the Methods put at 3 to 5 months after each article appeared (Methods, Study 3; Article-selection process). The Results section says between 3 and 6 months (Results, Measuring the online search effect).

True articles are in every study, not only false ones. The daily streams include mainstream outlets, each article was rated true, false or misleading, or undetermined, and the paper reports search effects on true items for Studies 1 to 5 (Results, true-news section; Fig. 4). Study 5 used a browser extension to record the top ten Google results each treated person saw, scored with NewsGuard ratings.

Sources opened on 2026-12-13. Record: Crossref (above): 6 authors, Nature 625(7995), 548-556, issued 20 December 2023, CC BY 4.0, no update notice. Abstract: OpenAlex, https://api.openalex.org/works/doi:10.1038/s41586-023-06883-y (is_retracted false). Full text: PMC10794132, read through https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10794132 (re-opened 2026-12-19 for Studies 2 and 3, Fig. 4 and the availability statement). Data and code: the Data availability statement says all data and custom scripts are on GitHub (SMAPPNYU/Do_Your_Own_Research), the Study 1 and 2 preregistrations are on OSF (akemx), source data accompany the paper, and other data can be requested from the corresponding author. The GitHub repository could not be opened from this environment (HTTP 403 from the session proxy, 2026-12-19), so its contents are not confirmed. Year correction: the brief gave 2024, which is the date of the print issue; Crossref and OpenAlex give 20 December 2023 as the publication date, so the note uses 2023.

## Key findings
- Study 1: 3,006 US respondents over 10 days. Being asked to search raised by 0.057 the chance that a false or misleading article was judged true (P = 0.037, n = 2,275 evaluations), which the authors describe as a 19% increase. On the 7-point scale the shift was 0.16 and not significant (Results, Measuring the online search effect).
- Study 2 (rate, then search, then rate again; articles within 48 hours of publication): 4,252 respondents were recruited over 33 days and 1,010 of them saw one false or misleading article. Search raised by 0.071 the chance that it was judged true (P < 0.0001, n = 2,020), which the authors describe as 22%; the shift on the 7-point scale was 0.24 (P = 0.0004). Of those who first rated the false article correctly, 17.6% switched to true after searching; of those who first rated it true, 5.8% switched to false or misleading (Results, Measuring the online search effect).
- Study 3 (same articles, months later, different people): 4,042 respondents over 1 month, 982 of whom rated one false or misleading article before and after search. Search raised the chance of a true rating by 0.066 (P = 0.0018, n = 1,964), described as 18%, and by 0.23 on the 7-point scale (P = 0.0038). The authors conclude that the passage of months did not cancel the effect (same section).
- Counts in Studies 2 and 3 do not fully agree inside the paper. The Methods give 33 false or misleading articles and 1,054 respondents for Study 2, and the same 33 articles and 1,011 respondents for Study 3, against 1,010 and 982 in the Results. The Methods say Study 2 ran over 29 days (18 November 2019 to 6 February 2020), the Results say 33 days. The text does not explain the gaps. Each n in the Results is twice the Results headcount (2,020 and 1,964), so it counts both ratings by each person (my arithmetic).
- Evaluations of true and of false or misleading news per study (Results, true-news section; Fig. 4a caption). Study 1: 6,269 true, 2,275 false. Study 2: 6,046 true, 2,020 false. Study 3: 5,908 true, 1,964 false. Study 4: 1,420 true, 772 false. Study 5: 3,141 true, 1,485 false.
- A caption discrepancy, confirmed: for Study 3 true news the Results text prints n = 5,908 and the Fig. 4a caption prints n = 5,098. The Fig. 4b caption splits Study 3 true news into 2,490 from low-quality sources and 3,418 from mainstream sources, which sum to 5,908. The caption figure 5,098 therefore looks like a transposed digit (my inference; no correction notice exists).
- True news in the two re-rating studies. Study 2: search raised correct ratings of true news by 0.0212, not significant (P = 0.083). Study 3: by 0.047 (P = 0.0001). Split by source in Study 2: plus 0.081 for true stories from low-quality outlets (P < 0.0001, n = 2,596) and minus 0.024 for mainstream ones (P = 0.069, n = 3,450). In Study 3: plus 0.115 for low-quality outlets (P < 0.0001, n = 2,490) and no effect for mainstream ones (P = 0.84, n = 3,418) (Results, true-news section; Fig. 4b).
- Study 4 (COVID-19, 386 respondents shown one false article each): search raised by 0.067 the chance it was judged true (P = 0.0452, n = 772), described as 20% (Results).
- Across Studies 1 to 4 the effect held in the preregistered model specification, which clusters errors by respondent only, all P < 0.0001 (Extended Data Fig. 8). Studies 3 and 4 use that specification without their own preregistration.
- Restricted to false articles with a robust fact-checker mode (the mode would not flip if one checker changed), the direction held but the categorical effect was no longer significant in 2 of 4 studies; the search effect was weaker for articles the fact-checkers agreed on most (Methods, Determining the veracity of articles, which points to Supplementary Table 74, not opened, and Extended Data Fig. 10).
- Study 5 (1,677 MTurk respondents, 17 false or misleading articles): searches about false articles were more likely to return unreliable news than searches about true ones; 38% versus 15% of people saw at least one unreliable link (Results, Fig. 2a).
- Using the article's headline or URL as the query greatly raised the chance of unreliable results (Results).
- Among people whose results were at least 10% unreliable sources, search raised belief in the false story (P = 0.0035); among people who saw only very reliable sources, it did not (P = 0.926) (Results, Fig. 2c).
- True news: search also raised correct belief in true articles in Study 1 by 0.072 (P = 0.0001), but split by source, the rise held for true stories from low-quality outlets and was inconsistent for mainstream outlets (abstract; Results, true-news section).
- Control-group rating levels: the main text gives treatment effects, not the control group's raw rate of believing fresh false articles. The Supplementary Information and Source Data, where such figures would be, were not opened.

## Replication and critique
No retraction (OpenAlex flag false; no Crossref update). Among 197 citing works in OpenAlex, none has a title marking it as a comment, matters-arising reply or failed replication (searched 2026-12-13). Related context, not a critique: Robertson and colleagues 2025 (arXiv 2502.17542, abstract read at the arXiv API) audited Google's data-void warning banners and found them on about 1% of queries.

Limits stated in the text: no pre-analysis plan or preregistration for Studies 3 to 5; researchers were not blinded to hypotheses; no sample size was set in advance; Study 5 tracking covered 73% of treated and 91% of control evaluations by the Results (the Methods, Digital trace data, print 508 of 653 treated evaluations, 78%, where the Results count 608 treated evaluations), a gap the authors trace to technical differences between extensions; analyses by search-result quality are post-treatment and not causal (Results; Methods). Further limits: the fact-checker panel did a quick rating, and [[godel-2021-crowdsourced-fact-checking]], from the same pipeline, found fact-checkers agreed with each other's mode only about 73% of the time on low-quality-source articles. The studies ran from late 2019 (Study 1) to late 2021 (Study 5), and the authors note that search results may have changed since (Methods, Article-selection process).

Independence: same NYU team, same article pipeline and overlapping collection dates as [[godel-2021-crowdsourced-fact-checking]]. Count the two as one source, independence_group nyu-csmap-fresh-news.

## What it changes in the map
It shows that the fresh-item protocol (articles judged within 48 to 72 hours, truth set by fact-checkers within the same days) has been run at scale, with a preregistered article pipeline. Study 3, which re-used the articles months later, is the closest thing here to a fresh-versus-old contrast, but it measures the search effect, not discernment, and in different people. It finds that a standard media-literacy tip can backfire for brand-new claims, because search results for them are thin and low quality. Like Godel, it does not compare fresh with older fact-checked items in the same readers.

What the paper does not report. It gives no discernment score (true ratings of true items minus true ratings of false items) and no formal test of the Study 2 against Study 3 difference; the two studies are reported side by side. It reports no contrast of belief or of the search effect by respondent age either: age is a control variable in the regressions, it is one of the demographic predictors in the Study 5 models of who met unreliable results and who searched with the headline (Results, section on individuals exposed to unreliable results; Fig. 3), and one Methods line says compliers in Study 5 were about two and a half years younger. (searched the PMC full text for: discern, age, older, younger, years old, age group, by age, months after. The string discern occurs once, in a reference title.) Because Studies 2 and 3 rated both true and false items, a fresh-against-months-old discernment contrast could in principle be computed from the posted data. That would be a new analysis, not a finding of this paper.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[epistemic-vigilance]]`, `[[misinformation-spread]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[hypothesis-fresh-falsehood-discernment-gap]]`, `[[review]]`; other notes: `[[eady-2019-political-bubbles]]`, `[[godel-2021-crowdsourced-fact-checking]]`.

[[misinformation-spread]], [[debunking]].
