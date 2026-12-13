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
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-13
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
- Even the best models misclassified not-false articles as false close to 30% of the time (section 6; Table 2). Accuracy fell when the share of false articles in the test set was changed (section 5.3).
- High political knowledge was the trait that most improved crowds (abstract; section 6).

## Replication and critique
No retraction (OpenAlex flag false). The journal text records a correction: Table 2 values and two sentences were updated after the 28 October 2021 publication to fix calculations (footnotes 31 and 36, and the note under Table 2). The figures above are the corrected ones. Among 79 citing works in OpenAlex, none has a title marking it as a comment, reply or replication (searched 2026-12-13).

Context. Allen and colleagues 2021, cited in the paper, found crowds did better on older articles flagged by Facebook; the authors attribute part of the gap to their fresh, popularity-based sample and to rating full articles rather than headlines (section 2). Limits: the fact-checkers did a quick rating, not a full fact-check, and agreed with each other only about 73% of the time on these articles, so the reference truth is noisy; the authors say this likely understates professional accuracy. Only articles from low-quality sources are analysed, not a mixed news diet. Respondents were paid survey takers, not motivated platform users.

Independence: same NYU team, same article pipeline and same collection periods as [[aslett-2023-online-search-misinformation]]; Godel, Aslett, Sanderson, Nagler, Persily and Tucker are authors on both. Count the two as one source, independence_group nyu-csmap-fresh-news.

## What it changes in the map
It is a direct measurement of how well lay people judge fresh, popular, unchecked news. The answer: poorly, and aggregation helps little. It also shows that experts disagree on fresh items about a quarter of the time. It does not compare fresh with older, already fact-checked items in the same people, so it does not test the ratio of fresh to old discernment. It is evidence on the limits of [[wisdom-of-crowds]] for adversarial, fast-moving claims.

## Cards that depend on it
[[wisdom-of-crowds]], [[misinformation-spread]], [[debunking]].
