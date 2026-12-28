---
id: godel-2021-crowdsourced-fact-checking
type: source-note
title: "Moderating with the Mob: Evaluating the Efficacy of Real-Time Crowdsourced Fact-Checking"
authors: ["Godel, William", "Sanderson, Zeve", "Aslett, Kevin", "Nagler, Jonathan", "Bonneau, Richard", "Persily, Nathaniel", "Tucker, Joshua"]
year: 2021
venue: "Journal of Online Trust and Safety, 1(1)"
doi_or_url: 10.54501/jots.v1i1.15
verified: true
verified_via: https://api.crossref.org/works/10.54501/jots.v1i1.15
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: nyu-csmap-fresh-news
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: minor
  date: 2026-12-13
  checks:
    - "Record re-fetched at Crossref (7 authors, Journal of Online Trust and Safety 1(1), 28 October 2021, CC BY-NC-SA 4.0) and OpenAlex (is_retracted false). Abstract matches: 135 stories, within 72 hours, 12,883 evaluations, high political knowledge helps."
    - "Full text re-opened (tsjournal.org PDF, header February 2022). Checked at location: 39 days, Feedly popularity, two periods and NewsGuard additions (3.1); about 90 Qualtrics respondents, six-person fact-checker panel, never fewer than four, mode five (3.2, footnote 11); seven-point scale; 57 false, 58 true, 4 could not determine, 16 no consensus, 57 versus 78 (3.1); 72.8% and 69.4% benchmarks (4.4), 92% for mainstream (footnote 23); 58% and 53.9% baselines (4.4, 5.3); 57.4% to 61.5% (5.1); 68% for both neural-network crowds and none reaching 69.4% (5.3, Table 2); about 30% misclassification (section 6, footnote 36); corrections to Table 2 and two passages (footnotes 31 and 36, Table 2 note)."
    - "Retraction and comment search: 79 citing works in OpenAlex screened by title; none is a comment, reply or replication."
    - "Close wording: no 7-word run shared with the abstract or the full text. Independence group with aslett-2023 confirmed: six shared authors and the same article pipeline."
  fixes:
    - "Robustness finding reworded to match section 5.3: error rates were stable across simulated false-article shares, but accuracy stayed below the baseline in each."
    - "Allen 2021 context narrowed: the paper lists three design differences (article age, Facebook-flagged sample, headlines) and does not attribute the gap to any one of them."
---
## Thesis
Crowds of ordinary people, asked to judge popular news articles within days of publication, could not match professional fact-checkers at spotting false stories. Machine-learning aggregation and crowds limited to politically knowledgeable people helped, but not enough.

## Method
Real-time pipeline. On each of 39 study days, a preregistered rule picked the most popular article of the past 24 hours from each of three streams of low-quality sources (left-leaning, right-leaning, no clear lean), using Feedly social-interaction counts. Periods: November 2019 to February 2020, and May to June 2020 (the second with extra COVID-19-related domains from NewsGuard). Each article went to about 90 Qualtrics respondents, quota-balanced on partisanship, gender, education and age, and to a panel of six professional fact-checkers from national outlets (at least four answered each day; five was typical). Everyone judged the article's central claim with three options (true; false or misleading; cannot tell) and on a 7-point scale. Truth was set by the fact-checkers' modal rating. In the first period crowd and fact-checkers rated in the same 24-hour window; in the second, respondents got articles 24 hours later so they could be shown the fact-checkers' verdict afterwards. All ratings fell within 72 hours of publication (section 3.2). Crowds of 1 to 25 people were bootstrapped and aggregated by simple majority or by machine learning (random forest, elastic net, neural network), with the train-test split made at the article level.

Sources opened on 2026-12-13. Record: Crossref (above): 7 authors, Journal of Online Trust and Safety 1(1), issued 28 October 2021, CC BY-NC-SA 4.0. The PDF header gives February 2022, which matches the correction notes in the text. Abstract: OpenAlex, https://api.openalex.org/works/doi:10.54501/jots.v1i1.15 (is_retracted false). Full text: https://tsjournal.org/index.php/jots/article/download/15/6.

## Key findings
- 135 articles from low-quality sources and 12,883 respondent evaluations (abstract; section 3.2).
- Fact-checker verdicts: 57 false, 58 true, 4 could not determine, 16 without consensus; the last three groups were coded as not-false, giving 57 false and 78 not-false (section 3.1). So a large share of popular articles from low-quality sites were rated true.
- Benchmark: one fact-checker matched the mode of the others 72.8% of the time on these articles (69.4% on the test set); the same figure for mainstream articles was 92% (section 4.4 and footnote 23). Guessing the majority class scored 58% overall and 53.9% on the test set.
- Simple majority rule: crowd agreement with the fact-checkers rose only from 57.4% with one person to 61.5% with 25, well below the 72.8% benchmark; ideologically balanced crowds did no better (section 5.1).
- Machine learning: the best model, a neural network on crowds of 25, reached 68% test accuracy; a neural network on 10 high-knowledge people also reached about 68%. None met the 69.4% test benchmark (section 5.3; Table 2).
- Even the best models misclassified not-false articles as false close to 30% of the time (section 6; Table 2). On simulated test sets with 2% to 90% false articles, error rates stayed stable but accuracy stayed below the majority-class baseline, so the models would transfer poorly to a news mix unlike the training set (section 5.3, footnote 32).
- High political knowledge was the trait that most improved crowds (abstract; section 6).

## Replication and critique
No retraction (OpenAlex flag false). The journal text records a correction: Table 2 values and two sentences were updated after the 28 October 2021 publication to fix calculations (footnotes 31 and 36, and the note under Table 2). The figures above are the corrected ones. Among 79 citing works in OpenAlex, none has a title marking it as a comment, reply or replication (searched 2026-12-13).

Context. Allen and colleagues 2021, cited in the paper, found more encouraging crowd performance on articles flagged by Facebook. The authors list three design differences: many of those articles were months or years old, they were chosen by Facebook's internal flags, and people rated headlines rather than full articles (section 2). The paper does not test which difference matters. Limits: the fact-checkers did a quick rating, not a full fact-check, and agreed with each other only about 73% of the time on these articles, so the reference truth is noisy; the authors say this likely understates professional accuracy. Only articles from low-quality sources are analysed, not a mixed news diet. Respondents were paid survey takers, not motivated platform users.

Independence: same NYU team, same article pipeline and same collection periods as [[aslett-2023-online-search-misinformation]]; Godel, Aslett, Sanderson, Nagler, Persily and Tucker are authors on both. Count the two as one source, independence_group nyu-csmap-fresh-news.

## What it changes in the map
It is a direct measurement of how well lay people judge fresh, popular, unchecked news. The answer: poorly, and aggregation helps little. It also shows that experts disagree on fresh items about a quarter of the time. It does not compare fresh with older, already fact-checked items in the same people, so it does not test the ratio of fresh to old discernment. It is evidence on the limits of [[wisdom-of-crowds]] for adversarial, fast-moving claims.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[epistemic-vigilance]]`, `[[wisdom-of-crowds]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-fresh-falsehood-discernment-gap]]`, `[[review]]`; other notes: `[[aslett-2023-online-search-misinformation]]`, `[[eady-2019-political-bubbles]]`.

[[wisdom-of-crowds]], [[misinformation-spread]], [[debunking]].
