# Twins triage, part TW2 (skeptic, read-only)

- Date: 2026-12-20
- Input: `work/twins-report.md` and `work/twins-report.json` (sweep of 2026-12-20).
- Scope: conflict tiers 4 and 5 (87 + 48 pairs). 135 hits, all read.
- Nothing in the knowledge base was edited. This file is the only file written.
- Hit ids: `C4-n` and `C5-n` number the pairs of each tier in order of source slug, then file and line of side `a`.

## Result in one paragraph

No drift, no wrong attachment and no untraceable figure in these tiers. In all 135 pairs the two figures are two different facts from one source (two experiments, two arms, two tables, two places, two versions of a paper), and each copy ties its figure to the thing the source note ties it to. One hit carries a date that is right on the cited page and missing from the source note (note-gap, librarian). One sentence states its two effect sizes in an order that invites a misreading (wording note, theorist, optional). Nothing failed to open.

## Counts by verdict and tier

| class | tier | hits | ok | drift | wrong-attachment | untraceable | note-gap |
|---|---|---|---|---|---|---|---|
| conflict | 4 | 87 | 86 | 0 | 0 | 0 | 1 |
| conflict | 5 | 48 | 48 | 0 | 0 | 0 | 0 |
| total | | 135 | 134 | 0 | 0 | 0 | 1 |

Why the 134 `ok` hits are not conflicts:

| reason | tier 4 | tier 5 | hits |
|---|---|---|---|
| two measures, arms, groups, places or tables in one source (individual against group error; Oregon against Portland; main against preregistered outcome; Table 2 against Table 19) | 48 | 28 | 76 |
| a count of one thing against a count of another (a question set against its subset; studies against effect sizes; accounts against posts) | 13 | 15 | 28 |
| two experiments, studies, survey waves or reports (Study 1 against Study 4; Experiment 1 against 2; a paper against its named follow-up) | 18 | 0 | 18 |
| the second figure belongs to another note that the same sentence links (the tool tied it to the wrong slug) | 3 | 5 | 8 |
| two versions of one paper, and the citing file uses the version the note says it uses | 3 | 0 | 3 |
| section numbers of a supplement read as measures | 1 | 0 | 1 |
| total | 86 | 48 | 134 |

Each hit is counted once, under the reason that best fits it; the tally was made hit by hit from the group tables below.

## How each copy was checked

For every statement outside the source note, the flagged figure was found in the note's body and read with its label (which study, arm, table, place, date). A statement passed only when the label in the citing file matched the label in the note. Where the note did not carry the label, the page was opened (two pages, listed below). Review-block lines in the notes were used only to find a figure, never as the label.

## Fixes needed, by owner

### Librarian, theorist, analyst, skeptic (ledger), modeler

None. No hit in tiers 4 and 5 needs a correction, a narrowing or a cut. No `twins.py --slug` run was owed, since no verdict is `drift`, `wrong-attachment` or `untraceable`.

## Wording note (not a defect under the brief's verdicts)

**`frontier/hypothesis-synthetic-majority-perception.md:117` (hits C5-28, C5-29). Owner: theorist. Optional.**

- Current sentence: "The same comments moved the reader's own support for the post less, by partial eta squared .115 against .027 on different scales, and did not move climate attitudes in the full sample; the route to attitudes is an indirect path in a mediation model (same note, Key findings)."
- Problem: the subject is the reader's own support, and the first figure after it is .115. In the note, .115 is the perceived share of agreeing readers and .027 is own support (`library/bench/lewandowsky-2019-science-by-social-media.md`, Key findings: perceived reader agreement, F(1, 389) = 50.44, partial eta squared .115; own support, F(1, 389) = 10.75, partial eta squared .027). The word "less" forces the right reading, so the sentence is not wrong, but a fast reader can take .115 as the own-support effect.
- Suggested sentence: "The same comments moved the reader's own support for the post less: partial eta squared .027 for own support against .115 for the perceived share, on different scales; they did not move climate attitudes in the full sample, and the route to attitudes is an indirect path in a mediation model (same note, Key findings)."
- Twins: `python3 tools/twins.py --figure 0.115` was not needed for a wording note; the note's own line 98 already gives the figures in the order "perceived share .115 against own support .027" with both labels.

## Verdict by group

One row per group of pairs that share a source and the same two facts. "Note" means the source note's body, at the section named.

### Tier 4 (87 pairs)

| hits | source slug | verdict | what the two figures are |
|---|---|---|---|
| C4-1 | allcott-2024-deactivation-2020-election | ok | 19,857 is the Facebook primary sample (note, Method). 23,377 is the Nyhan trial's sample, cited to its own note in the same sentence (`nyhan-2023-like-minded-sources`, Method). |
| C4-2, C4-3, C5-2 | almaatouq-2020-adaptive-networks | ok | Experiment 1, rewiring against fixed networks: individual error 17%, group error 18%, and 36% and 40% in adapted rounds. Experiment 2, everyone's scores against own score: 20% and 16%. Each copy names the right contrast. |
| C4-4 to C4-8, C4-10, C4-11 | aslett-2023-online-search-misinformation | ok | 0.057 is Study 1; 0.071 Study 2; 0.066 Study 3; 0.067 Study 4. All three citing files say Study 1 and give 0.057. |
| C4-9 | aslett-2023-online-search-misinformation | ok | 57.4% to 61.5% and 72.8% are Godel's figures, cited to `godel-2021-crowdsourced-fact-checking` (Key findings, section 5.1 and 4.4). The Aslett note's "about 73%" is the same 72.8% rounded. |
| C4-12 to C4-16, C5-6 | becker-2019-wisdom-partisan-crowds | ok | Error of the group mean: 35% in Experiment 1 (all 24 networks, 12 per party), 31% in Experiment 2. Individual error: 33%. Every copy says error of the mean. |
| C4-17, C4-19, C4-20 | bergeron-boutin-2026-untrustworthy-sources-meta | ok | 23% and 11% of users account for 80% of exposure; the top 20% account for 75.9% and 90.1%. Two cuts of one distribution. |
| C4-18, C5-9 | bergeron-boutin-2026-untrustworthy-sources-meta | ok | 22.9 to 10.6 is Instagram daily views, control against treatment, all measured surfaces. 8.6 is the Facebook cut in the top fifth. 243 and 256 are total daily views on Facebook. |
| C4-21, C4-22 | bond-1996-culture-conformity | ok | 133 studies in 17 countries is the 1996 paper. 125 is Bond's 2005 follow-up on majority size, named as such in the note. |
| C4-23 | brady-2026-redesigning-algorithms-norms | ok | 4.39 points is engagement with negative-valence posts (SI conditional models). 3.75 points is perceived toxic content before the election. |
| C4-24 | chen-2026-persuasion-risks-framework | ok | 53 conversations is the version of record; 55 is arXiv version 1. The note says it uses the version of record, and so does the citing file. |
| C4-25 | chen-2026-persuasion-risks-framework | ok | Study 1 used Claude 3.5 Sonnet; Study 2 used Claude 3.7 Sonnet. The ledger line is about Study 1. |
| C4-26 | chen-2026-persuasion-risks-framework | ok | SE 0.032 belongs to the chat effect at five weeks (0.206). SE 0.033 belongs to the human-label against AI-label contrast. |
| C4-27 | choi-2025-itaewon-bystander-cpr | ok | 218 patients attended by ambulance crews; 217 of 228 filmed bystander attempts were compression-only. |
| C4-28, C4-31 | cipriani-2024-tracing-bank-runs | ok | 0.766 to 0.833 is Table 7 of the paper. About 0.7 is the authors' benchmark from crisis-prediction studies (section 5.4, p. 33). |
| C4-29, C4-30 | cipriani-2024-tracing-bank-runs | ok | Adjusted R-squared 0.044 to 0.065 is the June 2026 revision, Table 7. 0.054 and 0.057 are the May 2024 version, which the note lists under version differences. Both case lines say "the revision" or cite p. 29 of it. |
| C4-32 | dim-2025-social-media-analysts-skill | ok | 15.4% against 9.7% is the split by popularity. 8.37% against 20.23% is the split by time on the site. Each hypothesis file names its own split. |
| C4-33, C4-34, C4-35, C4-37 | douven-2026-llm-crowds | ok | 208 is the first question set, on which the market comparison was run. 203 is the subset scored for the symbolic-regression formula (section 3.3). |
| C4-36, C4-38 | douven-2026-llm-crowds | ok | 0.313 is the 15-model mean on the 94 clean questions. 0.266 and 0.265 are the same mean on the 208 and 203 questions. |
| C4-39, C4-40, C4-42 | fed-oig-2023-svb-material-loss-review | ok | About 166 billion is total deposits at the 9 March 2023 run (pp. 9, 15). 191.4 billion is deposits a year after 2020 (p. 12). 200 billion is total assets in 2021. |
| C4-41 | fed-oig-2023-svb-material-loss-review | ok | 16.1 billion is the May 2023 estimate and the summary page figure. About 20 billion is the first FDIC estimate of 26 March 2023. |
| C4-43 | forssberg-2019-pre-movement-time | ok | 46.6 s is the night club with active staff. 44.0 s is the cinema under a voice alarm. Both in Table 6 of the note. |
| C4-44, C4-45 | groh-2024-political-deepfake-detection | ok | 57%, 64%, 69%, 81%, 85-86% are formats in Experiment 1a. 86%, 83% and 72% are real, voice-actor and text-to-speech items in Experiment 2. The review line gives 72% to text-to-speech fakes. |
| C4-46, C4-47 | hackenburg-2026-ai-out-persuades-experts | ok | +6.18 points is AI's lead in first conversations (Table S10). 7.3 points is the pooled human effect at the time of the conversation, in the follow-up sample (Table S64). |
| C4-48, C5-19 | ireland-2026-science-versus-scientists-trust | ok | 5.6 to 6 points is the telephone-mode effect on the science item. 4.8 points is the loss on the science item in the 67 in-person countries. 3.8 points is the 2018 lead of science over scientists. |
| C4-49 | ireland-2026-science-versus-scientists-trust | ok | 4.2 points is the gain for scientists in the 28 telephone countries. 3.8 points is the 2018 lead. |
| C4-50, C5-20 | ireland-2026-science-versus-scientists-trust | ok | 34% to 30% is strong trust in science in the average same-mode country. 33.3% to 35.9% is strong trust in scientists without China. +1.8 points is scientists in the 95 same-mode countries. |
| C4-51, C5-21 | jaidka-2026-elite-effect | ok | About 6 points (5.92 and 5.75) is the low-credibility share of viewed posts. 6.79 is the reshared share under Blocking. About 14 is the partisan share of viewed posts. |
| C4-52, C4-57, C5-23, C5-24 | karger-2025-forecastbench | ok | 0.096, 0.121 and 0.122 are the overall row of Table 2. 0.118 and 0.089 are its by-type cells. 0.076 and 0.096 are Table 20, with combination questions. |
| C4-53, C4-58, C5-22, C5-25 | karger-2025-forecastbench | ok | 0.155 to 0.157 and 0.123 are Table 19 (1,000 questions, 6,389 scored forecasts). 0.136 is the best entry without freeze values (section 5.2). |
| C4-54, C4-55, C4-56 | karger-2025-forecastbench | ok | Best single model entry: 0.122 in Table 2 (200 questions), 0.123 in Table 19 (1,000 questions). Each copy names its table. |
| C4-59, C5-26 | kennedy-2026-confidence-scientists-2025-wave | ok | 77% (28% and 49%) is all adults in 2025; 76% is 2024. 64% is White Republicans in 2025. |
| C4-60, C4-61 | kishi-2020-acled-summer-demonstrations | ok | Oregon: about 8% to nearly 28% met intervention; violent share under 17% to over 42%. Portland: under 24% to 40% met force; violent share 53% to nearly 62%. The case gives the Oregon pair, the hypothesis the Portland pair. Page opened; both match. |
| C4-62 | kishi-2020-acled-summer-demonstrations | ok | Over 54% is this report. 52% is the 25 May 2021 companion report, which the note records as a separate report and not as support. |
| C4-63 | kwon-2022-team-identification-meta-analysis | ok | 0.39 (13 studies) and 0.42 (9 studies) are this meta-analysis. .567 and .403 are the earlier one the note compares it with. |
| C4-64 | madestam-2013-tea-party-protests | ok | 542 rallies is the dataset. "More than 500 rallies" is the paper's turnout sentence. |
| C4-65 | mcadam-1989-biographical-consequences | ok | 720 and 241 are the 1986 paper, cited to `mcadam-1986-high-risk-activism` (Method). 212 and 118 are the 1989 paper. |
| C4-66 | mlakar-2026-consistent-minorities-tipping | ok | 37 of 56 against 28 of 56 is the main outcome. 30 of 56 against 22 of 56 is the preregistered outcome. The card quotes the main outcome and its total effect. |
| C4-67 | petherick-2021-pandemic-fatigue-adherence | ok | 15.5 points is the low-trust gap at 180 to 210 days. 19.3 points is the rise in retail visits at 150 to 180 days. |
| C4-68 | pew-2011-tea-party-religion | note-gap | 88% against 56% and 87% against 61% are two questions; both copies are right. The case dates the survey to September 2010; the page says so; the note does not. See the note-gap list. |
| C4-69 | pew-2012-viral-kony-video | ok | Adults aged 18 to 29: 23% watched the video; 27% first heard of it through social media. |
| C4-70 | rauchfleisch-2020-bot-detection-false-positives | ok | About 41% and 80% are the note's first result at the 0.76 cut-off, with a 15% bot share. About 76% and 90% are the German set at the same cut-off. The frontier line gives the first pair and does not name the German set. |
| C4-71 | stray-2026-prosocial-ranking-challenge | ok | Section numbers of the supplement (1.1.1, 1.2, 1.5), not measures. |
| C4-72 | tyson-2024-trust-scientists-policymaking | ok | 27% is Republicans with a great deal of confidence in January 2019. 26% is all adults with a great deal in October 2024. |
| C4-73, C4-74, C5-42 | tyson-2024-trust-scientists-policymaking | ok | October 2024: all adults 76% (26% and 51%), up from 73%; Republicans 66%, up from 61%; Democrats 88%. October 2025: Republicans 65%. Each library line names its wave. |
| C4-75, C4-76 | van-der-wal-2021-incident-videos | ok | 45% and 27.8%, odds ratio 0.47, is staff guidance on the timed measure (78 videos, Appendix Table 5). 47.2%, 40.8% and 42.9% are other rows. |
| C4-77, C4-79 | van-der-wal-2021-incident-videos | ok | 41.9% and 20.0% is staff guidance on the composite measure; odds ratio 0.35 alone (Table 2) and 0.33 with all predictors (Table 3). 48% and 35% are the shares of all videos with running and with delay. |
| C4-78, C5-43 | van-der-wal-2021-incident-videos | ok | Live announcement: 1.01 with all predictors (Table 3), 0.72 alone on the composite measure (Table 2), 1.09 alone on the timed measure. The hypothesis quotes the Table 3 value. |
| C4-80 | white-2025-ai-effective-giving | ok | 11.87 cents is the chat against control. 12.37 cents is the chat arm's own rise from its baseline. |
| C4-81 to C4-85, C5-45, C5-46 | wolfowicz-2021-radicalization-risk-factors | ok | 127 studies and 1,302 effect sizes are the whole review. 33 factors and 137 effect sizes are the behaviour outcome (section 6.3.3). 838 effect sizes are the attitudes outcome. |
| C4-86 | wolfowicz-2021-radicalization-risk-factors | ok | .16 and -.12 are the Table 5 estimates. .14 and -.13 are the leave-one-out values in Table 12. The card cites Table 5. |
| C4-87 | wolfowicz-2021-radicalization-risk-factors | ok | 1,302 effect sizes in the review; 1,603 people in the significance-quest pool for intentions. |

### Tier 5 (48 pairs; those shared with a tier 4 group are in the table above)

| hits | source slug | verdict | what the two figures are |
|---|---|---|---|
| C5-1 | allen-2020-fake-news-ecosystem | ok | 0.15% is fake news in the media diet. 14.2% is news of every kind. |
| C5-3, C5-4 | altay-2022-quantifying-infodemic | ok | 2.3% and 14.0% are untrustworthy outlets. 1.4% and 6.8% are outlets that often publish false content. Both frontier lines say untrustworthy. |
| C5-5 | backstrom-2011-four-degrees | ok | 69 billion friendship links; average distance 4.74 links. |
| C5-7 | beknazar-yuzbashev-2026-toxicity-mental-health | ok | 27 is the top of the PHQ-9 proxy range. 4.9 points is the rise in the share meeting the GAD-7 cutoff. |
| C5-8 | bentall-2021-pandemic-buying | ok | 70.3% and 53.3% scored below a mean of 2. 23.6% and 9.1% scored 1 on all nine items. |
| C5-10 | cologna-2025-trust-scientists-68-countries | ok | 71,922 people in 68 countries. |
| C5-11 | deverna-2024-superspreaders-low-credibility | ok | Top 10 accounts: about 34%. Top 1,000 accounts: 73 to 78%. |
| C5-12 | epstein-2021-local-trends | ok | 549 voters, 2,370 votes, 434 images, 16 worlds. The ledger line drops the image count. |
| C5-13 | ernst-2022-loneliness-meta-analysis | ok | 34 studies and 215,026 participants in the review; 19 studies in the pooled standardized mean difference of 0.27. |
| C5-14 | feliciani-2023-crowd-accident-trends | ok | 24 non-fatal rows; crowd size given for 193 fatal and 15 non-fatal rows. |
| C5-15 | gerlach-2021-loveparade-ursachen | ok | 22 injured at the two entries (p. 41). 584 injured on the east ramp (p. 28). |
| C5-16, C5-17 | grossmann-2023-societal-change-forecasts | ok | Tournament 1: 86 teams, 359 forecasts. Tournament 2: 120 teams, 546 forecasts. |
| C5-18 | hobolt-2023-partisan-echo-chambers | ok | More than 1 point on the 0 to 10 policy scale. About 5 points on the -100 to +100 affective scale. Each frontier file names its scale. |
| C5-27 | lewandowsky-2019-science-by-social-media | ok | About 16 points is the perceived share (0 to 100 item). 0.36 and 0.39 points are own support (1 to 5 scale). |
| C5-28, C5-29 | lewandowsky-2019-science-by-social-media | ok | Partial eta squared .115 (perceived share) and .027 (own support) against their F values. Right figures; see the wording note. |
| C5-30, C5-31, C5-32 | liang-2024-seoul-crowd-crush | ok | 7.57 average and 9.95 maximum are Liang's model. 9.48 plus or minus 0.59 is Kim's model, cited to `kim-2026-itaewon-early-warning-index` (Key findings). |
| C5-33, C5-34 | liu-2026-terra-luna-run | ok | 368 million UST is the two wallets' total on 7 May 2022. 45 million (about 05:00) and 175 million (about noon) are the first withdrawals of Wallet A and Wallet B. 1,000 to 10,000 UST is a holder size group. |
| C5-35 | mueller-2019-russian-interference-report | ok | 470 Facebook accounts and 80,000 posts; 3,814 Twitter accounts and about 1.4 million users notified. |
| C5-36 | schoenegger-2024-silicon-crowd | ok | 12 models, 31 questions. |
| C5-37 | simoiu-2019-wisdom-at-scale | ok | 1,000 questions in 50 domains of 20; 1,707 people; about 510,000 answers. |
| C5-38, C5-39 | sparkman-2022-false-social-reality | ok | 80 to 90% of respondents underestimated support. True support was 66 to 80%. |
| C5-40, C5-41 | ssci-2019-russian-social-media | ok | 61,500 Facebook posts, 116,000 Instagram posts and 10.4 million tweets are the Senate report. 470 accounts and 80,000 posts are cited to the Mueller note in the same sentence. |
| C5-44 | velez-2026-stealth-ai-persuasion | ok | 0.034 s.d. is the effect of assignment (Table A3). 0.068 s.d. is the complier estimate. Each hypothesis file names which one it uses. |
| C5-47, C5-48 | wolfowicz-2021-radicalization-risk-factors | ok | Low integration: .20, .18 and .11 for attitudes, intentions and behaviour. Significance quest: .14 for attitudes and .11 for intentions. |

## Pages opened today

| source note | URL opened | what was found |
|---|---|---|
| pew-2011-tea-party-religion | https://www.pewresearch.org/religion/2011/02/23/tea-party-and-religion/markdown | The page credits a September 2010 survey for 88% of Tea Party agreers preferring smaller government against 56% of all registered voters, and says the same survey gave 87% against 61% on wasteful government. It also says the analysis draws on an August poll and on polling from September 2010 through February 2011. |
| kishi-2020-acled-summer-demonstrations | https://acleddata.com/report/demonstrations-and-political-violence-america-new-data-summer-2020 | Oregon: about 8% of demonstrations met intervention before July and nearly 28% met intervention and force since; the violent share went from under 17% to over 42%. Portland: under 24% met force before July and 40% since; violent demonstrations went from 53% to nearly 62% of events. Force in over 54% of demonstrations where authorities engaged; over 5% of movement events met force against under 1% of others. All as the note and both citing files have them. |

## Could not open

Nothing. No hit in these tiers needed a page that failed to load.

## Note-gap list for the librarian

| slug | missing from the note | locator | citing file |
|---|---|---|---|
| pew-2011-tea-party-religion | The survey date for two Key findings bullets: the 88% against 56% and the 87% against 61% figures come from a September 2010 Pew survey. The note's Method gives only the range of polls (August 2010 to February 2011) and dates only the August bullet. | Report page, section "Conservative and Critical of Government", the paragraph that carries footnote 4. | `cases/movements/tea-party-2009.md:68` (the only file that states the date; `python3 tools/twins.py --slug pew-2011-tea-party-religion` shows no other copy). |

Suggested addition to the two bullets, own words, numbers unchanged: "In a September 2010 survey, 88% of supporters preferred smaller government with fewer services, against 56% of all registered voters. In the same survey, 87% of supporters said government is almost always wasteful, against 61% of all registered voters." The librarian is rewording notes now under the phase 8 wording brief; this adds a date and changes no figure.

## Notes for the tool owner (modeler)

- 8 pairs were flagged because a sentence links two notes and the tool tied the second note's figure to the first slug: C4-1 (Nyhan's 23,377), C4-9 (Godel's 61.5%), C4-65 (McAdam 1986's 241), C5-30 to C5-32 (Kim's 0.59), C5-40 and C5-41 (Mueller's 470 and 80,000 under the Senate report's slug). A rule that drops a figure when it sits inside the clause closed by another slug's link would cut these.
- 2 pairs were labels read as measures: C4-71 (supplement sections 1.2 and 1.5) and C4-25 (Claude 3.5 and 3.7 Sonnet, which are also two studies).
- Tiers 4 and 5 gave 0 defects in 135 pairs. With TW1's result for tiers 1 to 3 and 6 (1 in 253), figure conflicts where both figures are already in the source note look safe to demote to a sample in the next sweep.
