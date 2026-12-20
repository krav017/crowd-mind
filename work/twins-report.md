# Twin finder sweep

- Date: 2026-12-20
- Command: `python3 tools/twins.py --sweep --report work/twins-report`
- Counts: 1603 files and 92323 statements indexed (73217 body, 19106 frontmatter records); 70266 body statements swept; 1188 source notes; **307 conflict pairs** (in 267 groups) and **299 orphan figures** under 190 source slugs.

This report quotes repository statements only. It holds no source text. A hit is a candidate, not a defect: the tool finds copies that may disagree and does not say which copy is right. Every fix starts from the opened page, not from another note's wording (W55).

What the sweep cannot see: two copies that disagree in meaning with no differing figure, direction word or negator. For those, run `python3 tools/twins.py --slug <slug>` before every fix and read the whole list.

## How to triage

Work tier by tier, then slug by slug (the slug table is ranked by weight). Conflict pairs under one slug with the same two figures are one group: decide it once.

Expect a low hit rate. In the modeler's hand reads while tuning (samples, not a measurement), most figure pairs were two different facts from one paper, most tier 2 orphans sat on the cited page of a primary report, and tier 6 was almost always a false alarm. Tiers 1 to 3 and orphan tiers 1 and 3 are the ones to read in full.

| class | tier | meaning | hits |
|---|---|---|---|
| conflict | 1 | figures of the same unit within 25% of each other (times within 15 minutes), tied by shared words next to them, and one of them is in no source note the statement cites | 8 |
| conflict | 2 | figures differ, share a word next to them, and one of them is in no source note the statement cites (values not close) | 21 |
| conflict | 3 | opposite direction words about the same neighbouring word | 74 |
| conflict | 4 | close values tied as in tier 1, but both figures are in the source note: check that each copy attaches its figure to the right thing | 87 |
| conflict | 5 | figures differ, values not close, two or more shared words next to them; both are in the source note | 48 |
| conflict | 6 | one side negates a word that the other side, with no negator, states plainly | 69 |
| orphan-figure | 1 | linked in the same sentence, no page locator | 21 |
| orphan-figure | 2 | linked in the same sentence with a page locator (the figure may sit on the cited page, not in the note) | 218 |
| orphan-figure | 3 | attributed by author name, or in the sentence right after the link | 52 |
| orphan-figure | 4 | a sum, difference or ratio of other figures in the same statement (the writer's arithmetic) | 8 |

A conflict is two body statements in different files that are tied to the same source slug and are similar. `via` says how a statement is tied to the slug: `own` (it sits in the source note), `direct` (it links the slug), `searched` (the link is inside a searched record), `name` (it names the first author of a source linked in the same file), `carried` (it follows a sentence that links the slug). An orphan figure is a figure in a statement that cites exactly one source slug and that occurs nowhere in that source note, body or frontmatter.

## Counts by folder

A conflict pair counts once in each folder it touches, so the conflict column sums to more than the number of pairs.

| folder | conflict pairs | orphan figures |
|---|---|---|
| library | 216 | 1 |
| map | 66 | 12 |
| ledger | 52 | 5 |
| cases | 68 | 227 |
| frontier | 166 | 54 |
| mind | 0 | 0 |
| applications | 0 | 0 |
| exams | 0 | 0 |
| methods | 5 | 0 |
| synthesis | 0 | 0 |

## Thresholds

Similarity is TF-IDF cosine over statements (idf over all statements; numbers and links left out of the vectors). Floors: 0.3 for figure conflicts (tiers 1, 2, 4, 5); 0.5 for direction; 0.7 for negation. In a figure conflict neither side may hold more than 3 figures the other lacks, unless the two figures are close in value and share two words next to them. Pairs of body statements in different files under the same source slug that each floor yields, before the tier rules and the noise cuts:

| cosine at or above | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|
| all same-slug pairs | 69907 | 33911 | 17690 | 9741 | 5491 | 2969 | 1507 | 636 |
| a figure differs (same unit) | 5501 | 2412 | 1006 | 374 | 134 | 39 | 11 | 0 |
| a figure differs, a word next to both figures is shared | 2696 | 1328 | 593 | 218 | 82 | 24 | 6 | 0 |
| opposite direction words, same neighbour | 666 | 337 | 161 | 74 | 30 | 9 | 3 | 1 |
| a word negated on one side, plain on the other | 6373 | 2797 | 1209 | 488 | 198 | 70 | 22 | 4 |

## Noise classes cut by machine

| class | cut |
|---|---|
| conflict: both figures are in the source note and in both files (two facts told in both places) | 79 |
| conflict: figures differ but count different things (values far apart, no shared word within three words of the two figures) | 593 |
| conflict: figures differ, but one side holds more than 3 figures the other lacks (lists of different facts) | 1077 |
| conflict: figures differ, values far apart, one shared word, both figures in the source note | 456 |
| conflict: one figure is the other rounded to fewer digits | 27 |
| conflict: the differing figure is a sum, difference or ratio of the other side's figures | 16 |
| orphan: figure in a sentence with no link of its own, more than one sentence from the link or in a paragraph that links several sources | 438 |
| orphan: figure inside a (searched: ...) record | 29 |
| orphan: rounding of a figure in the source note | 14 |
| orphan: statement also lists other sources in a searched record | 1 |
| orphan: the statement describes an outside work (a DOI, 'no note', 'outside the library', a reference or citing-works list) | 18 |
| orphan: the statement marks the figure as the file's own arithmetic, assumption or design value | 17 |
| orphan: trivial integer below 10 | 423 |

Never read as figures (not counted): years 1500 to 2100 used as dates, ISO and written dates, page, paragraph, section, table, figure and study locators, list numbers, DOIs, arXiv and OpenAlex ids, slugs, URLs, file and line references. Not swept, but indexed for `--slug`: frontmatter records, READMEs, root logs and `ledger/changelog.md` (dated history). Statements with fewer than 4 content words are not compared.

## Slugs ranked by weight

Weight: conflict groups tier 1 = 8, tier 2 = 4, tier 3 = 3, tier 4 = 2, tier 5 = 1, tier 6 = 1; orphans tier 1 = 3, tier 2 = 1, tier 3 = 1, tier 4 = 0.

| slug | weight | conflict pairs (t1/t2/t3/t4/t5/t6) | orphans (t1/t2/t3/t4) | files |
|---|---|---|---|---|
| cipriani-2024-tracing-bank-runs | 40 | 0/0/10/4/0/2 | 0/1/3/0 | 5 |
| home-office-2011-disorder-overview | 31 | 1/2/0/0/0/0 | 0/15/0/0 | 2 |
| gonzalez-bailon-2021-bots-less-central | 30 | 0/0/10/0/0/0 | 0/0/0/0 | 8 |
| liang-2024-seoul-crowd-crush | 25 | 0/0/0/0/3/0 | 1/17/4/0 | 4 |
| sec-2021-gamestop-staff-report | 25 | 2/1/0/0/0/0 | 0/13/0/0 | 2 |
| pew-2012-viral-kony-video | 24 | 1/0/0/1/0/1 | 3/4/0/0 | 2 |
| gerlach-2021-loveparade-ursachen | 23 | 2/1/2/0/1/0 | 0/4/0/0 | 6 |
| ireland-2026-science-versus-scientists-trust | 21 | 1/0/0/3/2/4 | 0/0/1/0 | 4 |
| madestam-2013-tea-party-protests | 19 | 0/2/0/1/0/0 | 0/9/0/0 | 2 |
| hackenburg-2026-ai-out-persuades-experts | 18 | 0/4/0/2/0/0 | 4/0/0/0 | 4 |
| atkisson-2012-prestige-arrowheads | 15 | 0/0/5/0/0/0 | 0/0/0/0 | 4 |
| ipcc-2020-thematic-study-public-order-events | 15 | 0/1/0/0/0/0 | 0/11/0/1 | 2 |
| jaidka-2026-elite-effect | 15 | 0/0/0/1/1/0 | 4/0/0/1 | 3 |
| london-assembly-2006-7-july-review | 15 | 0/0/0/0/0/0 | 0/15/0/0 | 1 |
| hillsborough-independent-panel-2012-report | 14 | 0/1/0/0/0/0 | 0/10/0/0 | 2 |
| aslett-2023-online-search-misinformation | 13 | 0/0/0/8/0/0 | 0/4/1/3 | 4 |
| cftc-sec-2010-flash-crash-findings | 12 | 0/0/0/0/0/0 | 0/11/1/0 | 1 |
| karger-2025-forecastbench | 12 | 0/0/0/7/4/0 | 0/0/0/0 | 4 |
| wolfowicz-2021-radicalization-risk-factors | 12 | 0/0/1/7/4/1 | 0/0/0/0 | 6 |
| bergeron-boutin-2026-untrustworthy-sources-meta | 11 | 0/0/2/4/1/0 | 0/0/0/0 | 5 |
| kishi-2020-acled-summer-demonstrations | 11 | 0/0/2/3/0/0 | 0/1/0/0 | 4 |
| nyhan-2023-like-minded-sources | 11 | 1/0/1/0/0/0 | 0/0/0/0 | 3 |
| van-der-wal-2021-incident-videos | 11 | 0/0/0/5/1/0 | 0/0/0/0 | 3 |
| averill-2005-wtc-occupant-behavior | 10 | 0/1/0/0/0/0 | 0/6/0/0 | 2 |
| piccardi-2025-feed-reranking | 10 | 0/2/0/0/0/0 | 2/0/0/0 | 4 |
| assemblee-nationale-2021-maintien-ordre | 9 | 0/1/0/0/0/0 | 0/5/0/0 | 2 |
| guess-2023-feed-algorithms | 9 | 0/0/3/0/0/0 | 0/0/0/0 | 4 |
| lucchini-2022-reddit-committed-minorities | 9 | 0/0/3/0/0/0 | 0/0/0/0 | 4 |
| ye-2021-inertia-trend-seeking | 9 | 0/1/0/0/0/0 | 1/1/1/0 | 2 |
| zimbardo-1969-human-choice | 9 | 0/0/3/0/0/0 | 0/0/0/0 | 3 |
| eady-2023-ira-exposure-2016 | 8 | 0/0/0/0/0/0 | 0/8/0/0 | 1 |
| fed-oig-2023-svb-material-loss-review | 8 | 0/0/0/4/0/0 | 0/0/0/0 | 3 |
| house-of-commons-1721-committee-of-secrecy | 7 | 0/1/0/0/0/0 | 0/3/0/0 | 2 |
| tyson-2024-trust-scientists-policymaking | 7 | 0/0/0/3/1/0 | 0/0/0/0 | 4 |
| ventre-1981-crowd-ingress | 7 | 0/0/0/0/0/0 | 0/7/0/0 | 1 |
| alsharawy-2025-tiktok-influencers | 6 | 0/0/2/0/0/0 | 0/0/0/0 | 3 |
| aral-2011-diversity-bandwidth | 6 | 0/0/2/0/0/0 | 0/0/0/0 | 3 |
| bakshy-2015-ideologically-diverse-news | 6 | 0/0/2/0/0/0 | 0/0/0/0 | 3 |
| becker-2021-crowd-classification | 6 | 0/1/0/0/0/2 | 0/0/0/0 | 3 |
| chen-2026-persuasion-risks-framework | 6 | 0/0/0/3/0/0 | 0/0/0/0 | 3 |
| echr-2019-kavala-v-turkey | 6 | 0/0/0/0/0/0 | 0/6/0/0 | 1 |
| gorton-2020-good-booms-bad-booms | 6 | 0/0/2/0/0/0 | 0/0/0/0 | 3 |
| higham-2024-difference-scores-discernment | 6 | 0/0/0/0/0/0 | 2/0/0/0 | 2 |
| hoffer-1951-true-believer | 6 | 0/0/0/0/0/0 | 0/0/6/0 | 1 |
| jiang-2024-bank-fragility-2023 | 6 | 0/0/1/0/0/0 | 0/0/3/0 | 2 |
| national-commission-2004-911-report | 6 | 0/0/0/0/0/1 | 0/5/0/0 | 2 |
| papasavva-2022-gospel-according-to-q | 6 | 0/0/0/0/0/0 | 0/6/0/0 | 1 |
| select-committee-2022-january-6-final-report | 6 | 0/0/0/0/0/0 | 0/4/2/0 | 1 |
| sohn-2017-ice-bucket-delivers | 6 | 0/1/0/0/0/0 | 0/2/0/0 | 2 |
| weng-2013-virality-community | 6 | 0/0/2/0/0/0 | 0/0/0/0 | 3 |
| almaatouq-2020-adaptive-networks | 5 | 0/0/0/2/1/0 | 0/0/0/0 | 3 |
| becker-2019-wisdom-partisan-crowds | 5 | 0/0/0/5/1/0 | 0/0/0/0 | 6 |
| kramer-2014-facebook-emotional-contagion | 5 | 0/0/0/0/0/0 | 0/5/0/0 | 1 |
| lewandowsky-2019-science-by-social-media | 5 | 0/0/0/0/3/2 | 0/0/0/0 | 4 |
| mlakar-2026-consistent-minorities-tipping | 5 | 0/0/0/1/0/0 | 1/0/0/0 | 3 |
| ni-2014-ice-bucket-transmissibility | 5 | 0/0/0/0/0/0 | 0/5/0/0 | 1 |
| allcott-2024-deactivation-2020-election | 4 | 0/0/0/1/0/2 | 0/0/0/0 | 4 |
| cinelli-2020-covid-infodemic | 4 | 0/0/0/0/0/4 | 0/0/0/0 | 4 |
| dezeeuw-2020-tracing-normiefication | 4 | 0/0/1/0/0/0 | 0/1/0/0 | 2 |
| dim-2025-social-media-analysts-skill | 4 | 0/0/0/1/0/1 | 0/1/0/0 | 3 |
| douven-2026-llm-crowds | 4 | 0/0/0/6/0/0 | 0/0/0/0 | 4 |
| go-2026-coordinated-llm-comments | 4 | 0/1/0/0/0/0 | 0/0/0/0 | 2 |
| groh-2024-political-deepfake-detection | 4 | 0/0/0/2/0/0 | 0/0/0/0 | 2 |
| martino-2022-functional-tic-registry | 4 | 0/0/0/0/0/1 | 1/0/0/0 | 3 |
| mitchell-2002-limited-arbitrage | 4 | 0/0/1/0/0/1 | 0/0/0/0 | 4 |
| nyc-doi-2020-nypd-floyd-protests | 4 | 0/0/0/0/0/0 | 0/4/0/0 | 1 |
| simoiu-2019-wisdom-at-scale | 4 | 0/0/1/0/1/0 | 0/0/0/0 | 2 |
| us-senate-2021-capitol-attack-security-review | 4 | 0/0/0/0/0/0 | 0/4/0/0 | 1 |
| velez-2026-stealth-ai-persuasion | 4 | 0/0/0/0/1/0 | 0/0/3/0 | 2 |
| aral-2012-influential-susceptible | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| card-2008-tipping-segregation | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| cftc-2022-ftx-complaint | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| cornelli-2023-crypto-shocks-retail-losses | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| dasgupta-2011-trade-persistence | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| ferrara-2015-measuring-emotional-contagion | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| fishkin-2021-america-one-room | 3 | 0/0/0/0/0/0 | 1/0/0/0 | 1 |
| forssberg-2019-pre-movement-time | 3 | 0/0/0/1/0/0 | 0/0/1/0 | 2 |
| gauthier-2026-x-feed-algorithm | 3 | 0/0/0/0/0/1 | 0/0/2/0 | 3 |
| hartung-2025-msmi-tic-followup | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| horta-ribeiro-2023-parler-deplatforming | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| huang-2023-ai-persuasion-meta-analysis | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| hull-2021-tics-tiktok | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| jack-2023-tic-incidence-covid | 3 | 0/0/0/0/0/0 | 0/2/1/0 | 1 |
| kakhbod-2023-finfluencers | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| kennedy-2026-confidence-scientists-2025-wave | 3 | 0/0/0/1/1/0 | 0/0/0/0 | 2 |
| kim-2015-network-targeting-trial | 3 | 0/0/2/0/0/0 | 0/0/0/0 | 2 |
| kirk-2025-relationship-seeking-ai | 3 | 0/0/0/0/0/0 | 1/0/0/0 | 1 |
| matthes-2018-spiral-silence-meta | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| maybin-2017-attention-span-myth | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| mehrvarz-2021-mina-trauma-management | 3 | 0/0/0/0/0/0 | 0/0/3/0 | 1 |
| mullen-1994-cohesiveness-decision-quality | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| potter-2003-letters-fcc-war-worlds | 3 | 0/0/0/0/0/0 | 0/2/1/0 | 1 |
| ssci-2019-russian-social-media | 3 | 0/0/0/0/2/0 | 0/1/0/0 | 3 |
| stray-2026-prosocial-ranking-challenge | 3 | 0/0/0/1/0/0 | 0/1/0/0 | 3 |
| thomas-2023-disrupting-hate-deplatforming | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| us-doj-2016-neshoba-murders-report | 3 | 0/0/0/0/0/0 | 0/3/0/0 | 1 |
| van-de-rijt-2019-self-correcting | 3 | 0/0/1/0/0/0 | 0/0/0/0 | 2 |
| altay-2022-quantifying-infodemic | 2 | 0/0/0/0/2/0 | 0/0/0/0 | 3 |
| bass-1969-new-product-growth | 2 | 0/0/0/0/0/0 | 0/0/2/0 | 1 |
| bond-1996-culture-conformity | 2 | 0/0/0/2/0/0 | 0/0/0/0 | 3 |
| brady-2026-redesigning-algorithms-norms | 2 | 0/0/0/1/0/0 | 0/0/0/0 | 2 |
| bundestag-1994-enquete-sed-diktatur | 2 | 0/0/0/0/0/0 | 0/2/0/0 | 1 |
| choi-2025-itaewon-bystander-cpr | 2 | 0/0/0/1/0/0 | 0/0/0/0 | 2 |
| cookson-2026-social-media-bank-run | 2 | 0/0/0/0/0/0 | 0/0/2/0 | 1 |
| doj-oig-2024-fbi-sources-january-6 | 2 | 0/0/0/0/0/2 | 0/0/0/0 | 3 |
| drolsbach-2023-community-fact-checked | 2 | 0/0/0/0/0/2 | 0/0/0/0 | 3 |
| fama-2014-two-pillars | 2 | 0/0/0/0/0/2 | 0/0/0/0 | 3 |
| guess-2020-counter-attitudinal-backlash | 2 | 0/0/0/0/0/2 | 0/0/0/0 | 3 |
| hrw-2012-world-report-egypt | 2 | 0/0/0/0/0/0 | 0/2/0/0 | 1 |
| islam-2020-covid-infodemic-public-health | 2 | 0/0/0/0/0/0 | 0/2/0/0 | 1 |
| janis-1982-groupthink | 2 | 0/0/0/0/0/0 | 0/0/2/0 | 2 |
| keane-2021-consumer-panic-covid | 2 | 0/0/0/0/0/2 | 0/0/0/0 | 3 |
| kogan-2024-cryptos-different | 2 | 0/0/0/0/0/2 | 0/0/0/0 | 3 |
| kwon-2022-team-identification-meta-analysis | 2 | 0/0/0/1/0/0 | 0/0/0/0 | 2 |
| laidlaw-2017-online-shaming-privacy | 2 | 0/0/0/0/0/0 | 0/1/1/0 | 1 |
| landgericht-duisburg-2020-loveparade-einstellung | 2 | 0/0/0/0/0/0 | 0/0/2/0 | 1 |
| mcadam-1989-biographical-consequences | 2 | 0/0/0/1/0/0 | 0/0/0/0 | 2 |
| nassauer-2019-situational-breakdowns | 2 | 0/0/0/0/0/2 | 0/0/0/0 | 3 |
| perry-2019-credibility-incredulity | 2 | 0/0/0/0/0/2 | 0/0/0/0 | 3 |
| petherick-2021-pandemic-fatigue-adherence | 2 | 0/0/0/1/0/0 | 0/0/0/0 | 2 |
| pew-2011-tea-party-religion | 2 | 0/0/0/1/0/0 | 0/0/0/0 | 2 |
| pew-2025-public-trust-government | 2 | 0/0/0/0/0/0 | 0/0/2/0 | 1 |
| rauchfleisch-2020-bot-detection-false-positives | 2 | 0/0/0/1/0/0 | 0/0/0/0 | 2 |
| schultz-2024-short-squeezes | 2 | 0/0/0/0/0/0 | 0/0/2/0 | 1 |
| white-2025-ai-effective-giving | 2 | 0/0/0/1/0/0 | 0/0/0/0 | 2 |
| abels-2025-hybrid-human-llm-crowds | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| allen-2020-fake-news-ecosystem | 1 | 0/0/0/0/1/0 | 0/0/0/0 | 2 |
| backstrom-2011-four-degrees | 1 | 0/0/0/0/1/0 | 0/0/0/0 | 2 |
| barber-2024-resolving-paradox | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| battalio-2006-options-bubble | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| baumeister-1995-need-to-belong | 1 | 0/0/0/0/0/0 | 0/0/1/0 | 1 |
| beknazar-yuzbashev-2026-toxicity-mental-health | 1 | 0/0/0/0/1/0 | 0/0/0/0 | 2 |
| bentall-2021-pandemic-buying | 1 | 0/0/0/0/1/0 | 0/0/0/0 | 2 |
| boissin-2025-ai-perceived-human | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| bradley-2024-wallstreetbets-research | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| candia-2026-moral-saturation | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| chen-2023-youtube-subscriptions | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| cologna-2025-trust-scientists-68-countries | 1 | 0/0/0/0/1/0 | 0/0/0/0 | 2 |
| conover-2013-digital-evolution-occupy | 1 | 0/0/0/0/0/0 | 0/1/0/0 | 1 |
| cookson-2023-echo-chambers | 1 | 0/0/0/0/0/0 | 0/0/1/0 | 1 |
| deverna-2024-superspreaders-low-credibility | 1 | 0/0/0/0/1/0 | 0/0/0/0 | 2 |
| ehret-2022-group-identities-tipping | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| epstein-2021-local-trends | 1 | 0/0/0/0/1/0 | 0/0/0/0 | 2 |
| ernst-2022-loneliness-meta-analysis | 1 | 0/0/0/0/1/0 | 0/0/0/0 | 2 |
| fcic-2011-financial-crisis-inquiry-report | 1 | 0/0/0/0/0/0 | 0/1/0/0 | 1 |
| federal-reserve-2023-svb-review | 1 | 0/0/0/0/0/0 | 0/1/0/0 | 1 |
| feliciani-2023-crowd-accident-trends | 1 | 0/0/0/0/1/0 | 0/0/0/0 | 2 |
| fsoc-2022-digital-asset-risks | 1 | 0/0/0/0/0/0 | 0/1/0/0 | 1 |
| godel-2021-crowdsourced-fact-checking | 1 | 0/0/0/0/0/0 | 0/1/0/3 | 1 |
| grossmann-2023-societal-change-forecasts | 1 | 0/0/0/0/2/0 | 0/0/0/0 | 3 |
| gu-2025-collective-oscillations | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| guess-2023-reshares | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| gurcay-2015-social-influence-estimation | 1 | 0/0/0/0/0/0 | 0/0/1/0 | 1 |
| hackenburg-2024-llm-microtargeting | 1 | 0/0/0/0/0/0 | 0/0/1/0 | 1 |
| hackenburg-2025-levers-political-persuasion | 1 | 0/0/0/0/0/0 | 0/1/0/0 | 1 |
| hassanpour-2014-media-disruption | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| hobolt-2023-partisan-echo-chambers | 1 | 0/0/0/0/1/0 | 0/0/0/0 | 2 |
| home-office-2006-london-bombings-account | 1 | 0/0/0/0/0/0 | 0/1/0/0 | 1 |
| house-of-commons-1980-bristol-disturbance | 1 | 0/0/0/0/0/0 | 0/1/0/0 | 1 |
| howard-2018-ira-polarization-report | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| jacobs-2020-anomalies-across-globe | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| johnson-1987-who-concert | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| kelly-2025-rushing-to-judgment | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| knuckey-2012-suppressing-protest | 1 | 0/0/0/0/0/0 | 0/1/0/0 | 1 |
| kross-2019-counting-emotion-words | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| letexier-2019-debunking-spe | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| liu-2026-terra-luna-run | 1 | 0/0/0/0/2/0 | 0/0/0/0 | 3 |
| ludwig-2023-news-recommender-polarization | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| manacorda-2020-liberation-technology | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| mcphail-1994-dark-side-purpose | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| muchnik-2013-social-influence-bias | 1 | 0/0/0/0/0/0 | 0/0/1/0 | 1 |
| mueller-2019-russian-interference-report | 1 | 0/0/0/0/1/0 | 0/0/0/0 | 2 |
| muravyev-2025-anomalies-short-sale-costs | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| newburn-2021-urban-riot | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| piven-1991-collective-protest | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| pooley-2013-panic-myth | 1 | 0/0/0/0/0/0 | 0/1/0/0 | 1 |
| postmes-1998-deindividuation | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| pressman-2022-protests-under-trump | 1 | 0/0/0/0/0/0 | 0/1/0/0 | 1 |
| prime-ministers-office-2021-step-4 | 1 | 0/0/0/0/0/0 | 0/1/0/0 | 1 |
| rauchfleisch-2026-persuasive-intent-disclosure | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| reicher-1996-battle-westminster | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| satyanath-2017-bowling-for-fascism | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| schoenegger-2024-silicon-crowd | 1 | 0/0/0/0/1/0 | 0/0/0/0 | 2 |
| siddiqui-2025-bangladesh-repression-backfire | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| sigelman-1986-birg-replication | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| socolow-2008-hyped-panic | 1 | 0/0/0/0/0/0 | 0/0/1/0 | 1 |
| sparkman-2022-false-social-reality | 1 | 0/0/0/0/2/0 | 0/0/0/0 | 3 |
| terren-2021-echo-chambers-systematic-review | 1 | 0/0/0/0/0/1 | 0/0/0/0 | 2 |
| texas-task-force-2022-concert-safety | 1 | 0/0/0/0/0/0 | 0/1/0/0 | 1 |
| who-2020-situation-report-13-infodemic | 1 | 0/0/0/0/0/0 | 0/1/0/0 | 1 |

## Hits by source slug

### cipriani-2024-tracing-bank-runs

Conflicts (16 pairs, 14 groups):
- **T3** sim 0.66; direction led~lagged (return)
  - A `cases/markets/silicon-valley-bank-run-2023.md:328` [Lessons] (direct) A stock price is one more: across publicly traded banks, returns led payment outflows in daily data ([[cipriani-2024-tracing-bank-runs]], section 5.3, pp. 31-32 of the June 2026 revision).
  - B `frontier/frontier-retail-investors-and-social-finance.md:179` [Unknown] (direct) The first is daily, between stock prices and payments: in a panel VAR for publicly traded banks, January to March 2023, lagged stock returns predicted payment outflows and outflows did not predict returns ([[cipriani-2024-tracing-bank-runs]], Key findings; Section 5.3, pp. 31-32, Table 8).
- **T3** sim 0.65; direction before~lagged (return)
  - A `cases/markets/silicon-valley-bank-run-2023.md:277` [Mechanisms that fired] (direct) The payments study's daily panel VAR orders stock returns before outflows across publicly traded banks ([[cipriani-2024-tracing-bank-runs]], section 5.3, pp. 31-32 of the June 2026 revision); it does not order one depositor's withdrawal against another's.
  - B `frontier/frontier-retail-investors-and-social-finance.md:179` [Unknown] (direct) The first is daily, between stock prices and payments: in a panel VAR for publicly traded banks, January to March 2023, lagged stock returns predicted payment outflows and outflows did not predict returns ([[cipriani-2024-tracing-bank-runs]], Key findings; Section 5.3, pp. 31-32, Table 8).
- **T3** sim 0.60; direction led~lagged (return)
  - A `cases/markets/silicon-valley-bank-run-2023.md:328` [Lessons] (direct) A stock price is one more: across publicly traded banks, returns led payment outflows in daily data ([[cipriani-2024-tracing-bank-runs]], section 5.3, pp. 31-32 of the June 2026 revision).
  - B `frontier/review.md:705` [4. Meme-stock and crypto herding] (direct) For publicly traded banks, January to March 2023, a daily panel model found that lagged stock returns predicted payment outflows (Granger p = 0.021) and outflows did not predict returns (p = 0.718) ([[cipriani-2024-tracing-bank-runs]], Key findings; Section 5.3, pp. 31-32, Table 8).
- **T3** sim 0.59; direction before~lagged (return)
  - A `cases/markets/silicon-valley-bank-run-2023.md:277` [Mechanisms that fired] (direct) The payments study's daily panel VAR orders stock returns before outflows across publicly traded banks ([[cipriani-2024-tracing-bank-runs]], section 5.3, pp. 31-32 of the June 2026 revision); it does not order one depositor's withdrawal against another's.
  - B `frontier/hypothesis-run-chatter-follows-large-exits.md:171` [What is already tested] (carried) First, in a panel VAR on daily data for publicly traded banks, January to March 2023, lagged stock returns predicted payment outflows (Granger p < 0.05), and outflows did not predict returns.
- **T3** sim 0.57; direction led~lagged (return)
  - A `cases/markets/silicon-valley-bank-run-2023.md:328` [Lessons] (direct) A stock price is one more: across publicly traded banks, returns led payment outflows in daily data ([[cipriani-2024-tracing-bank-runs]], section 5.3, pp. 31-32 of the June 2026 revision).
  - B `frontier/hypothesis-run-chatter-follows-large-exits.md:171` [What is already tested] (carried) First, in a panel VAR on daily data for publicly traded banks, January to March 2023, lagged stock returns predicted payment outflows (Granger p < 0.05), and outflows did not predict returns.
- **T3** sim 0.56; direction before~lagged (return)
  - A `cases/markets/silicon-valley-bank-run-2023.md:277` [Mechanisms that fired] (direct) The payments study's daily panel VAR orders stock returns before outflows across publicly traded banks ([[cipriani-2024-tracing-bank-runs]], section 5.3, pp. 31-32 of the June 2026 revision); it does not order one depositor's withdrawal against another's.
  - B `frontier/review.md:705` [4. Meme-stock and crypto herding] (direct) For publicly traded banks, January to March 2023, a daily panel model found that lagged stock returns predicted payment outflows (Granger p = 0.021) and outflows did not predict returns (p = 0.718) ([[cipriani-2024-tracing-bank-runs]], Key findings; Section 5.3, pp. 31-32, Table 8).
- **T3** sim 0.53; shared 1.7, 2.1, 3.5; direction fewer~higher (uninsur)
  - A `cases/markets/silicon-valley-bank-run-2023.md:313` [What was foreseeable] (direct) Per the June 2026 revision of the payments study, a rise of one standard deviation in the uninsured share of deposits added 1.7 to 2.1 percentage points to a 3.5% base rate of runs ([[cipriani-2024-tracing-bank-runs]], section 5.1, p. 28 of the June 2026 revision), uninsured deposits held in fewer …
  - B `frontier/frontier-retail-investors-and-social-finance.md:161` [Shown] (carried) Across 624 banks, a one standard deviation higher uninsured share added 1.7 to 2.0 percentage points to the chance of a run by the current Table 7, against a base rate of 3.5%; the text says up to 2.1, which matches the May 2024 table.
- **T3** sim 0.51; direction higher~lower (bank)
  - A `cases/markets/silicon-valley-bank-run-2023.md:292` [Strongest counter-account] (carried) The average loss was higher at run banks, 0.099 of tier-1 capital against 0.053, so the direction matches the review; with 22 run banks the gap is not significant (p = 0.278, table 6, p. 27).
  - B `library/frontier-2020s/cipriani-2024-tracing-bank-runs.md:131` [Key findings] (own) - Run banks had lower tier-1 capital ratios (8.9% against 10.0%) and less cash (3.7% against 6.6% of assets) (Table 6, p. 27).
- **T3** sim 0.51; direction before~lagged (return)
  - A `cases/markets/silicon-valley-bank-run-2023.md:277` [Mechanisms that fired] (direct) The payments study's daily panel VAR orders stock returns before outflows across publicly traded banks ([[cipriani-2024-tracing-bank-runs]], section 5.3, pp. 31-32 of the June 2026 revision); it does not order one depositor's withdrawal against another's.
  - B `library/frontier-2020s/cipriani-2024-tracing-bank-runs.md:134` [Key findings] (own) - Order of signal and outflow: in a panel VAR on daily data from January to March 2023, lagged stock returns predict payment outflows (Granger p = 0.021 in Table 8; the text says p < 5%) and outflows do not predict returns (Granger p = 0.718) (Section 5.3, pp. 31-32, Table 8).
- **T3** sim 0.50; direction lagged~before (return)
  - A `cases/markets/silicon-valley-bank-run-2023.md:273` [Mechanisms that fired] (carried) Lagged stock returns predict payment outflows in daily data, and outflows do not predict returns (section 5.3, pp. 31-32, table 8).
  - B `frontier/hypothesis-run-chatter-follows-large-exits.md:245` [Current grade] (direct) It orders daily stock returns before outflows and, on 10 March 2023, a closure announcement before an afternoon bulge in payments; it has no post series, so it does not grade this claim either way ([[cipriani-2024-tracing-bank-runs]], section Key findings; paper Section 5.3, pp. 31-32, Table 8; pp.…
- **T4** sim 0.49; figures 0.7 / 0.766; 0.7 / 0.833
  - A `cases/markets/silicon-valley-bank-run-2023.md:273` [Mechanisms that fired] (carried) The authors call the fit relatively high: an area under the ROC curve of about 0.8, against about 0.7 in studies that predict financial crises, and they add that much stays unexplained, with some weak banks spared and some stronger ones run on (section 5.4, p. 33).
  - B `frontier/frontier-retail-investors-and-social-finance.md:161` [Shown] (carried) The fit is modest: adjusted R-squared below 0.07, with an area under the ROC curve of 0.766 to 0.833 that the authors call relatively high (same note, Key findings and Replication and critique; Section 5.1, p. 28; Table 7, p. 29; Section 5.4, p. 33).
  - same figures in 1 more pair(s): `library/frontier-2020s/cipriani-2024-tracing-bank-runs.md:136`
- **T4** sim 0.47; figures 0.065 / 0.054; 0.065 / 0.057; shared 0.044
  - A `cases/markets/silicon-valley-bank-run-2023.md:320` [What stayed unpredictable] (carried) Table 7 of the revision gives an adjusted R-squared of 0.044 to 0.065 (p. 29).
  - B `library/frontier-2020s/cipriani-2024-tracing-bank-runs.md:114` [Method] (own) The publicly traded coefficients were 0.061, 0.058 and 0.058; adjusted R-squared was 0.044, 0.054 and 0.057.
  - same figures in 1 more pair(s): `cases/markets/silicon-valley-bank-run-2023.md:273`
- **T6** sim 0.84; shared 0.7, 0.8; negated: run, stronger
  - A `cases/markets/silicon-valley-bank-run-2023.md:273` [Mechanisms that fired] (carried) The authors call the fit relatively high: an area under the ROC curve of about 0.8, against about 0.7 in studies that predict financial crises, and they add that much stays unexplained, with some weak banks spared and some stronger ones run on (section 5.4, p. 33).
  - B `library/frontier-2020s/cipriani-2024-tracing-bank-runs.md:136` [Key findings] (own) The authors call an area of about 0.8 relatively high, against about 0.7 in studies that predict financial crises, and add that much stays unexplained: some weak banks were not run on and some stronger ones were (Section 5.4, p. 33).
- **T6** sim 0.73; shared 60; negated: system
  - A `cases/markets/silicon-valley-bank-run-2023.md:259` [Who moved first] (direct) Per the June 2026 revision, FedACH is one of two ACH systems and carries about 60% of ACH value; the study has no data on the other system, but the settlement service that system uses shows no sign of runs ([[cipriani-2024-tracing-bank-runs]], p. 7, footnote 4 of the June 2026 revision).
  - B `library/frontier-2020s/cipriani-2024-tracing-bank-runs.md:137` [Key findings] (own) FedACH is one of two ACH systems and carries about 60% of ACH value (p. 7, footnote 4).

Orphan figures (4):
- **T2** `0.99 usd`, via direct: `frontier/hypothesis-run-chatter-follows-large-exits.md:218` [Proposed test] - **Reported, not decisive:** the median lead in hours with a bootstrap interval; results with onset at 5 times the baseline median; results with the top 0.1% of wallets; results by event type (E1, E2); post sentiment at W's onset; the first hour the token's price falls below $0.99, set against bot…
- **T3** `0.99 usd`, `0.99 usd`, via carried: `frontier/hypothesis-run-chatter-follows-large-exits.md:218` [Proposed test] The marker stays at $0.99, not at the staff report revision's $1: a $1 marker would fire on dips of a fraction of a cent, which the event rule is built to exclude, and $0.99 is the onset line in the Xiang study (search record above).
- **T3** `4.67`, via carried: `frontier/hypothesis-run-chatter-follows-large-exits.md:239` [Searched] Table 5 gives 28.21 points for the afternoon share of payment value sent on 10 March at banks run that day (p < 0.01) and 4.67, not significant, for 13 March; the closure announcement is put just before 12 p.m.

### home-office-2011-disorder-overview

Conflicts (3 pairs, 3 groups):
- **T1** sim 0.49; figures 3960 people / 4105 arrest; not in source note: a:3960 people
  - A `cases/physical/london-riots-2011.md:38` [Timeline] (direct) The ten main forces had arrested 3,960 people by 12 September 2011 ([[home-office-2011-disorder-overview]], pp. 4, 15).
  - B `library/bench/home-office-2011-disorder-overview.md:38` [Key findings] (own) The data from 19 forces cover 4,105 arrests.
- **T2** sim 0.35; figures 3960 people / 5112; 3960 people / 5175 crime; 3960 people / 20 force; not in source note: a:3960 people
  - A `cases/physical/london-riots-2011.md:38` [Timeline] (direct) The ten main forces had arrested 3,960 people by 12 September 2011 ([[home-office-2011-disorder-overview]], pp. 4, 15).
  - B `library/bench/home-office-2011-disorder-overview.md:38` [Key findings] (own) - 5,175 crimes across all 20 forces that saw some disorder (a footnote on page 9); 5,112 of them in the ten main forces.
- **T2** sim 0.34; figures 4681 disorder / 20 force; 4681 disorder / 5175 crime; 4681 disorder / 5112; not in source note: a:4681 disorder
  - A `cases/physical/london-riots-2011.md:38` [Timeline] (direct) Data from 19 forces cover 4,105 arrests; all forces in England and Wales had reported 4,681 disorder arrests by 29 September 2011 ([[home-office-2011-disorder-overview]], p. 3).
  - B `library/bench/home-office-2011-disorder-overview.md:38` [Key findings] (own) - 5,175 crimes across all 20 forces that saw some disorder (a footnote on page 9); 5,112 of them in the ten main forces.

Orphan figures (15):
- **T2** `2315 metropolitan`, `07:30 time`, `07:29 time`, via direct: `cases/physical/london-riots-2011.md:34` [Timeline] Its Figure 1 gives 2,315 Metropolitan Police crimes from Monday 07:30 to Tuesday 07:29, out of 3,461 for the Met over all five days ([[home-office-2011-disorder-overview]], p. 8).
- **T2** `581 greater`, via direct: `cases/physical/london-riots-2011.md:35` [Timeline] All 581 Greater Manchester crimes fall on Tuesday into Wednesday morning, per Figure 1 ([[home-office-2011-disorder-overview]], pp. 7-8).
- **T2** `4681 disorder`, via direct: `cases/physical/london-riots-2011.md:38` [Timeline] Data from 19 forces cover 4,105 arrests; all forces in England and Wales had reported 4,681 disorder arrests by 29 September 2011 ([[home-office-2011-disorder-overview]], p. 3).
- **T2** `3960 people`, via direct: `cases/physical/london-riots-2011.md:38` [Timeline] The ten main forces had arrested 3,960 people by 12 September 2011 ([[home-office-2011-disorder-overview]], pp. 4, 15).
- **T2** `1984 people`, `28 percent`, via direct: `cases/physical/london-riots-2011.md:39` [Timeline] Per the Home Office report, summarising Ministry of Justice data, 1,984 people had appeared in court, and 28% of them had been convicted and sentenced ([[home-office-2011-disorder-overview]], pp. 5, 19).
- **T2** `337`, via direct: `cases/physical/london-riots-2011.md:61` [Mechanisms that fired] "Gangs": per the Home Office report, 13% of arrestees (417) were recorded as gang-affiliated, 19% (337) in London, and most forces judged that gang members, where involved, did not play a pivotal role ([[home-office-2011-disorder-overview]], pp. 5, 18-19).
- **T2** `330`, `2584`, `993`, via direct: `cases/physical/london-riots-2011.md:68` [Strongest counter-account] Per its target table, 6% of recorded crimes (330) were against the police, against 51% (2,584) against commercial premises and 19% (993) against vehicles ([[home-office-2011-disorder-overview]], p. 14).
- **T2** `41 percent`, via direct: `cases/physical/london-riots-2011.md:68` [Strongest counter-account] The official counts put most recorded harm on shops, and arrests lean the same way: 41% of all arrests were for burglary ([[home-office-2011-disorder-overview]], p. 4).
- **T2** `88 percent`, `76 percent`, via direct: `cases/physical/london-riots-2011.md:69` [Strongest counter-account] Per the report, 88% of arrestees in nine forces were already known to the police ([[home-office-2011-disorder-overview]], p. 16), and 76% of those who appeared in court had a previous caution or conviction, 26% with more than ten previous offences ([[home-office-2011-disorder-overview]], p. 5).

### gonzalez-bailon-2021-bots-less-central

Conflicts (10 pairs, 10 groups):
- **T3** sim 0.69; direction less~more (bot)
  - A `frontier/hypothesis-ai-persuasion-attention-cap.md:153` [Why it is plausible] (direct) - Bots were less visible than verified accounts in two events ([[gonzalez-bailon-2021-bots-less-central]]).
  - B `methods/computational-social-science.md:78` [4. Access, bots and sampling] (direct) - [[gonzalez-bailon-2021-bots-less-central]] found verified accounts far more visible than bots in two contentious political events.
- **T3** sim 0.67; direction less~more (visibl)
  - A `frontier/hypothesis-ai-persuasion-attention-cap.md:153` [Why it is plausible] (direct) - Bots were less visible than verified accounts in two events ([[gonzalez-bailon-2021-bots-less-central]]).
  - B `map/7-media-digital-crowds/ai/synthetic-consensus.md:116` [Best counter-evidence] (direct) In two contentious events, verified accounts were far more visible and central than bots ([[gonzalez-bailon-2021-bots-less-central]]).
- **T3** sim 0.62; direction less~more (bot)
  - A `ledger/claims/troll-farms-shift-opinion.md:100` [Why this grade] (direct) - [[gonzalez-bailon-2021-bots-less-central]] found bots less visible than verified accounts in two protest events.
  - B `methods/computational-social-science.md:78` [4. Access, bots and sampling] (direct) - [[gonzalez-bailon-2021-bots-less-central]] found verified accounts far more visible than bots in two contentious political events.
- **T3** sim 0.61; direction less~more (visibl)
  - A `ledger/claims/troll-farms-shift-opinion.md:100` [Why this grade] (direct) - [[gonzalez-bailon-2021-bots-less-central]] found bots less visible than verified accounts in two protest events.
  - B `map/7-media-digital-crowds/ai/synthetic-consensus.md:116` [Best counter-evidence] (direct) In two contentious events, verified accounts were far more visible and central than bots ([[gonzalez-bailon-2021-bots-less-central]]).
- **T3** sim 0.59; direction less~more (verifi)
  - A `frontier/hypothesis-ai-persuasion-attention-cap.md:153` [Why it is plausible] (direct) - Bots were less visible than verified accounts in two events ([[gonzalez-bailon-2021-bots-less-central]]).
  - B `library/frontier-2020s/gonzalez-bailon-2021-bots-less-central.md:46` [Key findings] (own) - Verified accounts were significantly more visible and central than unverified bots.
- **T3** sim 0.58; direction less~more (bot)
  - A `library/bench/ferrara-2016-rise-social-bots.md:39` [Replication and critique] (direct) On reach: [[gonzalez-bailon-2021-bots-less-central]] found bots less visible than verified accounts in two protest events.
  - B `methods/computational-social-science.md:78` [4. Access, bots and sampling] (direct) - [[gonzalez-bailon-2021-bots-less-central]] found verified accounts far more visible than bots in two contentious political events.
- **T3** sim 0.56; direction less~more (visibl)
  - A `library/bench/ferrara-2016-rise-social-bots.md:39` [Replication and critique] (direct) On reach: [[gonzalez-bailon-2021-bots-less-central]] found bots less visible than verified accounts in two protest events.
  - B `map/7-media-digital-crowds/ai/synthetic-consensus.md:116` [Best counter-evidence] (direct) In two contentious events, verified accounts were far more visible and central than bots ([[gonzalez-bailon-2021-bots-less-central]]).
- **T3** sim 0.54; direction more~less (bot)
  - A `frontier/frontier-generative-ai-and-synthetic-crowds.md:331` [Suspected] (direct) One study of two events: verified accounts were more central than bots, yet bots outdrew ordinary users ([[gonzalez-bailon-2021-bots-less-central]]).
  - B `frontier/hypothesis-ai-persuasion-attention-cap.md:153` [Why it is plausible] (direct) - Bots were less visible than verified accounts in two events ([[gonzalez-bailon-2021-bots-less-central]]).
- **T3** sim 0.54; direction less~more (verifi)
  - A `ledger/claims/troll-farms-shift-opinion.md:100` [Why this grade] (direct) - [[gonzalez-bailon-2021-bots-less-central]] found bots less visible than verified accounts in two protest events.
  - B `library/frontier-2020s/gonzalez-bailon-2021-bots-less-central.md:46` [Key findings] (own) - Verified accounts were significantly more visible and central than unverified bots.
- **T3** sim 0.53; direction less~more (bot)
  - A `frontier/hypothesis-ai-persuasion-attention-cap.md:153` [Why it is plausible] (direct) - Bots were less visible than verified accounts in two events ([[gonzalez-bailon-2021-bots-less-central]]).
  - B `frontier/review.md:748` [6. Synthetic consensus] (direct) Verified accounts were more central than bots in two events, though bots drew more attention than ordinary users ([[gonzalez-bailon-2021-bots-less-central]]).

### liang-2024-seoul-crowd-crush

Conflicts (3 pairs, 1 groups):
- **T5** sim 0.48; figures 9.95 / 0.59 agent; shared 7.57
  - A `cases/physical/itaewon-crush-2022.md:62` [Mechanisms that fired] (name) Liang's density of 7.57 people per square metre on average, 9.95 at most, is a model output, not a measurement.
  - B `frontier/frontier-crowd-safety-and-dynamics.md:202` [Unknown] (direct) The figures in the library belong to single events or models: motion found in Duisburg footage at 8 plus or minus 1 people per square metre ([[gu-2025-collective-oscillations]]), and two model outputs for Seoul: 7.57 people per square metre ([[liang-2024-seoul-crowd-crush]]) and a simulated peak of…
  - same figures in 2 more pair(s): `library/frontier-2020s/liang-2024-seoul-crowd-crush.md:52`, `methods/fieldwork.md:151`

Orphan figures (22):
- **T1** `18:30 time`, via direct: `cases/physical/itaewon-crush-2022.md:123` [Sources] - [[liang-2024-seoul-crowd-crush]]: device data, call log and police actions, 18:30 driveway decision, times, modelled density, the panic claim.
- **T2** `380 percent`, `650 percent`, `38000 visitor`, via direct: `cases/physical/itaewon-crush-2022.md:35` [Timeline] Per Liang, by the time of the incident the population had risen 380% in one monitored area and 650% in another above their October averages ([[liang-2024-seoul-crowd-crush]], section "An empirical report of the disaster", para 3), and over 38,000 visitors were held in the neighbourhood, more than t…
- **T2** `20:09 time`, via direct: `cases/physical/itaewon-crush-2022.md:37` [Timeline] A call at 20:09 reports pushing, falls and injuries ([[liang-2024-seoul-crowd-crush]], section "An empirical report of the disaster", para 5 and list items 1-2).
- **T2** `21:34 time`, via direct: `cases/physical/itaewon-crush-2022.md:38` [Timeline] Per Liang, fifty personnel are sent to police stations after the third call, officers go to the Itaewon Station exits after the sixth and eighth, and at 21:34 twenty military police officers are deployed to manage traffic ([[liang-2024-seoul-crowd-crush]], section "An empirical report of the disast…
- **T2** `22:15 time`, via direct: `cases/physical/itaewon-crush-2022.md:39` [Timeline] Liang gives 22:15 for the incident and for the first report of about 10 people crushed, received by the Seoul Emergency Operations Center ([[liang-2024-seoul-crowd-crush]], section "An empirical report of the disaster", para 5 and list item 3).
- **T2** `300 victim`, `18.24 square`, via direct: `cases/physical/itaewon-crush-2022.md:39` [Timeline] Per Liang, relaying an official report, over 300 victims were packed into 18.24 square metres of the alley ([[liang-2024-seoul-crowd-crush]], section "Scenario setup", para 1).
- **T2** `22:18 time`, `22:28 time`, via direct: `cases/physical/itaewon-crush-2022.md:40` [Timeline] Per Liang, the Yongsan police chief orders all available personnel to the scene at 22:18, and the first emergency rescue team arrives at 22:28 ([[liang-2024-seoul-crowd-crush]], section "An empirical report of the disaster", para 5 and list item 3).
- **T2** `18:30 time`, via direct: `cases/physical/itaewon-crush-2022.md:50` [Who moved first] Per Liang, they expected a larger crowd but planned for enforcement, and from 18:30 they let the crowd onto the south-street driveways, which fed the alley ([[liang-2024-seoul-crowd-crush]], section "An empirical report of the disaster", para 4).
- **T2** `21:34 time`, via direct: `cases/physical/itaewon-crush-2022.md:54` [Who moved first] Per Liang, deployments went to police stations, station exits and traffic after the third, sixth and eighth calls and at 21:34 ([[liang-2024-seoul-crowd-crush]], section "An empirical report of the disaster", para 5).
- **T2** `22:18 time`, `22:15 time`, via direct: `cases/physical/itaewon-crush-2022.md:54` [Who moved first] The order to send all personnel to the scene came at 22:18, after the 22:15 incident and first crush report ([[liang-2024-seoul-crowd-crush]], section "An empirical report of the disaster", para 5 and list item 3).
- **T2** `22:28 time`, via direct: `cases/physical/itaewon-crush-2022.md:56` [Who moved first] Per Liang, the first rescue team arrived at 22:28 ([[liang-2024-seoul-crowd-crush]], section "An empirical report of the disaster", list item 3).
- **T2** `20:09 time`, via direct: `cases/physical/itaewon-crush-2022.md:80` [Strongest counter-account] They read the 20:09 call about pushing and falls as panic reaching a high level ([[liang-2024-seoul-crowd-crush]], section "An empirical report of the disaster", list item 2).
- **T2** `18:30 time`, via direct: `cases/physical/itaewon-crush-2022.md:80` [Strongest counter-account] Where it agrees: Liang puts the large crowd and the head-on flows first, names the flawed 18:30 driveway decision and the enforcement-only plan as contributors, and says the authorities failed to respond to the calls ([[liang-2024-seoul-crowd-crush]], section "An empirical report of the disaster", …
- **T3** `22:28 time`, `59 minute`, via name: `cases/physical/itaewon-crush-2022.md:41` [Timeline] Liang's 22:28 is the first team's arrival; Choi's 59 minutes is a median over patients.
- **T3** `3.5 hour`, via name: `cases/physical/itaewon-crush-2022.md:64` [Mechanisms that fired] The device data and the call window of more than 3.5 hours, from 18:34 to 22:11 per Liang, fit that.
- **T3** `18:30 time`, via name: `cases/physical/itaewon-crush-2022.md:64` [Mechanisms that fired] The 18:30 driveway decision, per Liang, raised inflow on the south side.

### sec-2021-gamestop-staff-report

Conflicts (3 pairs, 2 groups):
- **T1** sim 0.67; figures 9220 / 10000 early; not in source note: a:9220
  - A `cases/markets/gamestop-2021.md:96` [Who moved first] (direct) Individual accounts surged first: per the SEC staff report, unique accounts trading GME rose from 9,220 to 60,515 on 13 January ([[sec-2021-gamestop-staff-report]], p. 20, note 60).
  - B `library/frontier-2020s/sec-2021-gamestop-staff-report.md:31` [Key findings] (own) - Accounts: unique accounts trading GME per day rose from under 10,000 early in January to nearly 900,000 by 27 January.
  - same figures in 1 more pair(s): `cases/markets/gamestop-2021.md:83`
- **T2** sim 0.35; figures 43 dollar / 144000000 share; 43 dollar / 7000000; 72 dollar / 144000000 share; not in source note: a:197200000 share, a:43 dollar, a:72 dollar
  - A `cases/markets/gamestop-2021.md:85` [Timeline] (direct) Per the SEC staff report, the price rose from 43 to 72 dollars in about three hours, and 197.2 million shares traded, the month's highest volume ([[sec-2021-gamestop-staff-report]], pp. 18-19).
  - B `library/frontier-2020s/sec-2021-gamestop-staff-report.md:30` [Key findings] (own) - Volume: about 144 million shares on 13 January, against about 7 million the day before.

Orphan figures (13):
- **T2** `109.26 percent`, via direct: `cases/markets/gamestop-2021.md:79` [Timeline] The same report gives short interest, measured there against shares outstanding, at a high of 109.26% on 31 December 2020 ([[sec-2021-gamestop-staff-report]], pp. 24-25).
- **T2** `20.65 dollar`, `17 percent`, via direct: `cases/markets/gamestop-2021.md:82` [Timeline] Per the SEC staff report, media attention rose with the announcement that an activist investor would join the GameStop board, and GME reached an intraday high of 20.65 dollars, about 17% above the prior close ([[sec-2021-gamestop-staff-report]], p. 18).
- **T2** `9220`, `60515`, via direct: `cases/markets/gamestop-2021.md:83` [Timeline] The same report counts unique accounts trading GME rising from 9,220 to 60,515 that day ([[sec-2021-gamestop-staff-report]], p. 20, note 60).
- **T2** `43 dollar`, `72 dollar`, `197200000 share`, via direct: `cases/markets/gamestop-2021.md:85` [Timeline] Per the SEC staff report, the price rose from 43 to 72 dollars in about three hours, and 197.2 million shares traded, the month's highest volume ([[sec-2021-gamestop-staff-report]], pp. 18-19).
- **T2** `6900000000 dollar`, `36 member`, via direct: `cases/markets/gamestop-2021.md:86` [Timeline] The same report says the clearing corporation (NSCC) made intraday margin calls of 6.9 billion dollars on 36 members that day ([[sec-2021-gamestop-staff-report]], p. 31).
- **T2** `100 dollar`, via direct: `cases/markets/gamestop-2021.md:90` [Timeline] Per the SEC staff report, GME was below 100 dollars by 3 February and reached a low of 40.59 dollars by 19 February ([[sec-2021-gamestop-staff-report]], p. 21).
- **T2** `9220`, `60515`, via direct: `cases/markets/gamestop-2021.md:96` [Who moved first] Individual accounts surged first: per the SEC staff report, unique accounts trading GME rose from 9,220 to 60,515 on 13 January ([[sec-2021-gamestop-staff-report]], p. 20, note 60).

### pew-2012-viral-kony-video

Conflicts (3 pairs, 3 groups):
- **T1** sim 0.51; figures 77 percent / 66 percent; shared 17; not in source note: a:77 percent
  - A `cases/digital/kony-2012.md:33` [Timeline] (direct) In the first two days, per Pew, 77% was supportive and 7% skeptical or negative; the skeptical share rose to 17% from 7 March, when volume picked up ([[pew-2012-viral-kony-video]], para 14).
  - B `library/bench/pew-2012-viral-kony-video.md:38` [Key findings] (own) From 5 to 12 March, 66% supported the campaign, 17% were skeptical or negative, 16% neutral.
- **T4** sim 0.58; figures 23 percent / 27 percent; shared 58
  - A `cases/digital/kony-2012.md:54` [Mechanisms that fired] (direct) Per Pew, 58% of adults aged 18 to 29 had heard of the video and 23% had watched it ([[pew-2012-viral-kony-video]], para 4; para 9).
  - B `library/bench/pew-2012-viral-kony-video.md:41` [Key findings] (own) - 58% of adults aged 18-29 had heard of the video and 40% had heard a lot; 27% first heard through social media.
- **T6** sim 0.73; negated: open
  - A `cases/digital/kony-2012.md:104` [Sources] (carried) Full report page; methodology page opened at review.
  - B `library/bench/pew-2012-viral-kony-video.md:32` [Method] (own) The opened page gives no sample size; the methodology page was not opened.

Orphan figures (7):
- **T1** `814 adult`, `4 point`, `5400000 tweet`, via direct: `cases/digital/kony-2012.md:40` [Timeline] Pew's methodology page gives the survey as telephone interviews with 814 adults on 9 to 11 March 2012, margin of error 4.0 percentage points, and says the tweet-tone coding covered more than 5.4 million tweets matched by keyword for 5 to 12 March; the report page itself says nearly 5 million tweets…
- **T2** `77 percent`, `7 percent`, via direct: `cases/digital/kony-2012.md:33` [Timeline] In the first two days, per Pew, 77% was supportive and 7% skeptical or negative; the skeptical share rose to 17% from 7 March, when volume picked up ([[pew-2012-viral-kony-video]], para 14).
- **T2** `47 percent`, `65`, via direct: `cases/digital/kony-2012.md:60` [Mechanisms that fired] Coverage carried the story to people who never saw it in a feed, which the Pew age split shows: per Pew, 47% of adults 65 and older first heard of it from traditional sources and 5% from the internet ([[pew-2012-viral-kony-video]], para 6).

### gerlach-2021-loveparade-ursachen

Conflicts (6 pairs, 5 groups):
- **T1** sim 0.50; figures 15 minute / 14 minute; shared 16:45; not in source note: b:14 minute
  - A `frontier/hypothesis-oscillation-onset-warning.md:117` [What is already tested] (carried) So the first visible waves came 7 to 15 minutes before the earliest pile time, depending on which onset is used (this file's arithmetic: 16:38 and 16:30 against 16:45).
  - B `frontier/hypothesis-warning-to-stop-interval.md:224` [Rival explanations] (carried) That is 14 to 18 minutes before the pile formed at 16:45 to 16:49 (this file's arithmetic from the same section, p. 28).
  - same figures in 1 more pair(s): `library/frontier-2020s/gerlach-2021-loveparade-ursachen.md:118`
- **T2** sim 0.53; figures 50 minute / 14 minute; shared 16:45; not in source note: b:14 minute
  - A `frontier/hypothesis-oscillation-onset-warning.md:139` [What would count against it] (carried) A detector watching that entry could have fired about 50 minutes before the ramp pile (this file's arithmetic, 15:54 to 16:45).
  - B `frontier/hypothesis-warning-to-stop-interval.md:224` [Rival explanations] (carried) That is 14 to 18 minutes before the pile formed at 16:45 to 16:49 (this file's arithmetic from the same section, p. 28).
- **T3** sim 0.69; shared 15:53, 15:55, 16:55; direction before~after (minut)
  - A `frontier/hypothesis-warning-to-stop-interval.md:178` [What is already tested] (direct) Duisburg 2010 is a different shape: both entries were ordered shut at 15:53 and 15:55, the closures held only 4 and 7 minutes before crowd pressure reopened them, and inflow did not finally stop until about 16:55 at the west entry and about 17:10 at the east entry (…
  - B `frontier/review.md:810` [9. Crowd safety and dynamics (brief)] (direct) Duisburg 2010: the stop came early and could not be held; both entries were ordered shut at 15:53 and 15:55, crowd pressure reopened them after 4 and 7 minutes, and the west entry then stayed open from 16:02 to 16:55, after the pile had formed at 16:45 to 16:49 ([[gerlach-2021-loveparade-ursachen]]…
- **T3** sim 0.65; shared 15:53, 15:55, 16:55; direction after~before (minut)
  - A `frontier/frontier-crowd-safety-and-dynamics.md:179` [Shown] (direct) There the stop came early and could not be held: both entries were ordered shut at 15:53 and 15:55, crowd pressure reopened them after 4 and 7 minutes, and the west entry then stayed open from 16:02 to 16:55, after the pile had formed at 16:45 to 16:49 ([[gerlach-2021-loveparade-ursachen]], Key fin…
  - B `frontier/hypothesis-warning-to-stop-interval.md:178` [What is already tested] (direct) Duisburg 2010 is a different shape: both entries were ordered shut at 15:53 and 15:55, the closures held only 4 and 7 minutes before crowd pressure reopened them, and inflow did not finally stop until about 16:55 at the west entry and about 17:10 at the east entry (…
- **T5** sim 0.38; figures 22 people / 584 people; shared 21
  - A `frontier/hypothesis-oscillation-onset-warning.md:139` [What would count against it] (direct) On the east-entry camera, waves recurred in the inflow from 15:54, at times pushing fence panels over; 22 people were injured at the two entries together, some perhaps from the crush in front of them ([[gerlach-2021-loveparade-ursachen]], section Key findings, pp. 25, 41, 73; all 21 deaths were on …
  - B `library/frontier-2020s/gerlach-2021-loveparade-ursachen.md:111` [Key findings] (own) - All 21 fatal injuries occurred on the east ramp near the narrow stairs; 584 people are reported injured on the east ramp (p. 28).

Orphan figures (4):
- **T2** `12:00 time`, via direct: `cases/physical/love-parade-2010.md:34` [Timeline] Per Gerlach, the event started about one hour late, and when the entries opened shortly after 12:00 many people were already waiting in front of them ([[gerlach-2021-loveparade-ursachen]], p. 13).
- **T2** `10.6 m`, via direct: `cases/physical/love-parade-2010.md:64` [Mechanisms that fired] Here arrivals and leavers shared the east ramp, which fence elements narrowed to about 10.60 m per Gerlach ([[gerlach-2021-loveparade-ursachen]], p. 28).
- **T2** `14 minute`, via direct: `cases/physical/love-parade-2010.md:64` [Mechanisms that fired] It did: per Gerlach's times, waves peaked 14 to 19 minutes after the fences opened at 16:31 ([[gerlach-2021-loveparade-ursachen]], pp. 22, 28).
- **T2** `25000 people`, via direct: `cases/physical/love-parade-2010.md:64` [Mechanisms that fired] Gerlach reconstructs hourly inflow, for example about 25,000 people between 16:00 and 17:00 ([[gerlach-2021-loveparade-ursachen]], p. 112).

### ireland-2026-science-versus-scientists-trust

Conflicts (10 pairs, 10 groups):
- **T1** sim 0.34; figures 55 / 67 country; not in source note: a:55
  - A `frontier/hypothesis-science-trust-fall-is-partisan.md:327` [Proposed test] (carried) The risk is the index: probability surveys with party preference and approval of pandemic handling may exist for fewer than 55 of the 95 same-mode countries, most of which are low- and middle-income and interviewed face to face.
  - B `library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md:160` [Key findings] (own) Across the 67 countries interviewed in person, mainly low- and middle-income, the science item lost 4.8 points of strong trust (2.9 to 6.7).
- **T4** sim 0.36; figures 5.6 point / 4.8 point; 6 point / 4.8 point
  - A `frontier/hypothesis-science-trust-fall-is-partisan.md:288` [What is already tested] (carried) In the same preprint, telephone interviews went with about 5.6 to 6 points more strong trust in science and no detectable change for scientists.
  - B `library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md:160` [Key findings] (own) Across the 67 countries interviewed in person, mainly low- and middle-income, the science item lost 4.8 points of strong trust (2.9 to 6.7).
- **T4** sim 0.33; figures 4.2 point / 3.8 point
  - A `frontier/hypothesis-science-trust-fall-is-partisan.md:325` [Proposed test] (name) (ii) An average change of +1.8 points among the countries analysed, the 95-country figure; if the indexed set leans to the telephone countries, where strong trust in scientists rose 4.2 points (Ireland note, section Key findings), condition (2) becomes harder.
  - B `library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md:157` [Key findings] (own) - In 2018 science led scientists on strong trust by 3.8 points.
- **T4** sim 0.33; figures 34 percent / 33.3 percent; 34 percent / 35.9 percent; 30 percent / 33.3 percent
  - A `frontier/review.md:797` [8. Trust migration, from institutions to in-groups] (carried) One unreviewed preprint on same-mode Wellcome Global Monitor data: in the average country the share with strong trust in science dropped from 34% to 30%, and strong trust in scientists rose 1.8 points.
  - B `library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md:164` [Key findings] (own) Without China, strong trust in scientists went from 33.3% in 2018 to 35.9% in 2025 rather than falling.
- **T5** sim 0.54; figures 5.6 point / 3.8 point; 6 point / 3.8 point
  - A `frontier/hypothesis-science-trust-fall-is-partisan.md:288` [What is already tested] (carried) In the same preprint, telephone interviews went with about 5.6 to 6 points more strong trust in science and no detectable change for scientists.
  - B `library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md:157` [Key findings] (own) - In 2018 science led scientists on strong trust by 3.8 points.
- **T5** sim 0.51; figures 1.8 point / 3.8 point
  - A `frontier/review.md:797` [8. Trust migration, from institutions to in-groups] (carried) One unreviewed preprint on same-mode Wellcome Global Monitor data: in the average country the share with strong trust in science dropped from 34% to 30%, and strong trust in scientists rose 1.8 points.
  - B `library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md:157` [Key findings] (own) - In 2018 science led scientists on strong trust by 3.8 points.
- **T6** sim 0.90; negated: detectabl
  - A `frontier/frontier-pandemic-collective-behaviour.md:273` [Suspected] (carried) Telephone interviews went with about 6 more points of strong trust in science and nothing detectable for scientists.
  - B `frontier/hypothesis-science-trust-fall-is-partisan.md:288` [What is already tested] (carried) In the same preprint, telephone interviews went with about 5.6 to 6 points more strong trust in science and no detectable change for scientists.
- **T6** sim 0.84; negated: detectabl
  - A `frontier/frontier-pandemic-collective-behaviour.md:273` [Suspected] (carried) Telephone interviews went with about 6 more points of strong trust in science and nothing detectable for scientists.
  - B `library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md:163` [Key findings] (own) - Telephone interviewing went with about 5.6 to 6 points more strong trust in science and no detectable change for scientists (abstract; Results, The telephone protocol).
- **T6** sim 0.84; negated: region
  - A `frontier/hypothesis-science-trust-fall-is-partisan.md:295` [What is already tested] (carried) Of the seven, only excess deaths and electoral democracy had resolved estimates, and both lost them once six region terms were added.
  - B `library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md:177` [Key findings] (own) - Only excess deaths and electoral democracy were resolved, and neither survived the region terms.
- **T6** sim 0.71; negated: region
  - A `frontier/hypothesis-science-trust-fall-is-partisan.md:333` [Rival explanations] (direct) In the preprint, region terms absorbed both country measures that were resolved, excess deaths and electoral democracy, and leaving out one region at a time moved some estimates ([[ireland-2026-science-versus-scientists-trust]], section Key findings; Table S22).
  - B `library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md:177` [Key findings] (own) - Only excess deaths and electoral democracy were resolved, and neither survived the region terms.

Orphan figures (1):
- **T3** `55`, via carried: `frontier/hypothesis-science-trust-fall-is-partisan.md:327` [Proposed test] The risk is the index: probability surveys with party preference and approval of pandemic handling may exist for fewer than 55 of the 95 same-mode countries, most of which are low- and middle-income and interviewed face to face.

### madestam-2013-tea-party-protests

Conflicts (3 pairs, 3 groups):
- **T2** sim 0.51; figures 20 percent / 51 percent; 25 percent / 51 percent; not in source note: a:20 percent, a:25 percent
  - A `cases/movements/tea-party-2009.md:70` [Mechanisms that fired] (direct) Per the study, rain on Tax Day cut coverage that week by about one article per newspaper, 20% to 25% of the mean, and coverage before the rallies showed no rain effect ([[madestam-2013-tea-party-protests]], p. 22).
  - B `library/bench/madestam-2013-tea-party-protests.md:38` [Key findings] (own) - Rain cut rally size by about 51% (mean of sources) to 58% (highest source).
- **T2** sim 0.41; figures 2.7 extra / 12; 5500000 extra / 12; not in source note: a:2.7 extra, a:5500000 extra
  - A `cases/movements/tea-party-2009.md:86` [Rival explanations] (direct) The study's rough national estimate is 2.7 to 5.5 million extra Republican House votes from the protests, a figure it says rests on its assumptions ([[madestam-2013-tea-party-protests]], p. 26).
  - B `library/bench/madestam-2013-tea-party-protests.md:40` [Key findings] (own) - Each extra protester is linked to about 12 more Republican votes.
- **T4** sim 0.30; figures 542 rally / 500 rally; shared 440000, 810000
  - A `cases/movements/tea-party-2009.md:44` [Timeline] (direct) The study's dataset holds 542 rallies, and it puts attendance at roughly 440,000 to 810,000 people, drawn from three counts: Tea Party self-reports, the New York Times and the IREHR think tank ([[madestam-2013-tea-party-protests]], p. 9).
  - B `library/bench/madestam-2013-tea-party-protests.md:37` [Key findings] (own) - Turnout that day: roughly 440,000 to 810,000 people at more than 500 rallies.

Orphan figures (9):
- **T2** `150000 profile`, via direct: `cases/movements/tea-party-2009.md:49` [Timeline] Date of the IREHR count of Tea Party social-network profiles that the study uses to measure local organisers; the study gives about 150,000 profiles nationwide in 2010 ([[madestam-2013-tea-party-protests]], p. 10; p. 20).
- **T2** `16 percent`, `14 percent`, via direct: `cases/movements/tea-party-2009.md:66` [Mechanisms that fired] One measured resource ran the other way: per the study, rain-free rallies raised later donations to the Tea Party Express PAC by about 16% in 2009 and 14% in 2010 ([[madestam-2013-tea-party-protests]], p. 21).
- **T2** `6 point`, `45 percent`, via direct: `cases/movements/tea-party-2009.md:68` [Mechanisms that fired] Per the study, in a survey taken about two weeks before Election Day 2010, respondents in rain-free districts were about 6 percentage points more likely to strongly support the movement, about 45% above a sample mean of 12.0% ([[madestam-2013-tea-party-protests]], p. 23).
- **T2** `40000`, `255 local`, via direct: `cases/movements/tea-party-2009.md:70` [Mechanisms that fired] The study measured about 40,000 "Tea Party" articles in 255 local newspapers from January 2009 to June 2010 ([[madestam-2013-tea-party-protests]], p. 10).
- **T2** `20 percent`, `25 percent`, via direct: `cases/movements/tea-party-2009.md:70` [Mechanisms that fired] Per the study, rain on Tax Day cut coverage that week by about one article per newspaper, 20% to 25% of the mean, and coverage before the rallies showed no rain effect ([[madestam-2013-tea-party-protests]], p. 22).

### hackenburg-2026-ai-out-persuades-experts

Conflicts (6 pairs, 2 groups):
- **T2** sim 0.39; figures 10 month / 4.5 month; not in source note: b:4.5 month
  - A `frontier/hypothesis-ai-persuasion-edge-fades.md:239` [Why it is plausible] (direct) At the expert study's follow-up 5 to 10 months later, which was added after the fact, most of the effect was gone for AI and humans alike ([[hackenburg-2026-ai-out-persuades-experts]], Key findings; SI 4.34, Table S64); [[ai-persuasion]] (contested) carries the same figures.
  - B `frontier/review.md:734` [5. AI persuasion] (direct) Small choices over a study bonus are Suspected above, including the persuadee's own 1-pound bonus; that one was measured once more, about 4.5 months later, in a follow-up added after the fact, and AI's effect on giving was no longer detectable ([[hackenburg-2026-ai-out-persuades-experts]], Key find…
  - same figures in 3 more pair(s): `frontier/frontier-generative-ai-and-synthetic-crowds.md:349`, `frontier/review.md:722`, `map/7-media-digital-crowds/ai/ai-persuasion.md:240`
- **T4** sim 0.48; figures 6.18 / 7.3
  - A `frontier/frontier-generative-ai-and-synthetic-crowds.md:350` [Unknown] (carried) On a second conversation about an issue already discussed, AI's lead over the pooled human persuaders was +4.66 points, against +6.18 in first conversations; the difference, -1.51 points (-4.09 to +1.06), was not significant (same note, Key findings; SI 4.2, Table S10).
  - B `map/7-media-digital-crowds/ai/ai-persuasion.md:212` [Evidence] (carried) In a follow-up that was not preregistered, 5 to 10 months later, AI's effect on attitudes fell from 12.9 to 1.9 points and the human persuaders' from 7.3 to 0.4, so AI's lead shrank from 5.7 to 1.5 points (95% interval 0.5 to 2.4) (same note, Key findings; SI 4.34, Table S64).
  - same figures in 1 more pair(s): `frontier/review.md:723`

Orphan figures (4):
- **T1** `4.5 month`, via direct: `frontier/frontier-generative-ai-and-synthetic-crowds.md:349` [Unknown] One of them used the persuadee's own 1-pound study bonus and was measured again once, about 4.5 months later, when AI's effect on giving was no longer detectable ([[hackenburg-2026-ai-out-persuades-experts]], Key findings; SI 4.34, Table S66; an unregistered follow-up).
- **T1** `4.5 month`, via direct: `frontier/review.md:728` [5. AI persuasion] AI also beat professional canvassers on giving from the persuadee's own 1-pound study bonus, by 14.7 points of the bonus, in a study with no formal registration; about 4.5 months later, AI's effect on giving was no longer detectable ([[hackenburg-2026-ai-out-persuades-experts]], Key findings; SI 4.…
- **T1** `4.5 month`, via direct: `frontier/review.md:734` [5. AI persuasion] Small choices over a study bonus are Suspected above, including the persuadee's own 1-pound bonus; that one was measured once more, about 4.5 months later, in a follow-up added after the fact, and AI's effect on giving was no longer detectable ([[hackenburg-2026-ai-out-persuades-experts]], Key find…
- **T1** `4.5 month`, via direct: `map/7-media-digital-crowds/ai/ai-persuasion.md:200` [Boundary conditions] 5 to 10 months: a follow-up, not preregistered, found most of the effect on attitudes gone ([[hackenburg-2026-ai-out-persuades-experts]], Key findings; SI 4.34, Tables S63 and S64); the same follow-up asked for a new donation choice about 4.5 months after the donation study (see Real example).

### atkisson-2012-prestige-arrowheads

Conflicts (5 pairs, 5 groups):
- **T3** sim 0.96; direction more~less (cue)
  - A `map/5-judgment-uncertainty/cultural-learning/payoff-biased-learning.md:57` [Best counter-evidence] (direct) - [[atkisson-2012-prestige-arrowheads]]: participants used a prestige cue as much as a success cue although the success cue was the more useful one in that task.
  - B `map/5-judgment-uncertainty/cultural-learning/prestige-bias.md:55` [Best counter-evidence] (direct) - [[atkisson-2012-prestige-arrowheads]]: participants used the prestige cue as much as the success cue although prestige was the less useful cue in that task.
- **T3** sim 0.81; direction less~more (cue)
  - A `library/bench/atkisson-2012-prestige-arrowheads.md:36` [Key findings] (own) - They used prestige information as much as success information, although prestige was the less useful cue in this task.
  - B `map/5-judgment-uncertainty/cultural-learning/payoff-biased-learning.md:57` [Best counter-evidence] (direct) - [[atkisson-2012-prestige-arrowheads]]: participants used a prestige cue as much as a success cue although the success cue was the more useful one in that task.
- **T3** sim 0.71; direction less~more (prestig); negated: information, prestig
  - A `library/bench/atkisson-2012-prestige-arrowheads.md:36` [Key findings] (own) - They used prestige information as much as success information, although prestige was the less useful cue in this task.
  - B `map/5-judgment-uncertainty/cultural-learning/payoff-biased-learning.md:68` [Real example] (direct) They used success information, but no more than prestige information, although success was the better guide [[atkisson-2012-prestige-arrowheads]].
- **T3** sim 0.69; direction less~more (cue)
  - A `ledger/claims/conformist-and-prestige-biased-learning.md:34` [Why this grade] (carried) People copied prestigious models and used prestige as much as success information, although prestige was the less useful cue there.
  - B `map/5-judgment-uncertainty/cultural-learning/payoff-biased-learning.md:57` [Best counter-evidence] (direct) - [[atkisson-2012-prestige-arrowheads]]: participants used a prestige cue as much as a success cue although the success cue was the more useful one in that task.
- **T3** sim 0.59; direction less~more (prestig)
  - A `ledger/claims/conformist-and-prestige-biased-learning.md:34` [Why this grade] (carried) People copied prestigious models and used prestige as much as success information, although prestige was the less useful cue there.
  - B `map/5-judgment-uncertainty/cultural-learning/payoff-biased-learning.md:68` [Real example] (direct) They used success information, but no more than prestige information, although success was the better guide [[atkisson-2012-prestige-arrowheads]].

### ipcc-2020-thematic-study-public-order-events

Conflicts (1 pairs, 1 groups):
- **T2** sim 0.39; figures 1641 complaint / 542 reportable; 1641 complaint / 1099 notifiable; not in source note: a:1641 complaint; derivable: 1641 complaint = 1099+542
  - A `cases/movements/hong-kong-protests-2019.md:64` [Mechanisms that fired] (carried) The 1,641 complaints by February 2020 fit the same view but do not measure it (para 4.15).
  - B `library/frontier-2020s/ipcc-2020-thematic-study-public-order-events.md:43` [Key findings] (own) - By 29 February 2020 there were 542 reportable and 1,099 notifiable complaints.

Orphan figures (12):
- **T2** `12000 without`, `130000 without`, `5200`, `22800`, via direct: `cases/movements/hong-kong-protests-2019.md:34` [Timeline] The IPCC study gives estimates of 12,000 and 130,000 without naming who made them, and police peak counts of 5,200 and 22,800 ([[ipcc-2020-thematic-study-public-order-events]], para 4.5).
- **T2** `23:07 time`, via direct: `cases/movements/hong-kong-protests-2019.md:35` [Timeline] Per the IPCC study, at 23:07 the government announced the second reading debate for 12 June, and around midnight clashes broke out at the legislature ([[ipcc-2020-thematic-study-public-order-events]], paras 4.18, 4.19).
- **T2** `15:30 time`, via direct: `cases/movements/hong-kong-protests-2019.md:36` [Timeline] Per the IPCC study, the police declared a riot at 15:30 and fired 240 rounds of tear gas that day ([[ipcc-2020-thematic-study-public-order-events]], para 4.24).
- **T2** `9597 round`, `59.3 percent`, via direct: `cases/movements/hong-kong-protests-2019.md:41` [Timeline] Per the IPCC study, police used 9,597 rounds of tear gas that month, 59.3% of the total the study reports ([[ipcc-2020-thematic-study-public-order-events]], para 4.171).
- **T2** `85 percent`, via direct: `cases/movements/hong-kong-protests-2019.md:42` [Timeline] Per the IPCC study, the pan-democratic camp won 85% of contested seats, and protest intensity generally dropped afterwards ([[ipcc-2020-thematic-study-public-order-events]], para 4.208).
- **T2** `61`, via direct: `cases/movements/hong-kong-protests-2019.md:44` [Timeline] Per the IPCC study, over 590 officers injured, 61 of them hospitalised; 19 live rounds fired in 12 instances, injuring three people ([[ipcc-2020-thematic-study-public-order-events]], para 4.279; para 16.24).
- **T2** `15:00 time`, via direct: `cases/movements/hong-kong-protests-2019.md:55` [Who moved first] The IPCC study's order: before 9 June, online messages urged people to throw objects; around midnight on 9 June protesters charged the police line and police answered with batons and pepper spray; on 12 June, after an online deadline of 15:00 passed, a few hundred protesters pushed barriers and thr…
- **T4** `1641` (= 1099+542), via direct: `cases/movements/hong-kong-protests-2019.md:43` [Timeline] Per the IPCC study: 7,613 arrests; 542 reportable and 1,099 notifiable complaints, 1,641 in total ([[ipcc-2020-thematic-study-public-order-events]], para 4.15; para 16.26; para 16.37).

### jaidka-2026-elite-effect

Conflicts (2 pairs, 2 groups):
- **T4** sim 0.36; figures 6 point / 6.79 point
  - A `frontier/frontier-misinformation-and-correction.md:257` [Unknown] (direct) When posts by political elites were hidden on X for about four weeks, the low-credibility share of viewed posts fell by about 6 percentage points (5.92 and 5.75 in the two arms), so other accounts did not refill that share in full ([[jaidka-2026-elite-effect]], Key findings).
  - B `library/frontier-2020s/jaidka-2026-elite-effect.md:64` [Key findings] (own) - Resharing: the share of reshared low-credibility posts fell by 6.79 points under Blocking (p = .002); the 3.44-point fall under Scrubbing was not significant (p = .122).
- **T5** sim 0.51; figures 6 point / 14 point
  - A `frontier/frontier-misinformation-and-correction.md:257` [Unknown] (direct) When posts by political elites were hidden on X for about four weeks, the low-credibility share of viewed posts fell by about 6 percentage points (5.92 and 5.75 in the two arms), so other accounts did not refill that share in full ([[jaidka-2026-elite-effect]], Key findings).
  - B `library/frontier-2020s/jaidka-2026-elite-effect.md:63` [Key findings] (own) The share of viewed partisan posts fell by about 14 points in both arms (13.68 and 14.02).

Orphan figures (5):
- **T1** `15.5`, `91.1 percent`, `88.7 percent`, `100 percent`, `16` (= 15.5/100), via direct: `frontier/hypothesis-superspreader-supply-substitution.md:181` [Why it is plausible] - Weakly for it: on X, treated users were active on the filtering phone client on fewer days than control (medians 16 and 15.5 against 20; [[jaidka-2026-elite-effect]], full text, Table 2, p. 12), though the authors report no significant difference in daily app use between arms (Methods 4.1, p. 12)…

### london-assembly-2006-7-july-review

Orphan figures (15):
- **T2** `08:55 time`, `09:00 time`, via direct: `cases/physical/london-bombings-2005.md:36` [Timeline] Per the review, the first British Transport Police officer reached the Aldgate scene at 8.55 am and the first fire engines arrived there at 9.00 am ([[london-assembly-2006-7-july-review]], paras 2.37, 2.38).
- **T2** `09:12 time`, `09:18 time`, via direct: `cases/physical/london-bombings-2005.md:36` [Timeline] The first ambulance reached Edgware Road at 9.12 am and the first fire engine at 9.18 am ([[london-assembly-2006-7-july-review]], paras 2.45, 2.48).
- **T2** `09:13 time`, `09:19 time`, via direct: `cases/physical/london-bombings-2005.md:36` [Timeline] The first fire engine reached King's Cross at 9.13 am and the first ambulance at 9.19 am ([[london-assembly-2006-7-july-review]], paras 2.53, 2.54).
- **T2** `25 minute`, via direct: `cases/physical/london-bombings-2005.md:38` [Timeline] The review gives 25 minutes to half an hour before help arrived (para 4.4) and, in later paragraphs, half an hour ([[london-assembly-2006-7-july-review]], paras 4.4, 4.7, 5.1).
- **T2** `09:57 time`, via direct: `cases/physical/london-bombings-2005.md:40` [Timeline] Per the review, doctors and trained first-aiders came out of the British Medical Association building beside the bus to care for the injured, and the first ambulance arrived at 9.57 am ([[london-assembly-2006-7-july-review]], paras 2.69, 2.70).
- **T2** `25 minute`, via direct: `cases/physical/london-bombings-2005.md:49` [Who moved first] Behind the first carriage of the Piccadilly Line train, passengers acted before any official reached them: the review records 25 minutes to half an hour with no official contact, during which passengers took charge, reassured each other and tried the doors ([[london-assembly-2006-7-july-review]], p…
- **T2** `09:57 time`, via direct: `cases/physical/london-bombings-2005.md:49` [Who moved first] At Tavistock Square, bystanders moved before the ambulance service: doctors and first-aiders came out of a neighbouring building before the first ambulance at 9.57 am, per the review ([[london-assembly-2006-7-july-review]], paras 2.69, 2.70).
- **T2** `08:55 time`, via direct: `cases/physical/london-bombings-2005.md:51` [Who moved first] Officials reached some stations within minutes, per the review: a British Transport Police officer at Aldgate at 8.55 am ([[london-assembly-2006-7-july-review]], para 2.38).
- **T2** `25 minute`, via direct: `cases/physical/london-bombings-2005.md:59` [Mechanisms that fired] The Piccadilly Line testimony fits: passengers organised themselves for 25 minutes to half an hour, per the review ([[london-assembly-2006-7-july-review]], paras 4.4 to 4.7).
- **T2** `100 member`, via direct: `cases/physical/london-bombings-2005.md:59` [Mechanisms that fired] Some survivors of the Piccadilly Line train founded a survivors' group, King's Cross United, with about 100 members when the review was written, and its founders described members still supporting one another months after the attack ([[london-assembly-2006-7-july-review]], paras 10.19 to 10.23).
- **T2** `10 cm`, via direct: `cases/physical/london-bombings-2005.md:82` [Rival explanations] The rear Piccadilly carriages could not be left through the doors: the tunnel wall was 10 cm away, per the review ([[london-assembly-2006-7-july-review]], para 4.7).
- **T2** `25 minute`, via direct: `cases/physical/london-bombings-2005.md:96` [What stayed unpredictable] The review's 25 minutes to half an hour is known only afterwards, for one train ([[london-assembly-2006-7-july-review]], paras 4.4, 4.7).

### hillsborough-independent-panel-2012-report

Conflicts (1 pairs, 1 groups):
- **T2** sim 0.33; figures 1000 / 96 death; 1100 / 96 death; not in source note: a:1000, a:1100
  - A `cases/physical/hillsborough-1989.md:55` [Who moved first] (direct) Pen capacities were 1,000 and 1,100, but the distribution between pens was not recorded, per the panel ([[hillsborough-independent-panel-2012-report]], p. 35, para 1.61).
  - B `ledger/claims/crowd-crushes-come-from-density-not-panic.md:98` [Why this grade] (direct) - [[hillsborough-independent-panel-2012-report]] traced the 96 deaths to overcrowded pens and failed crowd management.

Orphan figures (10):
- **T2** `24256 fan`, `23 turnstile`, `10100 terrace`, via direct: `cases/physical/hillsborough-1989.md:37` [Timeline] Per the panel, 24,256 fans converge on 23 turnstiles at the Leppings Lane end, and the 10,100 terrace ticket-holders queue at seven of them ([[hillsborough-independent-panel-2012-report]], p. 35, para 1.59).
- **T2** `03:06 time`, via direct: `cases/physical/hillsborough-1989.md:40` [Timeline] The panel elsewhere gives the stop as 3.06pm ([[hillsborough-independent-panel-2012-report]], p. 134, para 2.4.32).
- **T2** `02:52 time`, via direct: `cases/physical/hillsborough-1989.md:40` [Timeline] A barrier in pen 3 breaks; Taylor placed its collapse after 2.52pm, as the panel reports ([[hillsborough-independent-panel-2012-report]], p. 3; [[hillsborough-independent-panel-2012-report]], p. 190, para 2.6.58).
- **T2** `1000`, `1100`, via direct: `cases/physical/hillsborough-1989.md:55` [Who moved first] Pen capacities were 1,000 and 1,100, but the distribution between pens was not recorded, per the panel ([[hillsborough-independent-panel-2012-report]], p. 35, para 1.61).
- **T2** `02:47 time`, via direct: `cases/physical/hillsborough-1989.md:58` [Who moved first] Per the panel, the gate was first opened at 2.47pm ([[hillsborough-independent-panel-2012-report]], p. 169, para 2.5.78).
- **T2** `20 minute`, via direct: `cases/physical/hillsborough-1989.md:86` [Strongest counter-account] A senior officer told the same meeting that fans all came in the last 20 minutes, mostly from pubs ([[hillsborough-independent-panel-2012-report]], p. 360, para 2.12.158).
- **T2** `2000 people`, via direct: `cases/physical/hillsborough-1989.md:91` [Strongest counter-account] Sheffield Wednesday told Taylor the disaster happened because Gate C was opened without preparation and about 2,000 people entered full pens; it called every other factor subsidiary ([[hillsborough-independent-panel-2012-report]], p. 192, para 2.6.75).

### aslett-2023-online-search-misinformation

Conflicts (8 pairs, 4 groups):
- **T4** sim 0.58; figures 0.057 / 0.067
  - A `frontier/hypothesis-fresh-falsehood-discernment-gap.md:117` [What is already tested] (carried) Being asked to search raised belief in fresh false articles; in Study 1 by 0.057 in the chance of judging one true (same note, section Key findings).
  - B `library/frontier-2020s/aslett-2023-online-search-misinformation.md:101` [Key findings] (own) - Study 4 (COVID-19, 386 respondents shown one false article each): search raised by 0.067 the chance it was judged true (P = 0.0452, n = 772), described as 20% (Results).
  - same figures in 2 more pair(s): `frontier/frontier-misinformation-and-correction.md:232`, `frontier/review.md:851`
- **T4** sim 0.49; figures 0.057 / 0.071
  - A `frontier/hypothesis-fresh-falsehood-discernment-gap.md:117` [What is already tested] (carried) Being asked to search raised belief in fresh false articles; in Study 1 by 0.057 in the chance of judging one true (same note, section Key findings).
  - B `library/frontier-2020s/aslett-2023-online-search-misinformation.md:95` [Key findings] (own) Search raised by 0.071 the chance that it was judged true (P < 0.0001, n = 2,020), which the authors describe as 22%; the shift on the 7-point scale was 0.24 (P = 0.0004).
  - same figures in 2 more pair(s): `frontier/frontier-misinformation-and-correction.md:232`, `frontier/review.md:851`
- **T4** sim 0.42; figures 61.5 percent / 73 percent
  - A `frontier/review.md:851` [12. Misinformation and correction (brief)] (direct) On fresh articles rated within 72 hours, crowds agreed with fact-checkers only 57.4% to 61.5% of the time, against 72.8% for one fact-checker ([[godel-2021-crowdsourced-fact-checking]]), and searching raised by 0.057 the chance a fresh false article was judged true (…
  - B `library/frontier-2020s/aslett-2023-online-search-misinformation.md:113` [Replication and critique] (own) Further limits: the fact-checker panel did a quick rating, and [[godel-2021-crowdsourced-fact-checking]], from the same pipeline, found fact-checkers agreed with each other's mode only about 73% of the time on low-quality-source articles.
- **T4** sim 0.40; figures 0.057 / 0.066
  - A `frontier/hypothesis-fresh-falsehood-discernment-gap.md:117` [What is already tested] (carried) Being asked to search raised belief in fresh false articles; in Study 1 by 0.057 in the chance of judging one true (same note, section Key findings).
  - B `library/frontier-2020s/aslett-2023-online-search-misinformation.md:96` [Key findings] (own) Search raised the chance of a true rating by 0.066 (P = 0.0018, n = 1,964), described as 18%, and by 0.23 on the 7-point scale (P = 0.0038).

Orphan figures (8):
- **T2** `60 day`, `66 day`, `60 day`, `109 kept`, via direct: `frontier/hypothesis-fresh-falsehood-discernment-gap.md:128` [What is already tested] What the new study adds beyond that reanalysis: the same readers at both ages, so the reader sample and the survey months do not differ between ages; an old age of 60 to 66 days, not 3 to 5 months; truth set at 60 days by fact-checkers with time to research, not by a quick same-day rating; low-qual…
- **T3** `4000 reader`, `60 day` (= 66-6), `66 day` (= 72-6), `60 day` (= 66-6), via name: `frontier/review.md:872` [Hypothesis table] | [[hypothesis-fresh-falsehood-discernment-gap]] | The same readers discern articles under 72 hours old less than half as well as the same pipeline's articles at 60 to 66 days | Step 1, run first: reanalysis of the posted pre-search ratings of Aslett Studies 2 and 3 (different readers at the two ag…

### cftc-sec-2010-flash-crash-findings

Orphan figures (12):
- **T2** `22.5 percent`, `6000000000 us`, `2650000000`, via direct: `cases/markets/flash-crash-2010.md:42` [Timeline] Per the joint report, the Dow was down about 2.5%, the VIX was up 22.5% from the open, and buy-side depth in the E-mini had fallen from nearly 6 billion US dollars in the early morning to 2.65 billion, a 55% decline ([[cftc-sec-2010-flash-crash-findings]], p. 1).
- **T2** `20 percent`, via direct: `cases/markets/flash-crash-2010.md:42` [Timeline] SPY depth fell 20% over the same span, per the same report ([[cftc-sec-2010-flash-crash-findings]], p. 2).
- **T2** `3300 contract`, `2000 contract`, via direct: `cases/markets/flash-crash-2010.md:44` [Timeline] Per the joint report, high-frequency traders, who had built a net long position of about 3,300 contracts, sold about 2,000 contracts to cut it; the combined selling took the E-mini down about 3% in four minutes ([[cftc-sec-2010-flash-crash-findings]], p. 3).
- **T2** `49 percent`, `1.7 percent`, `15 second`, `1056`, via direct: `cases/markets/flash-crash-2010.md:45` [Timeline] Per the joint report, high-frequency traders traded over 27,000 contracts, about 49% of volume, while buying only about 200 net, and the E-mini fell a further 1.7% in these 15 seconds to its low of 1056 ([[cftc-sec-2010-flash-crash-findings]], pp. 3-4).
- **T2** `20 minute`, via direct: `cases/markets/flash-crash-2010.md:55` [Who moved first] The joint report names one seller for the afternoon drop: a mutual fund complex that started an automated sell program at 2:32 p.m., with no price limit, which executed in about 20 minutes, where the same trader's earlier program, one of equal or larger size, had taken more than 5 hours for its fir…
- **T3** `0.5`, via carried: `cases/markets/flash-crash-2010.md:111` [Sources] Executive summary (printed pp. 1-8) and section I.4 to I.5 (printed pp. 15-17) read.

### karger-2025-forecastbench

Conflicts (11 pairs, 7 groups):
- **T4** sim 0.70; figures 0.096 / 0.089
  - A `frontier/hypothesis-model-ensembles-share-errors.md:146` [What is already tested] (direct) On 200 questions with no known answer, the superforecaster median scored a Brier of 0.096, the public median 0.121 and the best model entry 0.122; each gap to the superforecaster median had p below 0.001 ([[karger-2025-forecastbench]], section Key findings, Table 2).
  - B `library/frontier-2020s/karger-2025-forecastbench.md:100` [Key findings] (own) - By question type in the same table: superforecaster median 0.118 on data series and 0.074 on markets; public median 0.153 and 0.089; best model entry 0.138 and 0.107.
- **T4** sim 0.69; figures 0.096 / 0.118; 0.096 / 0.089
  - A `frontier/frontier-collective-intelligence-and-forecasting.md:202` [Unknown] (direct) - [[karger-2025-forecastbench]]: on 200 questions about events still open, the superforecaster median, Brier 0.096, beat the public median, 0.121, and the best single model entry, 0.122 (Key findings, Table 2).
  - B `library/frontier-2020s/karger-2025-forecastbench.md:100` [Key findings] (own) - By question type in the same table: superforecaster median 0.118 on data series and 0.074 on markets; public median 0.153 and 0.089; best model entry 0.138 and 0.107.
- **T4** sim 0.65; figures 0.155 / 0.136; 0.157 / 0.136; 0.123 / 0.136
  - A `frontier/hypothesis-model-ensembles-share-errors.md:146` [What is already tested] (carried) The paper also scores a pooled model entry, nine forecasts from three models, at 0.155 to 0.157 on the 1,000-question set, against 0.123 for the best single entry (section Key findings, Table 19).
  - B `library/frontier-2020s/karger-2025-forecastbench.md:101` [Key findings] (own) The best entry without it scored 0.136 (section 5.2).
- **T4** sim 0.61; figures 0.123 / 0.136; 0.155 / 0.136; 0.157 / 0.136
  - A `frontier/frontier-collective-intelligence-and-forecasting.md:202` [Unknown] (carried) A pooled entry of nine forecasts from three models scored 0.155 to 0.157 on the 1,000-question set, against 0.123 for the best single entry (Key findings, Table 19).
  - B `library/frontier-2020s/karger-2025-forecastbench.md:101` [Key findings] (own) The best entry without it scored 0.136 (section 5.2).
- **T4** sim 0.49; figures 0.122 / 0.123
  - A `frontier/frontier-collective-intelligence-and-forecasting.md:202` [Unknown] (direct) - [[karger-2025-forecastbench]]: on 200 questions about events still open, the superforecaster median, Brier 0.096, beat the public median, 0.121, and the best single model entry, 0.122 (Key findings, Table 2).
  - B `frontier/hypothesis-model-ensembles-share-errors.md:146` [What is already tested] (carried) The paper also scores a pooled model entry, nine forecasts from three models, at 0.155 to 0.157 on the 1,000-question set, against 0.123 for the best single entry (section Key findings, Table 19).
  - same figures in 2 more pair(s): `frontier/review.md:828`, `library/frontier-2020s/karger-2025-forecastbench.md:103`
- **T5** sim 0.68; figures 0.121 / 0.076; 0.001 / 0.076; shared 0.096
  - A `frontier/hypothesis-model-ensembles-share-errors.md:146` [What is already tested] (direct) On 200 questions with no known answer, the superforecaster median scored a Brier of 0.096, the public median 0.121 and the best model entry 0.122; each gap to the superforecaster median had p below 0.001 ([[karger-2025-forecastbench]], section Key findings, Table 2).
  - B `library/frontier-2020s/karger-2025-forecastbench.md:102` [Key findings] (own) - With combination questions added (Table 20; section 5.2): superforecaster median 0.076, public median 0.096, best model entry (GPT-4o) 0.130.
  - same figures in 1 more pair(s): `frontier/frontier-collective-intelligence-and-forecasting.md:202`
- **T5** sim 0.66; figures 0.123 / 6389 scored; shared 0.155, 0.157, 1000
  - A `frontier/hypothesis-model-ensembles-share-errors.md:146` [What is already tested] (carried) The paper also scores a pooled model entry, nine forecasts from three models, at 0.155 to 0.157 on the 1,000-question set, against 0.123 for the best single entry (section Key findings, Table 19).
  - B `library/frontier-2020s/karger-2025-forecastbench.md:103` [Key findings] (own) - Pooled model entries, Table 19 (the full 1,000-question model set, 6,389 scored forecasts): the three LLM Crowd rows score 0.155, 0.157 and 0.157 overall.
  - same figures in 1 more pair(s): `frontier/frontier-collective-intelligence-and-forecasting.md:202`

### wolfowicz-2021-radicalization-risk-factors

Conflicts (13 pairs, 7 groups):
- **T3** sim 0.54; shared 0.36; direction below~better (collectiv)
  - A `library/frontier-2020s/wolfowicz-2021-radicalization-risk-factors.md:263` [What it changes in the map] (own) On intentions the factor sits well below collective relative deprivation (.36).
  - B `map/3-emotion-identity/needs/significance-quest.md:108` [Best counter-evidence] (carried) In the same tables a neighbouring factor does better on intentions: collective relative deprivation is .36 (interval .26 to .44, k = 17; Table 6) against the quest's .11, and the two intervals do not overlap.
- **T4** sim 0.57; figures 0.13 / 0.16; 0.13 / 0.12
  - A `library/frontier-2020s/wolfowicz-2021-radicalization-risk-factors.md:220` [Key findings] (own) - Leave-one-out (section 6.3.5, Table 12): taking out the one study that added most heterogeneity leaves social support at -.13 (k = 6), disconnectedness at .14 (k = 6) and unemployment for attitudes at .05 (k = 12); SES for intentions moves to -.01 and anomia for intentions to .20.
  - B `map/1-foundations-history/mass-society-propaganda/arendt-mass-atomization.md:95` [Best counter-evidence] (carried) For attitudes only: disconnectedness .16, anomia .19 and social support -.12 (Table 5).
- **T4** sim 0.45; figures 137 effect / 127 study
  - A `library/frontier-2020s/wolfowicz-2021-radicalization-risk-factors.md:170` [Key findings] (own) - 33 factors pooled from 137 effect sizes: 26 risk factors (k = 98) and 7 protective factors (k = 39).
  - B `map/1-foundations-history/mass-society-propaganda/hoffer-true-believer.md:101` [Best counter-evidence] (direct) - [[wolfowicz-2021-radicalization-risk-factors]]: systematic review and meta-analysis of 127 studies, 206 samples and 1,302 effect sizes across more than 100 factors.
  - same figures in 4 more pair(s): `frontier/frontier-movements-and-mobilization.md:211`, `frontier/review.md:837`, `map/3-emotion-identity/needs/significance-quest.md:108`
- **T4** sim 0.41; figures 1603 people / 1302 effect
  - A `library/frontier-2020s/wolfowicz-2021-radicalization-risk-factors.md:235` [Key findings] (own) The significance quest pools are small: 10 effect sizes and 2,165 people, then 4 effect sizes and 1,603 people.
  - B `map/1-foundations-history/mass-society-propaganda/arendt-mass-atomization.md:95` [Best counter-evidence] (direct) - [[wolfowicz-2021-radicalization-risk-factors]]: meta-analysis of 127 studies and 1,302 effect sizes.
- **T5** sim 0.69; figures 33 factor / 838 effect; 137 effect / 838 effect
  - A `frontier/frontier-movements-and-mobilization.md:211` [Unknown] (direct) The other pooled 33 factors and 137 effect sizes against radical behaviour ([[wolfowicz-2021-radicalization-risk-factors]], Key findings, section 6.3.3 and Table 7).
  - B `library/frontier-2020s/wolfowicz-2021-radicalization-risk-factors.md:183` [Key findings] (own) Radical attitudes (section 6.3.1, Table 5): 838 effect sizes across 100 factors; risk factors ran from r = .00 to .43.
  - same figures in 1 more pair(s): `frontier/frontier-movements-and-mobilization.md:188`
- **T5** sim 0.59; figures 0.14 / 0.2; shared 0.11
  - A `library/frontier-2020s/wolfowicz-2021-radicalization-risk-factors.md:263` [What it changes in the map] (own) The estimates are small: .14 for radical attitudes (k = 10) and .11 for radical intentions (k = 4), with no estimate for behaviour (Tables 5 to 7).
  - B `map/1-foundations-history/mass-society-propaganda/arendt-mass-atomization.md:95` [Best counter-evidence] (carried) Low integration: r = .20 for radical attitudes (k = 21), .18 for intentions (k = 9) and .11 for behaviour, the last from 2 effect sizes of self-reported radical violence.
  - same figures in 1 more pair(s): `map/3-emotion-identity/needs/significance-quest.md:102`
- **T6** sim 0.78; shared 0.11, 0.14, 10; negated: estimat
  - A `library/frontier-2020s/wolfowicz-2021-radicalization-risk-factors.md:263` [What it changes in the map] (own) The estimates are small: .14 for radical attitudes (k = 10) and .11 for radical intentions (k = 4), with no estimate for behaviour (Tables 5 to 7).
  - B `map/3-emotion-identity/needs/significance-quest.md:108` [Best counter-evidence] (carried) Where the review does pool the factor by name, the estimates are small: r = .14 for radical attitudes (interval .08 to .21, k = 10, N = 2,165; Table 5) and .11 for radical intentions (.06 to .17, k = 4, N = 1,603; Table 6).

### bergeron-boutin-2026-untrustworthy-sources-meta

Conflicts (7 pairs, 5 groups):
- **T3** sim 0.59; shared 1154, 928; direction unchanged~change (domain)
  - A `frontier/frontier-misinformation-and-correction.md:257` [Unknown] (direct) One library note tests the web route in the same people: in the Meta experiment, which oversampled heavy consumers, a three-month cut of about 70% in feed exposure to untrustworthy sources left visits to outside websites and to untrustworthy domains unchanged among those who agreed to web tracking …
  - B `frontier/hypothesis-superspreader-supply-substitution.md:157` [What is already tested] (direct) Among 1,154 Facebook and 928 Instagram participants whose web browsing was tracked, visits to outside websites and to untrustworthy domains did not change; the authors add that Facebook rarely sends people to such sites, so there was little room to move (…
- **T3** sim 0.55; shared 1154, 928; direction change~unchanged (domain)
  - A `frontier/hypothesis-superspreader-supply-substitution.md:157` [What is already tested] (direct) Among 1,154 Facebook and 928 Instagram participants whose web browsing was tracked, visits to outside websites and to untrustworthy domains did not change; the authors add that Facebook rarely sends people to such sites, so there was little room to move (…
  - B `library/frontier-2020s/bergeron-boutin-2026-untrustworthy-sources-meta.md:71` [Key findings] (own) Among participants who agreed to web tracking (N = 1154 on Facebook, N = 928 on Instagram), the three-month cut of about 70% in feed exposure left total visits to outside websites and visits to untrustworthy domains unchanged.
- **T4** sim 0.72; figures 80 percent / 75.9 percent; 80 percent / 90.1 percent
  - A `ledger/claims/fake-news-exposure-is-concentrated.md:34` [Why this grade] (direct) [[bergeron-boutin-2026-untrustworthy-sources-meta]], a preregistered whole-platform study, reports that 23% of Facebook users and 11% of Instagram users accounted for 80% of exposure in 2020.
  - B `library/frontier-2020s/bergeron-boutin-2026-untrustworthy-sources-meta.md:62` [Key findings] (own) - The top 20% of users accounted for 75.9% of exposure on Facebook and 90.1% on Instagram.
  - same figures in 2 more pair(s): `frontier/frontier-misinformation-and-correction.md:226`, `ledger/claims/untrustworthy-source-volume-is-concentrated.md:25`
- **T4** sim 0.39; figures 10.6 / 8.6 view
  - A `frontier/hypothesis-superspreader-supply-substitution.md:157` [What is already tested] (carried) Exposure across all measured parts of the platforms fell from 5.6 to 2.6 views a day on Facebook and from 22.9 to 10.6 on Instagram, control against treatment (same subsection, next paragraph).
  - B `library/frontier-2020s/bergeron-boutin-2026-untrustworthy-sources-meta.md:70` [Key findings] (own) In the top pretreatment fifth the average cut in total platform exposure was 8.6 views a day on Facebook and 35.5 on Instagram.
- **T5** sim 0.45; figures 22.9 / 243 total; 22.9 / 256 total; 10.6 / 243 total; shared 2.6, 5.6
  - A `frontier/hypothesis-superspreader-supply-substitution.md:157` [What is already tested] (carried) Exposure across all measured parts of the platforms fell from 5.6 to 2.6 views a day on Facebook and from 22.9 to 10.6 on Instagram, control against treatment (same subsection, next paragraph).
  - B `library/frontier-2020s/bergeron-boutin-2026-untrustworthy-sources-meta.md:70` [Key findings] (own) Counting all measured parts of each platform, not just the targeted feed, average daily views of untrustworthy-source content were 5.6 in the Facebook control group and 2.6 in the treatment group (out of about 243 and 256 total views a day).

### kishi-2020-acled-summer-demonstrations

Conflicts (5 pairs, 4 groups):
- **T3** sim 0.62; shared 5; direction lower~more (event)
  - A `frontier/hypothesis-police-force-next-week-turnout.md:145` [Proposed test] (direct) The report's own force share gives a lower one: over 5% of movement events met force ([[kishi-2020-acled-summer-demonstrations]], section Key findings, report section A Violent Government Response), about 388.
  - B `library/frontier-2020s/kishi-2020-acled-summer-demonstrations.md:122` [What it changes in the map] (own) - It gives the size of the pool of force events: over 5% of more than 7,750 movement events met force.
- **T3** sim 0.51; shared 5; direction more~lower (movement)
  - A `cases/movements/black-lives-matter-2020.md:47` [Timeline] (direct) Per ACLED, authorities intervened in more than 9% of movement demonstrations, against 3% of all other demonstrations, and used force at over 5% of movement events, against under 1% of others ([[kishi-2020-acled-summer-demonstrations]], section "A Violent Government Response", paras 3-4).
  - B `frontier/hypothesis-police-force-next-week-turnout.md:145` [Proposed test] (direct) The report's own force share gives a lower one: over 5% of movement events met force ([[kishi-2020-acled-summer-demonstrations]], section Key findings, report section A Violent Government Response), about 388.
- **T4** sim 0.72; figures 28 percent / 24 percent
  - A `cases/movements/black-lives-matter-2020.md:49` [Timeline] (direct) Per ACLED, after federal agents deploy at the start of July, the share of Oregon demonstrations met with government intervention rises from about 8% before July to nearly 28% met with intervention and force after, and the share of violent demonstrations rises from under 17% to over 42% (…
  - B `frontier/hypothesis-police-force-next-week-turnout.md:101` [What is already tested] (direct) In Portland, under 24% of demonstrations met force before July and 40% after, and the share of Portland events coded violent went from 53% to nearly 62% ([[kishi-2020-acled-summer-demonstrations]], section Key findings, report section Militarized Federal Reaction, subsection Portland, Oregon).
  - same figures in 1 more pair(s): `library/frontier-2020s/kishi-2020-acled-summer-demonstrations.md:105`
- **T4** sim 0.64; figures 54 percent / 52 percent
  - A `frontier/frontier-movements-and-mobilization.md:196` [Suspected] (direct) Authorities intervened in more than 9% of movement events against 3% of other demonstrations; where they engaged, they used force in over 54%, and over 5% of movement events met force against under 1% of other demonstrations ([[kishi-2020-acled-summer-demonstrations]], Key findings).
  - B `library/frontier-2020s/kishi-2020-acled-summer-demonstrations.md:117` [Replication and critique] (own) Its introduction and Key Findings put the movement at more than 11,000 demonstrations in nearly 3,000 locations, about 94% of them peaceful, and say authorities used force in 52% of the pro-BLM events where they intervened, against 26% for other demonstrations.

Orphan figures (1):
- **T2** `388`, via direct: `frontier/hypothesis-police-force-next-week-turnout.md:145` [Proposed test] The report's own force share gives a lower one: over 5% of movement events met force ([[kishi-2020-acled-summer-demonstrations]], section Key findings, report section A Violent Government Response), about 388.

### nyhan-2023-like-minded-sources

Conflicts (2 pairs, 2 groups):
- **T1** sim 0.35; figures 19857 facebook / 23377 user; shared 15; not in source note: a:19857 facebook
  - A `frontier/frontier-feeds-and-polarization.md:180` [Shown] (carried) In the deactivation test, the samples were 19,857 Facebook and 15,585 Instagram users, all of whom spent more than 15 minutes a day on the platform at baseline.
  - B `frontier/review.md:637` [2. Algorithmic feeds] (direct) A one-third cut in like-minded content for 23,377 users ([[nyhan-2023-like-minded-sources]]), six weeks of deactivation, among people who used Facebook or Instagram more than 15 minutes a day, compared with a control group that deactivated for 1 week ([[allcott-2024-deactivation-2020-election]]), r…
- **T3** sim 0.61; direction nulls~effect (outcom)
  - A `cases/digital/meta-election-studies-2020.md:127` [Sources] (direct) - [[nyhan-2023-like-minded-sources]]: one-third cut in like-minded content; precise nulls on eight outcomes.
  - B `frontier/frontier-feeds-and-polarization.md:180` [Shown] (direct) A one-third cut in like-minded content for 23,377 users had no measurable effect on eight preregistered outcomes ([[nyhan-2023-like-minded-sources]]).

### van-der-wal-2021-incident-videos

Conflicts (6 pairs, 6 groups):
- **T4** sim 0.64; figures 0.33 / 0.35; shared 20, 41.9
  - A `frontier/hypothesis-staff-guidance-cuts-delay.md:152` [Why it is plausible] (carried) - In 126 public videos of 107 real evacuations, on the composite delay measure, 20.0% of videos with staff guidance in person were delayed against 41.9% without, and staff guidance was the one code that stayed significant with all four in one model (odds ratio 0.33).
  - B `library/frontier-2020s/van-der-wal-2021-incident-videos.md:81` [Key findings] (own) Staff guidance: 41.9% without, 20.0% with, odds ratio 0.35, significant.
- **T4** sim 0.55; figures 1.01 / 1.09
  - A `frontier/hypothesis-staff-guidance-cuts-delay.md:152` [Why it is plausible] (carried) A live announcement by staff, coded apart from staff in person, showed no link (odds ratio 1.01), though only 14 videos carry one (same note, Method and Key findings).
  - B `library/frontier-2020s/van-der-wal-2021-incident-videos.md:83` [Key findings] (own) Live announcement: 40.8% and 42.9%, odds ratio 1.09.
- **T4** sim 0.37; figures 41.9 percent / 48 percent; 41.9 percent / 35 percent; shared 107; derivable: 48 percent = 20/41.9
  - A `frontier/hypothesis-staff-guidance-cuts-delay.md:152` [Why it is plausible] (carried) - In 126 public videos of 107 real evacuations, on the composite delay measure, 20.0% of videos with staff guidance in person were delayed against 41.9% without, and staff guidance was the one code that stayed significant with all four in one model (odds ratio 0.33).
  - B `ledger/claims/mass-panic-in-disasters-is-rare.md:30` [Why this grade] (carried) Its full text codes 126 videos of 107 incidents: running by at least one person in 48%, delayed response in 35%.
- **T4** sim 0.34; figures 45 percent / 47.2 percent; 0.47 / 0.39
  - A `frontier/hypothesis-staff-guidance-cuts-delay.md:147` [Strongest counter-evidence] (direct) On it, 27.8% of videos with staff guidance were delayed against 45% without, odds ratio 0.47, not significant; with all codes in one model, 0.38, 95% interval 0.09 to 1.53, p = 0.17, in 78 videos ([[van-der-wal-2021-incident-videos]], section Key findings, Appendix Tables 5 and 6).
  - B `library/frontier-2020s/van-der-wal-2021-incident-videos.md:81` [Key findings] (own) Perceivable threat: 47.2% and 26.0%, odds ratio 0.39, significant.
- **T4** sim 0.31; figures 45 percent / 40.8 percent; 45 percent / 42.9 percent
  - A `frontier/hypothesis-staff-guidance-cuts-delay.md:147` [Strongest counter-evidence] (direct) On it, 27.8% of videos with staff guidance were delayed against 45% without, odds ratio 0.47, not significant; with all codes in one model, 0.38, 95% interval 0.09 to 1.53, p = 0.17, in 78 videos ([[van-der-wal-2021-incident-videos]], section Key findings, Appendix Tables 5 and 6).
  - B `library/frontier-2020s/van-der-wal-2021-incident-videos.md:83` [Key findings] (own) Live announcement: 40.8% and 42.9%, odds ratio 1.09.
- **T5** sim 0.51; figures 1.01 / 0.72
  - A `frontier/hypothesis-staff-guidance-cuts-delay.md:152` [Why it is plausible] (carried) A live announcement by staff, coded apart from staff in person, showed no link (odds ratio 1.01), though only 14 videos carry one (same note, Method and Key findings).
  - B `library/frontier-2020s/van-der-wal-2021-incident-videos.md:81` [Key findings] (own) Live announcement: 35.7% and 28.6%, odds ratio 0.72, not significant.

### averill-2005-wtc-occupant-behavior

Conflicts (1 pairs, 1 groups):
- **T2** sim 0.41; figures 56 percent / 87 percent; not in source note: a:56 percent
  - A `cases/physical/world-trade-center-evacuation-2001.md:62` [Mechanisms that fired] (direct) Its survey of WTC 2 survivors who got help before leaving (n=60) gives co-workers as the source for 56% and strangers for 5% ([[averill-2005-wtc-occupant-behavior]], p. 94, table 6-13).
  - B `library/bench/averill-2005-wtc-occupant-behavior.md:50` [Key findings] (own) - Table 8-1, p. 105: the same survey gives 87% of WTC 2 survivors as having begun before the impact, and 41% as already out of the building.

Orphan figures (6):
- **T2** `40 percent`, via direct: `cases/physical/world-trade-center-evacuation-2001.md:41` [Timeline] A later table in the same report gives 87% started and 41% already out of the building ([[averill-2005-wtc-occupant-behavior]], table 8-1, p. 105), and the executive summary rounds to over 90% started and over 40% out ([[averill-2005-wtc-occupant-behavior]], p. xxxiv).
- **T2** `2749 death`, via direct: `cases/physical/world-trade-center-evacuation-2001.md:44` [Timeline] It cites New York City's official count of 2,749 deaths at the complex, including responders and passengers ([[averill-2005-wtc-occupant-behavior]], p. xxxiii).
- **T2** `440`, via direct: `cases/physical/world-trade-center-evacuation-2001.md:48` [Who moved first] In the investigation's survey of WTC 1 survivors (n=440), 14% gave being told to evacuate as their single reason for starting, and 9% gave friends or co-workers leaving ([[averill-2005-wtc-occupant-behavior]], p. 85, table 6-6).
- **T2** `60`, `56 percent`, via direct: `cases/physical/world-trade-center-evacuation-2001.md:62` [Mechanisms that fired] Its survey of WTC 2 survivors who got help before leaving (n=60) gives co-workers as the source for 56% and strangers for 5% ([[averill-2005-wtc-occupant-behavior]], p. 94, table 6-13).
- **T2** `20 percent`, via direct: `cases/physical/world-trade-center-evacuation-2001.md:82` [Rival explanations] In the WTC 1 survey, building movement and fear were the two most common single reasons for starting, 20% each ([[averill-2005-wtc-occupant-behavior]], p. 85, table 6-6).

### piccardi-2025-feed-reranking

Conflicts (2 pairs, 1 groups):
- **T2** sim 0.37; figures 1.5 point / 100 point; not in source note: a:1.5 point
  - A `frontier/frontier-feeds-and-polarization.md:192` [Suspected] (carried) Pooled, the preregistered affective polarization index fell by 0.03 s.d. and the in-party minus out-party thermometer gap by 1.5 points.
  - B `frontier/hypothesis-hostile-content-dose.md:171` [What is already tested] (direct) Out-party feeling moved by roughly 2 points on a 100-point thermometer, in opposite directions ([[piccardi-2025-feed-reranking]], section Key findings).
  - same figures in 1 more pair(s): `library/frontier-2020s/piccardi-2025-feed-reranking.md:33`

Orphan figures (2):
- **T1** `3739`, `9386`, via direct: `frontier/review.md:649` [2. Algorithmic feeds] It is a preprint, endline response was 3,739 of 9,386, and it shares authors and method with [[piccardi-2025-feed-reranking]], so it is not an independent test.

### assemblee-nationale-2021-maintien-ordre

Conflicts (1 pairs, 1 groups):
- **T2** sim 0.48; figures 3393 custody / 52000 gilet; not in source note: a:3393 custody
  - A `cases/movements/gilets-jaunes-2018.md:38` [Timeline] (carried) The same section quotes the Justice Minister's hearing figure of 3,393 custody orders at Gilets jaunes demonstrations, with no period or area stated in the quote.
  - B `library/frontier-2020s/assemblee-nationale-2021-maintien-ordre.md:40` [Key findings] (own) - It counts about 52,000 Gilets jaunes demonstrations in 2018-2019.

Orphan figures (5):
- **T2** `80 km`, via direct: `cases/movements/gilets-jaunes-2018.md:33` [Timeline] The order rests on hearing testimony: the head of the central territorial intelligence service told the commission that the protest against the 80 km/h limit was a precursor of the Gilets jaunes ([[assemblee-nationale-2021-maintien-ordre]], annex, hearing of 21 October 2020).
- **T2** `0.1`, via direct: `cases/movements/gilets-jaunes-2018.md:39` [Timeline] Per the report's footnote 53, this is the Interior Minister's figure, counting every event logged each day by the ministry's monitoring centre ([[assemblee-nationale-2021-maintien-ordre]], section I.C.1.a, footnote 53).
- **T2** `46 hearing`, via direct: `cases/movements/gilets-jaunes-2018.md:41` [Timeline] The commission holds 46 hearings, per the rapporteur's introduction ([[assemblee-nationale-2021-maintien-ordre]], introduction).
- **T2** `74 percent`, `66 percent`, via direct: `cases/movements/gilets-jaunes-2018.md:63` [Mechanisms that fired] The nearest measure in the sources read is a public poll, not a survey of participants: per the report, citing OpinionWay, trust in the police was 74% of French respondents in December 2018 and 66% on 5 March 2020 ([[assemblee-nationale-2021-maintien-ordre]], section I.B.2.a).

### guess-2023-feed-algorithms

Conflicts (3 pairs, 3 groups):
- **T3** sim 0.70; direction more~less (content)
  - A `frontier/hypothesis-hostility-edge-from-ranking.md:263` [Why it is plausible] (direct) On Facebook in 2020, the ranked feed showed more uncivil content and slurs than a time-ordered one ([[guess-2023-feed-algorithms]], Key findings).
  - B `frontier/review.md:652` [2. Algorithmic feeds] (direct) On Facebook, users moved to a time-ordered feed for 3 months saw less uncivil content and fewer slurs than users on the ranked feed, again a measure of exposure; the result is recorded from the abstract, and the control feed ran under emergency ranking changes ([[guess-2023-feed-algorithms]], Key f…
- **T3** sim 0.68; direction less~more (content)
  - A `frontier/frontier-feeds-and-polarization.md:207` [Unknown] (direct) In the Meta 2020 experiment, users randomly moved to a time-ordered feed for 3 months saw less uncivil content and fewer slurs on Facebook than users left on the ranked feed, again a measure of exposure ([[guess-2023-feed-algorithms]], Method and Key findings).
  - B `frontier/hypothesis-hostility-edge-from-ranking.md:263` [Why it is plausible] (direct) On Facebook in 2020, the ranked feed showed more uncivil content and slurs than a time-ordered one ([[guess-2023-feed-algorithms]], Key findings).
- **T3** sim 0.54; direction change~unchanged (polarization)
  - A `frontier/frontier-feeds-and-polarization.md:182` [Shown] (direct) The narrow sentence "switching a platform's ranked feed off, for a time-ordered feed, for 7 weeks to 3 months left affective polarization with no detectable change" is solid by the rule: two verified sources from independent teams, the Meta feed experiment ([[guess-2023-feed-algorithms]]; Facebook …
  - B `library/frontier-2020s/gauthier-2026-x-feed-algorithm.md:59` [Replication and critique] (direct) - Consistent with [[guess-2023-feed-algorithms]] on affective polarization: on Facebook and Instagram, a time-ordered feed for three months also left polarization unchanged.

### lucchini-2022-reddit-committed-minorities

Conflicts (3 pairs, 3 groups):
- **T3** sim 0.65; direction before~after (first)
  - A `cases/markets/gamestop-2021.md:80` [Timeline] (direct) Commitment in posts rose before the first price surge ([[lucchini-2022-reddit-committed-minorities]], abstract).
  - B `library/frontier-2020s/lucchini-2022-reddit-committed-minorities.md:58` [Thesis] (own) Commitment on Reddit rose first; the price moved after.
- **T3** sim 0.64; direction after~before (first)
  - A `library/frontier-2020s/lucchini-2022-reddit-committed-minorities.md:58` [Thesis] (own) Commitment on Reddit rose first; the price moved after.
  - B `map/6-markets/retail-era/meme-stocks.md:49` [Evidence] (carried) Commitment in the community rose before the first price surge.
- **T3** sim 0.55; direction after~before (first)
  - A `library/frontier-2020s/lucchini-2022-reddit-committed-minorities.md:58` [Thesis] (own) Commitment on Reddit rose first; the price moved after.
  - B `map/3-emotion-identity/needs/status-seeking.md:60` [Real example] (carried) On Reddit, commitment in posts rose before the first price surge, and the early committed users sat at the centre of the conversation network.

### ye-2021-inertia-trend-seeking

Conflicts (1 pairs, 1 groups):
- **T2** sim 0.31; figures 40 round / 12 seat; not in source note: a:40 round
  - A `frontier/hypothesis-identity-tags-block-tipping.md:133` [Proposed test] (direct) In the pre-entry phase, up to 40 rounds, the scripted seats copy the most common human choice, as the bots helped set the status quo in [[ye-2021-inertia-trend-seeking]] (section Method).
  - B `library/frontier-2020s/ye-2021-inertia-trend-seeking.md:77` [Method] (own) So some of the 12 seats were neutral bots, not people.

Orphan figures (3):
- **T1** `40 round`, via direct: `frontier/hypothesis-identity-tags-block-tipping.md:133` [Proposed test] In the pre-entry phase, up to 40 rounds, the scripted seats copy the most common human choice, as the bots helped set the status quo in [[ye-2021-inertia-trend-seeking]] (section Method).
- **T2** `0.66`, via direct: `frontier/hypothesis-identity-tags-block-tipping.md:150` [Proposed test] The Ye count at 25%, 4 of 6 groups ([[ye-2021-inertia-trend-seeking]], section Key findings), fits 0.66 but comes from the same group and counts a switch at any round.
- **T3** `30 round`, via carried: `frontier/hypothesis-identity-tags-block-tipping.md:133` [Proposed test] From the entry round on, they hold the option the group did not adopt, for 30 rounds.

### zimbardo-1969-human-choice

Conflicts (3 pairs, 3 groups):
- **T3** sim 0.59; direction shorter~longer (gave)
  - A `library/bench/zimbardo-1969-human-choice.md:41` [Replication and critique] (own) There the hooded men gave shorter shocks than the identifiable men.
  - B `map/1-foundations-history/modern-turn/deindividuation-and-side.md:72` [Real example] (carried) Hooded students gave longer shocks than identifiable ones.
- **T3** sim 0.52; direction longer~shorter (gave)
  - A `ledger/claims/anonymity-makes-crowds-antisocial.md:30` [Why this grade] (direct) - In [[zimbardo-1969-human-choice]], hooded students gave longer shocks.
  - B `map/1-foundations-history/modern-turn/deindividuation-and-side.md:72` [Real example] (carried) Hooded soldiers gave shorter shocks than identifiable ones.
- **T3** sim 0.50; direction shorter~longer (gave)
  - A `ledger/claims/anonymity-makes-crowds-antisocial.md:25` [Why this grade] (carried) Hooded soldiers gave shorter shocks.
  - B `map/1-foundations-history/modern-turn/deindividuation-and-side.md:72` [Real example] (carried) Hooded students gave longer shocks than identifiable ones.

### eady-2023-ira-exposure-2016

Orphan figures (8):
- **T2** `75 percent`, `80 percent`, via direct: `cases/digital/ira-troll-farm-2016.md:157` [Who moved first] Per Eady and colleagues, users seldom followed IRA accounts; they met the posts through retweets by ordinary accounts they followed, and retweets made up 75 to 80 percent of exposure by election day ([[eady-2023-ira-exposure-2016]], section on exposure during the 2016 campaign).
- **T2** `98 percent`, via direct: `cases/digital/ira-troll-farm-2016.md:167` [Mechanisms that fired] The volume matches: per Eady and colleagues, 1% of respondents had 70% of exposures and 10% had 98% ([[eady-2023-ira-exposure-2016]], section on exposure during the 2016 campaign).
- **T2** `32000000 us`, via direct: `cases/digital/ira-troll-farm-2016.md:167` [Mechanisms that fired] The authors put the potentially exposed population at no fewer than 32 million US Twitter users ([[eady-2023-ira-exposure-2016]], introduction).
- **T2** `106`, `35`, via direct: `cases/digital/ira-troll-farm-2016.md:167` [Mechanisms that fired] Domestic content outweighed it: per the same study, in the last month respondents saw about 4 IRA posts a day on average against 106 from national news media and 35 from US politicians ([[eady-2023-ira-exposure-2016]], section on exposure during the 2016 campaign).
- **T2** `0.2 standard`, `18 attitude`, via direct: `cases/digital/ira-troll-farm-2016.md:189` [Rival explanations] Eady and colleagues rule out relationships larger than 0.2 standard deviations for all but one of 18 attitude outcomes; that does not show zero ([[eady-2023-ira-exposure-2016]], section on attitudes and polarization).

### fed-oig-2023-svb-material-loss-review

Conflicts (4 pairs, 4 groups):
- **T4** sim 0.45; figures 191400000000 / 166000000000
  - A `library/frontier-2020s/fed-oig-2023-svb-material-loss-review.md:191` [Key findings] (own) Deposits were 103.2 billion in 2020 and 191.4 billion a year later (p. 12).
  - B `library/frontier-2020s/kelly-2025-rushing-to-judgment.md:91` [Replication and critique] (direct) The 9 March figures, USD 42 billion and about 25%, are sharper than the review's figure of over USD 40 billion and match the Fed Inspector General's report, which gives USD 42 billion against about USD 166 billion of deposits (pages in [[fed-oig-2023-svb-material-loss-review]]).
- **T4** sim 0.40; figures 166000000000 dollar / 191400000000
  - A `cases/markets/silicon-valley-bank-run-2023.md:237` [Timeline] (direct) The Fed Inspector General's report gives about 42 billion dollars, almost 25 percent of about 166 billion dollars of total deposits; it calls the sum withdrawal requests on p. 9, says customers withdrew it on p. 15, and calls it a run on deposits of that size on p. 29 (…
  - B `library/frontier-2020s/fed-oig-2023-svb-material-loss-review.md:191` [Key findings] (own) Deposits were 103.2 billion in 2020 and 191.4 billion a year later (p. 12).
- **T4** sim 0.36; figures 166000000000 dollar / 200000000000
  - A `cases/markets/silicon-valley-bank-run-2023.md:237` [Timeline] (direct) The Fed Inspector General's report gives about 42 billion dollars, almost 25 percent of about 166 billion dollars of total deposits; it calls the sum withdrawal requests on p. 9, says customers withdrew it on p. 15, and calls it a run on deposits of that size on p. 29 (…
  - B `library/frontier-2020s/fed-oig-2023-svb-material-loss-review.md:191` [Key findings] (own) Total assets doubled twice in five years: from just above 50 billion US dollars in early 2018 to more than 100 billion in 2020 and more than 200 billion in 2021.
- **T4** sim 0.35; figures 16100000000 us / 20000000000 us
  - A `cases/markets/silicon-valley-bank-run-2023.md:250` [Timeline] (direct) Its summary page puts the estimated cost to the Deposit Insurance Fund at 16.1 billion US dollars ([[fed-oig-2023-svb-material-loss-review]], summary page).
  - B `library/frontier-2020s/fed-oig-2023-svb-material-loss-review.md:218` [Key findings] (own) - The FDIC first put the loss at about 20 billion US dollars, in a press release of 26 March 2023.

### house-of-commons-1721-committee-of-secrecy

Conflicts (1 pairs, 1 groups):
- **T2** sim 0.35; figures 25000 pound / 574500 pound; 25000 pound / 1259325 pound; 30000 pound / 574500 pound; not in source note: a:25000 pound, a:30000 pound
  - A `cases/markets/south-sea-bubble-1720.md:34` [Timeline] (carried) Per the report, the company then held no more than 25,000 or 30,000 pounds of stock in its own right, so it could not have delivered what it booked as sold.
  - B `library/bench/house-of-commons-1721-committee-of-secrecy.md:39` [Key findings] (own) - The cash book recorded sales of 574,500 pounds of stock for 1,259,325 pounds, with no buyer named for entries between 4 February and 12 April 1720 (year in new style; days as printed).

Orphan figures (3):
- **T2** `170 percent`, `180 percent`, `250 percent`, via direct: `cases/markets/south-sea-bubble-1720.md:35` [Timeline] Witnesses quoted in the report put the market price at about 150 per cent at the first approach for the stock (Fellowes, p. 5), between 170 and 180 per cent in February (Gibbon, p. 4), and about 250 per cent at an undated moment while the Bill was pending (Blunt, p. 6) (…

### tyson-2024-trust-scientists-policymaking

Conflicts (4 pairs, 4 groups):
- **T4** sim 0.40; figures 61 percent / 65 percent; shared 66
  - A `library/frontier-2020s/kennedy-2023-trust-scientists-decline.md:57` [Replication and critique] (direct) In October 2024, 76% had at least a fair amount of confidence, up from 73% here; Republicans rose from 61% to 66%, the first rise since the pandemic began ([[tyson-2024-trust-scientists-policymaking]], Key findings).
  - B `library/frontier-2020s/kennedy-2026-confidence-scientists-2025-wave.md:55` [Replication and critique] (direct) - A small inconsistency across waves: the 2024 report gave Republicans 66% at least a fair amount ([[tyson-2024-trust-scientists-policymaking]], Key findings); this report gives 65% for 2025 and calls Republican views largely unchanged.
- **T4** sim 0.35; figures 76 percent / 88 percent; 73 percent / 88 percent
  - A `library/frontier-2020s/kennedy-2023-trust-scientists-decline.md:57` [Replication and critique] (direct) In October 2024, 76% had at least a fair amount of confidence, up from 73% here; Republicans rose from 61% to 66%, the first rise since the pandemic began ([[tyson-2024-trust-scientists-policymaking]], Key findings).
  - B `library/frontier-2020s/tyson-2024-trust-scientists-policymaking.md:115` [Key findings] (own) - Democrats and Democratic leaners: 88% at least a fair amount, similar to before the pandemic.
- **T4** sim 0.34; figures 27 percent / 26 percent
  - A `frontier/hypothesis-science-trust-fall-is-partisan.md:303` [Why it is plausible] (carried) On strong trust, the outcome tested here, the Republican share with a great deal of confidence went from 27% in January 2019 to 12% in October 2024, and the Democratic share from 43% to 40% (same note, section Key findings).
  - B `library/frontier-2020s/tyson-2024-trust-scientists-policymaking.md:114` [Key findings] (own) - 76% had a great deal or a fair amount of confidence in scientists to act in the public's best interests: 26% a great deal, 51% a fair amount.
- **T5** sim 0.36; figures 73 percent / 51 percent; shared 76
  - A `library/frontier-2020s/kennedy-2023-trust-scientists-decline.md:57` [Replication and critique] (direct) In October 2024, 76% had at least a fair amount of confidence, up from 73% here; Republicans rose from 61% to 66%, the first rise since the pandemic began ([[tyson-2024-trust-scientists-policymaking]], Key findings).
  - B `library/frontier-2020s/tyson-2024-trust-scientists-policymaking.md:114` [Key findings] (own) - 76% had a great deal or a fair amount of confidence in scientists to act in the public's best interests: 26% a great deal, 51% a fair amount.

### ventre-1981-crowd-ingress

Orphan figures (7):
- **T2** `14770 ticket`, `3578 reserved`, via direct: `cases/physical/the-who-cincinnati-1979.md:34` [Timeline] The reprint reports, with its own hedge "supposedly", 14,770 general-admission tickets and 3,578 reserved seats sold ([[ventre-1981-crowd-ingress]], appendix C, PDF p. 86).
- **T2** `07:05 time`, `07:03 time`, via direct: `cases/physical/the-who-cincinnati-1979.md:36` [Timeline] Per the reprint, the doors opened officially at 7:05 ([[ventre-1981-crowd-ingress]], appendix C, PDF p. 88; the scan's text layer misreads it as 7:03).
- **T2** `01:30 time`, `06:15 time`, via direct: `cases/physical/the-who-cincinnati-1979.md:50` [Who moved first] Per the reprint, the promoter's local manager noticed a large crowd gathering at the main entrance at about 1:30 pm ([[ventre-1981-crowd-ingress]], appendix C, PDF p. 87), and the reprint, telling one patron's story, puts the start of the crush around 6:15 ([[ventre-1981-crowd-ingress]], appendix C…
- **T2** `07:05 time`, via direct: `cases/physical/the-who-cincinnati-1979.md:52` [Who moved first] - The doors then opened late in effect, and narrowly: per the reprint, officially at 7:05, with the number open in dispute from two to sixteen ([[ventre-1981-crowd-ingress]], appendix C, PDF pp. 88-89).

### alsharawy-2025-tiktok-influencers

Conflicts (2 pairs, 2 groups):
- **T3** sim 0.59; direction more~worse (feel)
  - A `frontier/review.md:672` [3. Short-form video] (direct) Two notes come near: a field experiment in which young adults at one US university watched political influencers on TikTok, which reports more negative feeling and seemingly no attitude change, read from the abstract only, and does not change a feed ([[alsharawy-2025-tiktok-influencers]], Key findi…
  - B `library/frontier-2020s/alsharawy-2025-tiktok-influencers.md:45` [Thesis] (own) In a field experiment with young adults at one large US public university, watching political influencers on TikTok made participants feel worse; the authors report seemingly no effect on their political attitudes.
- **T3** sim 0.55; direction more~worse (feel)
  - A `frontier/frontier-feeds-and-polarization.md:209` [Unknown] (searched) (searched: library grep for TikTok, short video and Reels; OpenAlex from 2021, "TikTok recommendation experiment political attitudes polarization randomized", plus the red-team queries "TikTok algorithm experiment polarization" and "short video recommendation experiment political attitudes". Neares…
  - B `library/frontier-2020s/alsharawy-2025-tiktok-influencers.md:45` [Thesis] (own) In a field experiment with young adults at one large US public university, watching political influencers on TikTok made participants feel worse; the authors report seemingly no effect on their political attitudes.

### aral-2011-diversity-bandwidth

Conflicts (2 pairs, 2 groups):
- **T3** sim 0.67; direction more~less (deliver)
  - A `library/bench/park-2018-long-range-ties.md:39` [Replication and critique] (direct) It is compatible with [[aral-2011-diversity-bandwidth]], which argues that strong, high-volume ties can deliver more new information than weak bridges.
  - B `map/4-collective-dynamics/networks/clustering-and-weak-ties.md:54` [Best counter-evidence] (carried) - Bridging ties can deliver less novelty than strong, high-volume ties.
- **T3** sim 0.66; direction less~more (deliver)
  - A `library/bench/aral-2011-diversity-bandwidth.md:28` [Thesis] (own) Novelty received depends on both reach and flow, so weak bridging ties can deliver less new information than strong, high-volume ties.
  - B `library/bench/park-2018-long-range-ties.md:39` [Replication and critique] (direct) It is compatible with [[aral-2011-diversity-bandwidth]], which argues that strong, high-volume ties can deliver more new information than weak bridges.

### bakshy-2015-ideologically-diverse-news

Conflicts (2 pairs, 2 groups):
- **T3** sim 0.66; direction less~more (cutt)
  - A `library/bench/bakshy-2015-ideologically-diverse-news.md:36` [Key findings] (own) - Algorithmic ranking reduced cross-cutting exposure by less than individual choice did.
  - B `library/bench/pariser-2011-filter-bubble.md:36` [Replication and critique] (direct) [[bakshy-2015-ideologically-diverse-news]] found that users' own choices cut cross-cutting exposure more than ranking did.
- **T3** sim 0.56; direction less~more (exposur)
  - A `library/bench/bakshy-2015-ideologically-diverse-news.md:36` [Key findings] (own) - Algorithmic ranking reduced cross-cutting exposure by less than individual choice did.
  - B `map/4-collective-dynamics/networks/homophily.md:52` [Best counter-evidence] (direct) Friends still supplied cross-cutting news, and individual choice of what to click limited exposure more than feed ranking did ([[bakshy-2015-ideologically-diverse-news]]).

### becker-2021-crowd-classification

Conflicts (3 pairs, 3 groups):
- **T2** sim 0.38; figures 35 / 60 trial; shared 20; not in source note: a:35
  - A `frontier/hypothesis-exchange-helps-mean-hurts-vote.md:124` [Proposed test] (carried) That was vote exchange in groups of 20, not numeric exchange in groups of 35, so the inputs are unchanged and the power is not recomputed.
  - B `ledger/claims/exchange-after-first-estimates-helps.md:109` [Why this grade] (carried) Its own experiment was preregistered and exchanged votes only, in 60 trials of 20 people.
- **T6** sim 0.82; negated: exchang, improv, number
  - A `ledger/claims/exchange-after-first-estimates-helps.md:109` [Why this grade] (carried) No numbers were exchanged, so that experiment cannot show a mean improving while the vote worsens.
  - B `library/frontier-2020s/becker-2021-crowd-classification.md:89` [Thesis] (own) Exchange that improves a crowd's numbers can worsen its votes.
- **T6** sim 0.75; negated: exchang, improv, number
  - A `frontier/hypothesis-exchange-helps-mean-hurts-vote.md:87` [What is already tested] (carried) No numbers were exchanged, so this experiment cannot show a mean improving while the vote worsens (same note, section Replication and critique).
  - B `library/frontier-2020s/becker-2021-crowd-classification.md:89` [Thesis] (own) Exchange that improves a crowd's numbers can worsen its votes.

### chen-2026-persuasion-risks-framework

Conflicts (3 pairs, 3 groups):
- **T4** sim 0.50; figures 53 conversation / 55 conversation
  - A `frontier/hypothesis-ai-persuasion-attention-cap.md:130` [What is already tested] (carried) An unpaid advert produced 53 conversations; the article prints no reach for it (same place).
  - B `library/frontier-2020s/chen-2026-persuasion-risks-framework.md:96` [Key findings] (own) The arXiv first version (29 April 2025) gives 55 conversations for the unpaid advert, 74 dollars per vote, and N = 5,198 for Study 1.
- **T4** sim 0.47; figures 0.032 / 0.033; shared 0.038
  - A `ledger/claims/llms-persuade-as-well-as-humans.md:214` [Why this grade] (direct) In Study 1 of [[chen-2026-persuasion-risks-framework]], five weeks on, the chat's effect stood at 0.206 points (SE 0.032) and the teacher video's at 0.196 (SE 0.038), each a little over half of its first size, with no detectable difference (Key findings, p. 6).
  - B `library/frontier-2020s/chen-2026-persuasion-risks-framework.md:83` [Key findings] (own) A chatbot that said it was human, against one that said it was an AI: a difference of 0.00 points on the scale (SE 0.033) right after and 0.018 (SE 0.038) at five weeks.
- **T4** sim 0.40; figures 3.5 sonnet / 3.7 sonnet
  - A `ledger/claims/llms-persuade-as-well-as-humans.md:208` [Why this grade] (carried) Study 1, N = 5,150: against placebo, a chat with Claude 3.5 Sonnet moved an immigration policy index by 0.363 points on a 5-point scale and a 3-minute video of a teacher by 0.349; five weeks later the effects were 0.206 and 0.196, with 3,412 people answering the follow-up (Method, Study 1, pp. 4-5;…
  - B `library/frontier-2020s/chen-2026-persuasion-risks-framework.md:66` [Method] (own) Within an issue people got a placebo, a campaign advert of 30 to 60 seconds, or a chat with Claude 3.7 Sonnet.

### echr-2019-kavala-v-turkey

Orphan figures (6):
- **T2** `657 page`, via direct: `cases/movements/gezi-park-2013.md:78` [Timeline] Per the judgment, the Istanbul prosecutor files a 657-page indictment against the applicant and 15 others for attempting to overthrow the government by force ([[echr-2019-kavala-v-turkey]], paras 47-48).
- **T2** `292 company`, `116 police`, `271 private`, `14 building`, via direct: `cases/movements/gezi-park-2013.md:110` [Strongest counter-account] The Government counts attacks on 292 company premises, 116 police vehicles, 271 private vehicles and 14 ruling-party buildings ([[echr-2019-kavala-v-turkey]], para 18).
- **T2** `20 month`, via direct: `cases/movements/gezi-park-2013.md:127` [What was foreseeable] The redevelopment plan dated from September 2011, about 20 months before demolition began, and it drew lawsuits (undated in the judgment) and, in 2012, demonstrations ([[echr-2019-kavala-v-turkey]], para 15).

### gorton-2020-good-booms-bad-booms

Conflicts (2 pairs, 2 groups):
- **T3** sim 0.57; direction falls~rise (boom)
  - A `library/frontier-2020s/gorton-2020-good-booms-bad-booms.md:35` [Key findings] (own) - In booms that end in crisis, productivity growth then falls faster than in booms that end quietly.
  - B `map/6-markets/mania-anatomy/minsky-kindleberger-anatomy.md:56` [Best counter-evidence] (carried) Booms start with a rise in productivity growth.
- **T3** sim 0.53; direction fall~rise (growth)
  - A `cases/markets/us-housing-bubble-2008.md:107` [Rival explanations] (direct) [[gorton-2020-good-booms-bad-booms]] finds that some credit booms end in a crisis and others do not, and that a faster fall in productivity growth marks the bad ones (abstract).
  - B `library/frontier-2020s/gorton-2020-good-booms-bad-booms.md:34` [Key findings] (own) - Credit booms begin with a rise in productivity growth.

### higham-2024-difference-scores-discernment

Orphan figures (2):
- **T1** `0.2`, via direct: `frontier/frontier-misinformation-and-correction.md:236` [Shown] Its discernment gain, d = 0.20, is a difference score of real-item minus false-item ratings, which can rise when people merely call more items false ([[higham-2024-difference-scores-discernment]]); none of the cited reanalyses re-checks it with a criterion-free measure.
- **T1** `0.2`, via direct: `frontier/review.md:853` [12. Misinformation and correction (brief)] The outside meta-analysis's discernment gain, d = 0.20, is a difference score that can rise when people merely call more items false ([[higham-2024-difference-scores-discernment]]), and a 2025 letter reports errors reaching five of its six pooled outcomes.

### hoffer-1951-true-believer

Orphan figures (6):
- **T3** `0.37`, via name: `map/1-foundations-history/mass-society-propaganda/hoffer-true-believer.md:101` [Best counter-evidence] Recent job loss, the marker closest to Hoffer's newly poor, is .37 for behaviour, from only 2 effect sizes (Table 7).
- **T3** `0.01`, `0.05`, `0.22`, `0.38`, `0.05`, via carried: `map/1-foundations-history/mass-society-propaganda/hoffer-true-believer.md:101` [Best counter-evidence] Immigrant status is not significant for attitudes (.01) or behaviour (.05), and for intentions it is protective (-.22, interval -.38 to -.05) (Tables 5 to 7).

### jiang-2024-bank-fragility-2023

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.62; direction fell~rises (first)
  - A `cases/markets/silicon-valley-bank-run-2023.md:311` [What was foreseeable] (direct) Per the journal abstract of Jiang and colleagues, asset values across banks fell by about 10% from the first quarter of 2022 to the first quarter of 2023 ([[jiang-2024-bank-fragility-2023]], abstract).
  - B `library/frontier-2020s/jiang-2024-bank-fragility-2023.md:33` [Method] (own) The authors re-value the assets of US banks at market prices after the rate rises from the first quarter of 2022 to the first quarter of 2023.

Orphan figures (3):
- **T3** `1.7 point`, `2.1 point`, `0.02`, via carried: `cases/markets/silicon-valley-bank-run-2023.md:336` [Sources] The June 2026 text does not quite agree with itself on one figure: the text gives 1.7 to 2.1 percentage points for the uninsured share, while the largest matching coefficient in table 7 is 0.020.

### national-commission-2004-911-report

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.90; negated: fire
  - A `cases/physical/world-trade-center-evacuation-2001.md:39` [Timeline] (carried) Security staff outside the fire safety team gave the same advice in person in the ground-floor and sky lobbies.
  - B `library/bench/national-commission-2004-911-report.md:50` [Key findings] (own) - p. 289: security staff who were not part of the fire safety team gave the same advice in person, in the ground-floor lobby and in the upper sky lobby.

Orphan figures (5):
- **T2** `08:57 time`, via direct: `cases/physical/world-trade-center-evacuation-2001.md:36` [Timeline] By 8:57, per the Commission, fire chiefs had told the Port Authority police and building staff to evacuate the South Tower ([[national-commission-2004-911-report]], p. 287).
- **T2** `343 fdny`, `37 port`, `23 nypd`, via direct: `cases/physical/world-trade-center-evacuation-2001.md:44` [Timeline] It counts 343 FDNY, 37 Port Authority police and 23 NYPD deaths ([[national-commission-2004-911-report]], p. 311).
- **T2** `08:57 time`, via direct: `cases/physical/world-trade-center-evacuation-2001.md:50` [Who moved first] The fire department moved next: by 8:57 fire chiefs had told the Port Authority police and building staff to evacuate the tower ([[national-commission-2004-911-report]], p. 287), within 12 minutes of the first impact by the Commission's count ([[national-commission-2004-911-report]], pp. 317-318).

### papasavva-2022-gospel-according-to-q

Orphan figures (6):
- **T2** `10000 post`, via direct: `cases/digital/qanon-2017-2021.md:74` [Timeline] Papasavva and colleagues give two dates: their table 5 dates Q's first 8chan post to November 2017, and section 5.3 says activity on 8chan's /qresearch/ board grew from November 2017 to over 10,000 posts per day by January 2018; their section 2.2 instead says December 2018 (…
- **T2** `247`, `299 q-tripcode`, via direct: `cases/digital/qanon-2017-2021.md:76` [Timeline] In March 2018, per the same paper, many tripcodes were cracked and two tripcodes argued over which was the real Q; 247 of the 299 Q-tripcode posts missing from every aggregation site date from that month ([[papasavva-2022-gospel-according-to-q]], p. 5).
- **T2** `25 congressional`, via direct: `cases/digital/qanon-2017-2021.md:84` [Timeline] Papasavva and colleagues give a different count for a different stage: at least 25 congressional candidates with direct QAnon links on 2020 House ballots ([[papasavva-2022-gospel-according-to-q]], section 1).
- **T2** `90 percent`, via direct: `cases/digital/qanon-2017-2021.md:99` [Who moved first] Per the same section, 20% of users made over 90% of the comments on QAnon subreddits, and a few users posted most links to the drops ([[papasavva-2022-gospel-according-to-q]], section 5.3).
- **T2** `90 percent`, via direct: `cases/digital/qanon-2017-2021.md:113` [Mechanisms that fired] Per Papasavva and colleagues, 20% of users made over 90% of comments on QAnon subreddits ([[papasavva-2022-gospel-according-to-q]], section 5.3).

### select-committee-2022-january-6-final-report

Orphan figures (6):
- **T2** `200 member`, `300 member`, via direct: `cases/movements/capitol-january-6-2021.md:47` [Timeline] Per the Select Committee, the Proud Boys return to the Peace Circle with about 200 to 300 members, joined by other protesters ([[select-committee-2022-january-6-final-report]], p. 645).
- **T2** `02:13 time`, `02:14 time`, via direct: `cases/movements/capitol-january-6-2021.md:49` [Timeline] The Select Committee gives 2:13 p.m. for the first breach of the building, a Senate wing window, and 2:14 p.m. for the door opened from inside ([[select-committee-2022-january-6-final-report]], p. 653).
- **T3** `11:00 time`, via name: `cases/movements/capitol-january-6-2021.md:45` [Timeline] The Select Committee places the Proud Boys at the west side of the Capitol shortly after 11:00 a.m.
- **T3** `11:00 time`, via name: `cases/movements/capitol-january-6-2021.md:59` [Who moved first] The Proud Boys were at the Capitol by about 11:00 a.m.

### sohn-2017-ice-bucket-delivers

Conflicts (1 pairs, 1 groups):
- **T2** sim 0.45; figures 74 percent / 26 percent; not in source note: a:74 percent
  - A `cases/digital/ice-bucket-challenge-2014.md:60` [Mechanisms that fired] (carried) It was, for about a quarter of videos; the other 74% did name the disease (computed here).
  - B `library/bench/sohn-2017-ice-bucket-delivers.md:42` [Key findings] (own) - A private analysis of 1,500 videos found 26% never named the disease.

Orphan figures (2):
- **T2** `20000`, `4500000`, via direct: `cases/digital/ice-bucket-challenge-2014.md:74` [Strongest counter-account] Per the feature, visits to the association's website rose from about 20,000 a day to 4.5 million at the peak ([[sohn-2017-ice-bucket-delivers]], para 18), and the donor pool widened to people who do not usually give ([[sohn-2017-ice-bucket-delivers]], para 19).

### weng-2013-virality-community

Conflicts (2 pairs, 2 groups):
- **T3** sim 0.89; direction most~few (meme)
  - A `ledger/claims/complex-contagion.md:24` [Why this grade] (direct) [[weng-2013-virality-community]] found the most viral memes crossed communities like simple contagions.
  - B `library/bench/weng-2013-virality-community.md:30` [Key findings] (own) - A few viral memes spread across many communities like simple contagions.
- **T3** sim 0.75; direction most~few (meme)
  - A `library/bench/monsted-2017-twitter-bots.md:40` [Replication and critique] (direct) Contrast with [[weng-2013-virality-community]], where the most viral memes look like simple contagions.
  - B `library/bench/weng-2013-virality-community.md:30` [Key findings] (own) - A few viral memes spread across many communities like simple contagions.

### almaatouq-2020-adaptive-networks

Conflicts (3 pairs, 3 groups):
- **T4** sim 0.39; figures 16 percent / 17 percent
  - A `frontier/frontier-collective-intelligence-and-forecasting.md:212` [Unknown] (carried) Everyone's scores cut group error by 16% (P = 0.024) against own score only.
  - B `library/frontier-2020s/almaatouq-2020-adaptive-networks.md:56` [Key findings] (own) - Against fixed networks, dynamic networks cut mean individual error by 17% and group error by 18%.
- **T4** sim 0.33; figures 18 percent / 16 percent; 18 percent / 20 percent
  - A `ledger/claims/crowd-wisdom-needs-independence.md:63` [Why this grade] (direct) [[almaatouq-2020-adaptive-networks]] found that networks which rewire toward accurate members had 18% lower group error than fixed ones.
  - B `library/frontier-2020s/almaatouq-2020-adaptive-networks.md:62` [Key findings] (own) - Everyone's scores against own score only: individual error 20% lower (P = 0.001) and group error 16% lower (P = 0.024) across all rounds.
- **T5** sim 0.43; figures 18 percent / 36 percent; shared 40
  - A `frontier/frontier-collective-intelligence-and-forecasting.md:189` [Suspected] (direct) In the first, with 719 participants, networks free to rewire had 18% lower group error than fixed ones, and 40% lower in the rounds after the network had adapted ([[almaatouq-2020-adaptive-networks]], Method and Key findings).
  - B `library/frontier-2020s/almaatouq-2020-adaptive-networks.md:57` [Key findings] (own) - In the rounds after the network had adapted, the reductions were 36% for individuals and 40% for groups.

### becker-2019-wisdom-partisan-crowds

Conflicts (6 pairs, 3 groups):
- **T4** sim 0.66; figures 35 percent / 33 percent
  - A `ledger/claims/exchange-after-first-estimates-helps.md:105` [Why this grade] (carried) The error of the group mean fell in all 24 networks, by 35% on average.
  - B `library/bench/becker-2019-wisdom-partisan-crowds.md:37` [Key findings] (own) - Individual error fell 33% in networks and 7% in control groups.
  - same figures in 3 more pair(s): `frontier/frontier-collective-intelligence-and-forecasting.md:178`, `frontier/hypothesis-blind-first-forecast-gain.md:118`, `ledger/claims/crowd-wisdom-needs-independence.md:63`
- **T4** sim 0.49; figures 35 percent / 31 percent
  - A `frontier/hypothesis-blind-first-forecast-gain.md:118` [What is already tested] (direct) When peers' averaged estimates were shown only after an independent first estimate, the error of the group mean fell, by 35% on average in one experiment ([[becker-2019-wisdom-partisan-crowds]], section Key findings).
  - B `library/bench/becker-2019-wisdom-partisan-crowds.md:38` [Key findings] (own) - Experiment 2: the error of the mean fell 31% in networks.
- **T5** sim 0.30; figures 24 network / 12 network; shared 1120
  - A `frontier/hypothesis-exchange-helps-mean-hurts-vote.md:88` [What is already tested] (direct) In a preregistered experiment with 1,120 people in groups of 35, seeing the average of four neighbours twice after a private first estimate cut the error of the group mean in all 24 networks, by 35% on average; a second experiment found 31% ([[becker-2019-wisdom-partisan-crowds]], sections Method a…
  - B `library/bench/becker-2019-wisdom-partisan-crowds.md:33` [Method] (own) Experiment 1 had 12 networks and 4 control groups per party, 1,120 people in total.

### kramer-2014-facebook-emotional-contagion

Orphan figures (5):
- **T2** `90 percent`, via direct: `cases/digital/facebook-emotional-contagion-2014.md:31` [Timeline] Per the paper, each emotional post had between a 10% and a 90% chance, set by user ID, of being left out of a given feed view ([[kramer-2014-facebook-emotional-contagion]], para 5).
- **T2** `0.02`, `0.001`, via direct: `cases/digital/facebook-emotional-contagion-2014.md:50` [Mechanisms that fired] Per the paper, the main effects had a Cohen's d of 0.02 and the smallest a d of 0.001 ([[kramer-2014-facebook-emotional-contagion]], para 11; para 15).
- **T2** `0.001`, via direct: `cases/digital/facebook-emotional-contagion-2014.md:62` [Strongest counter-account] They argue that a d of 0.001 is not negligible at Facebook's scale and, by their estimate, matched hundreds of thousands of emotion expressions in status updates per day in early 2013 ([[kramer-2014-facebook-emotional-contagion]], para 15).
- **T2** `0.001`, via direct: `cases/digital/facebook-emotional-contagion-2014.md:81` [What was foreseeable] With 689,003 users, per the paper, very small differences pass a significance test; the authors report effects as small as d = 0.001 ([[kramer-2014-facebook-emotional-contagion]], para 5; para 15).

### lewandowsky-2019-science-by-social-media

Conflicts (5 pairs, 5 groups):
- **T5** sim 0.64; figures 16 point / 0.36 point; 16 point / 0.39 point
  - A `frontier/hypothesis-synthetic-majority-perception.md:117` [What is already tested] (carried) Comments that agreed with the post raised that estimate by about 16 points against comments that opposed it (same note, Key findings, Table 3 and footnote 4).
  - B `library/bench/lewandowsky-2019-science-by-social-media.md:97` [Key findings] (own) Comments that agreed with the post raised support for it by 0.36 and 0.39 points (computed by this note from Table 3).
- **T5** sim 0.41; figures 0.027 / 50.44; shared 0.115
  - A `frontier/hypothesis-synthetic-majority-perception.md:117` [What is already tested] (carried) The same comments moved the reader's own support for the post less, by partial eta squared .115 against .027 on different scales, and did not move climate attitudes in the full sample; the route to attitudes is an indirect path in a mediation model (same note, Key findings).
  - B `library/bench/lewandowsky-2019-science-by-social-media.md:95` [Key findings] (own) The post-by-comment interaction was F(1, 389) = 50.44, partial eta squared .115 (Results, Tests of experimental effects).
- **T5** sim 0.41; figures 0.115 / 10.75; shared 0.027
  - A `frontier/hypothesis-synthetic-majority-perception.md:117` [What is already tested] (carried) The same comments moved the reader's own support for the post less, by partial eta squared .115 against .027 on different scales, and did not move climate attitudes in the full sample; the route to attitudes is an indirect path in a mediation model (same note, Key findings).
  - B `library/bench/lewandowsky-2019-science-by-social-media.md:97` [Key findings] (own) Interaction F(1, 389) = 10.75, partial eta squared .027.
- **T6** sim 0.72; negated: climat
  - A `frontier/frontier-generative-ai-and-synthetic-crowds.md:346` [Unknown] (carried) The comments did not move climate attitudes in the full sample; the route to attitudes is an indirect path in a mediation model (same note, Key findings).
  - B `library/bench/lewandowsky-2019-science-by-social-media.md:79` [Thesis] (own) The paper's route from comments to climate attitudes is a small indirect path through perceived reader agreement, estimated in a mediation model.
- **T6** sim 0.72; negated: climat
  - A `library/bench/lewandowsky-2019-science-by-social-media.md:79` [Thesis] (own) The paper's route from comments to climate attitudes is a small indirect path through perceived reader agreement, estimated in a mediation model.
  - B `map/7-media-digital-crowds/ai/synthetic-consensus.md:111` [Evidence] (carried) The same comments moved readers' own support for the post less, and did not move climate attitudes in the full sample; the route to attitudes is an indirect path in a mediation model (same note, Key findings).

### mlakar-2026-consistent-minorities-tipping

Conflicts (1 pairs, 1 groups):
- **T4** sim 0.32; figures 30 / 37; shared 56
  - A `library/frontier-2020s/mlakar-2026-consistent-minorities-tipping.md:91` [Key findings] (own) - Preregistered outcome (full conversion only): 30 of 56 consistent groups (54%) and 22 of 56 inconsistent groups (39%); 52 of 112 overall (46%).
  - B `map/2-social-influence/minority-influence/minority-influence-and-conversion.md:61` [Boundary conditions] (carried) In that study, groups of 12 with a 25% bot minority, the two readings roughly cancelled: 37 of 56 groups with a consistent minority tipped against 28 of 56 with an inconsistent one, a total effect whose interval touches zero (same note, Method and Key findings).

Orphan figures (1):
- **T1** `35 percent`, via direct: `frontier/hypothesis-identity-tags-block-tipping.md:148` [Proposed test] - **Reported, not decisive:** p_N and p_P with intervals; the 35% arms; spontaneous switches in the 0% arms; the round at which each group first passes 0.5; earnings lost to mismatches; ratings of the minority as confident or uncompromising, the two paths in…

### ni-2014-ice-bucket-transmissibility

Orphan figures (5):
- **T2** `17000000 challenge`, `10000000000 times`, `440000000 people`, via direct: `cases/digital/ice-bucket-challenge-2014.md:42` [Timeline] Per Ni and colleagues, citing another report, more than 17 million challenge videos had been shared on Facebook alone and viewed more than 10 billion times by more than 440 million people ([[ni-2014-ice-bucket-transmissibility]], introduction, para 1).
- **T2** `145 challenge`, via direct: `cases/digital/ice-bucket-challenge-2014.md:43` [Timeline] Per Ni and colleagues, the authors viewed 145 challenge videos up to that date ([[ni-2014-ice-bucket-transmissibility]], section Data collection, para 1).
- **T2** `24 percent`, via direct: `cases/digital/ice-bucket-challenge-2014.md:64` [Mechanisms that fired] Per their results text, neither count, nor age, sex or occupation, was associated with transmission; net worth was missing for 24.0% of participants ([[ni-2014-ice-bucket-transmissibility]], section Results, para 1).

### allcott-2024-deactivation-2020-election

Conflicts (3 pairs, 3 groups):
- **T4** sim 0.31; figures 19857 facebook / 23377 user; shared 15
  - A `cases/digital/meta-election-studies-2020.md:87` [Strongest counter-account] (direct) The two trials do not test the same contrast: per the 2020 paper's full text, its primary samples of 19,857 Facebook and 15,585 Instagram users were limited to people on the platform over 15 minutes a day, and its control group also stayed off, for 1 week (…
  - B `frontier/review.md:637` [2. Algorithmic feeds] (direct) A one-third cut in like-minded content for 23,377 users ([[nyhan-2023-like-minded-sources]]), six weeks of deactivation, among people who used Facebook or Instagram more than 15 minutes a day, compared with a control group that deactivated for 1 week ([[allcott-2024-deactivation-2020-election]]), r…
- **T6** sim 0.81; negated: preregister
  - A `cases/digital/meta-election-studies-2020.md:111` [What stayed unpredictable] (direct) - That a possible drop in self-reported net Trump votes after Facebook deactivation would miss the preregistered threshold ([[allcott-2024-deactivation-2020-election]], abstract).
  - B `library/frontier-2020s/allcott-2024-deactivation-2020-election.md:104` [Key findings] (own) - A possible drop in self-reported net votes for Trump did not pass the preregistered threshold.
- **T6** sim 0.70; negated: preregister
  - A `cases/digital/meta-election-studies-2020.md:111` [What stayed unpredictable] (direct) - That a possible drop in self-reported net Trump votes after Facebook deactivation would miss the preregistered threshold ([[allcott-2024-deactivation-2020-election]], abstract).
  - B `frontier/frontier-feeds-and-polarization.md:210` [Unknown] (direct) Six weeks off Facebook or Instagram, set against one week off, left turnout near zero, and a possible drop in self-reported net votes for Trump after Facebook deactivation did not pass the preregistered threshold ([[allcott-2024-deactivation-2020-election]], Key findings).

### cinelli-2020-covid-infodemic

Conflicts (4 pairs, 4 groups):
- **T6** sim 0.82; negated: spread
  - A `frontier/hypothesis-fact-check-selection-spread-gap.md:94` [What is already tested] (direct) On five platforms, reliable and questionable sources spread in the same pattern ([[cinelli-2020-covid-infodemic]], section Key findings).
  - B `library/frontier-2020s/cinelli-2020-covid-infodemic.md:35` [Key findings] (own) - Reliable and questionable sources showed no difference in spreading pattern.
- **T6** sim 0.75; negated: spread
  - A `frontier/hypothesis-fact-check-selection-spread-gap.md:94` [What is already tested] (direct) On five platforms, reliable and questionable sources spread in the same pattern ([[cinelli-2020-covid-infodemic]], section Key findings).
  - B `ledger/claims/false-news-spreads-faster-than-true.md:25` [Why this grade] (direct) [[cinelli-2020-covid-infodemic]] compared reliable and questionable sources on five platforms during the early pandemic and found no difference in spreading pattern.
- **T6** sim 0.74; negated: spread
  - A `ledger/claims/false-news-spreads-faster-than-true.md:25` [Why this grade] (direct) [[cinelli-2020-covid-infodemic]] compared reliable and questionable sources on five platforms during the early pandemic and found no difference in spreading pattern.
  - B `library/frontier-2020s/cinelli-2020-covid-infodemic.md:28` [Thesis] (own) During the early pandemic, content from questionable sources and from reliable sources spread in the same way.
- **T6** sim 0.72; negated: spread
  - A `cases/digital/covid-infodemic-2020.md:118` [Sources] (direct) - [[cinelli-2020-covid-infodemic]]: questionable and reliable sources spread alike on five platforms.
  - B `library/frontier-2020s/cinelli-2020-covid-infodemic.md:35` [Key findings] (own) - Reliable and questionable sources showed no difference in spreading pattern.

### dezeeuw-2020-tracing-normiefication

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.70; direction preceded~after (post)
  - A `cases/digital/qanon-2017-2021.md:74` [Timeline] (direct) De Zeeuw and colleagues give no date but give the order: 4chan activity fell sharply once Q began posting on 8chan, and deletions of Q's 4chan posts preceded the move ([[dezeeuw-2020-tracing-normiefication]], section Q-native hotspots: 4chan and 8chan; section Platform governance).
  - B `library/frontier-2020s/dezeeuw-2020-tracing-normiefication.md:36` [Key findings] (own) - Section "Q-native hotspots: 4chan and 8chan": 4chan activity peaked right after Q's first posts and fell sharply once Q began posting on 8chan; 8chan grew after that.

Orphan figures (1):
- **T2** `47 percent`, via direct: `cases/digital/qanon-2017-2021.md:91` [Timeline] On YouTube, de Zeeuw and colleagues report that 47% of their 5,352 collected videos became unavailable between December 2019 and October 2020, for mixed reasons that include bans and uploader deletions; that is not a removal count ([[dezeeuw-2020-tracing-normiefication]], section Platform governanc…

### dim-2025-social-media-analysts-skill

Conflicts (2 pairs, 2 groups):
- **T4** sim 0.83; figures 9.7 percent / 8.37 percent; shared 5
  - A `frontier/hypothesis-finfluencer-audience-ignores-accuracy.md:89` [What is already tested] (carried) Authors above the median for popularity were more often of the high-skill type, 15.4% against 9.7%, a gap significant at the 5% level on a one-sided bootstrap test (same note, section Key findings; Table 4, Panel B, p. 3094).
  - B `frontier/hypothesis-forum-fame-dilutes-signal.md:218` [What is already tested] (carried) Authors above the median for time on the site were less often of the high-skill type, 8.37% against 20.23%, with mean ability 0.0010 against 0.0015; both gaps are significant at the 5% level on a one-sided bootstrap test (same note, section Key findings; Table 4, Panel B, p. 3094; p. 3095).
- **T6** sim 0.86; negated: form, long
  - A `frontier/hypothesis-forum-fame-dilutes-signal.md:218` [What is already tested] (direct) [[dim-2025-social-media-analysts-skill]] studied long-form articles on the same platform, 2005 to 2019.
  - B `library/frontier-2020s/jin-2026-learning-digital-crowd.md:71` [Replication and critique] (direct) - It covers comments, not the long-form articles studied in [[dim-2025-social-media-analysts-skill]] on the same platform.

Orphan figures (1):
- **T2** `18700`, via direct: `frontier/hypothesis-forum-fame-dilutes-signal.md:267` [Proposed test] Over 2005 to 2019 it had 280,514 long-form articles ([[dim-2025-social-media-analysts-skill]], section II.A), about 18,700 a year on average.

### douven-2026-llm-crowds

Conflicts (6 pairs, 2 groups):
- **T4** sim 0.49; figures 208 question / 203 question
  - A `frontier/hypothesis-model-ensembles-share-errors.md:147` [What is already tested] (carried) The market stayed more accurate, in a comparison run on the 208-question set, not on the clean questions (same section).
  - B `library/frontier-2020s/douven-2026-llm-crowds.md:148` [Key findings] (own) It scored 0.231 on 203 questions of the first set, against 0.265 for the 15-model mean on the same questions, and 0.243 on the clean subset.
  - same figures in 4 more pair(s): `frontier/frontier-collective-intelligence-and-forecasting.md:199`, `frontier/frontier-collective-intelligence-and-forecasting.md:204`, `frontier/hypothesis-model-ensembles-share-errors.md:198`, `frontier/review.md:828`
- **T4** sim 0.38; figures 0.313 / 0.266
  - A `frontier/hypothesis-model-ensembles-share-errors.md:147` [What is already tested] (carried) On those 94, the plain mean of the 15 models scored a Brier of 0.313 and the median 0.343; two learned mixes scored 0.241 and 0.264 (same note, section Key findings).
  - B `library/frontier-2020s/douven-2026-llm-crowds.md:149` [Key findings] (own) The closing market price scored 0.098 against 0.266 for the model mean.

### go-2026-coordinated-llm-comments

Conflicts (1 pairs, 1 groups):
- **T2** sim 0.32; figures 1000 us / 393 us; 20 comment / 393 us; 20 comment / 100 reader; not in source note: b:100 reader, b:393 us
  - A `frontier/frontier-generative-ai-and-synthetic-crowds.md:333` [Suspected] (direct) One study, 1,000 US adults, six conditions, news articles with 20 comments each ([[go-2026-coordinated-llm-comments]], pp. 42363-42364).
  - B `frontier/review.md:760` [6. Synthetic consensus] (carried) Planted comments written by people did move a perceived share: 393 US adults read a blog post with a unanimous thread of ten comments under ten invented names, and agreeing comments raised their estimate of how many of every 100 readers backed the post by about 16 points against opposing comments.

### groh-2024-political-deepfake-detection

Conflicts (2 pairs, 2 groups):
- **T4** sim 0.52; figures 72 percent / 64 percent; 72 percent / 69 percent; 72 percent / 81 percent; shared 57, 85, 86
  - A `frontier/review.md:751` [6. Synthetic consensus] (direct) One team, five preregistered experiments, 2,215 people: about 57% accuracy for transcripts, 85-86% for video with audio, 72% for text-to-speech fakes ([[groh-2024-political-deepfake-detection]]).
  - B `library/frontier-2020s/groh-2024-political-deepfake-detection.md:53` [Key findings] (own) - Accuracy rose with richer formats in Experiment 1a: about 57% for transcripts, 64% for silent video, 69% for silent video with subtitles, 81% for audio, 85-86% for video with audio.
- **T4** sim 0.49; figures 85 percent / 83 percent; shared 72, 86
  - A `frontier/review.md:751` [6. Synthetic consensus] (direct) One team, five preregistered experiments, 2,215 people: about 57% accuracy for transcripts, 85-86% for video with audio, 72% for text-to-speech fakes ([[groh-2024-political-deepfake-detection]]).
  - B `library/frontier-2020s/groh-2024-political-deepfake-detection.md:54` [Key findings] (own) - In Experiment 2, real videos were judged correctly 86% of the time, voice-actor fakes 83%, and text-to-speech fakes 72% (Results, Experiment 1a and 2 accuracy paragraph).

### martino-2022-functional-tic-registry

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.74; shared 60; negated: content
  - A `frontier/hypothesis-tic-wave-recedes-with-restrictions.md:216` [Why it is plausible] (carried) In the registry, almost 60% of 294 patients reported exposure to tic content; the other 40% or so did not report it, and whether they never saw such content is not stated.
  - B `ledger/claims/mass-social-media-induced-illness.md:24` [Why this grade] (direct) - In [[martino-2022-functional-tic-registry]] almost 60% of patients reported exposure to tic content.

Orphan figures (1):
- **T1** `100 percent`, via direct: `library/frontier-2020s/hull-2021-tics-tiktok.md:51` [Replication and critique] The larger registry in [[martino-2022-functional-tic-registry]] found that almost 60% of 294 patients reported such exposure, which is lower than the 100% here and suggests selection in small series.

### mitchell-2002-limited-arbitrage

Conflicts (2 pairs, 2 groups):
- **T3** sim 0.52; direction less~larger (parent)
  - A `ledger/claims/limits-to-arbitrage-let-mispricing-persist.md:28` [Why this grade] (direct) - [[mitchell-2002-limited-arbitrage]]: 82 cases where a parent was worth less than its stake in a subsidiary.
  - B `library/bench/lamont-2003-carve-outs.md:43` [Replication and critique] (direct) - [[mitchell-2002-limited-arbitrage]] studies a larger set of parent and subsidiary cases and finds real risks for the arbitrageur.
- **T6** sim 0.78; negated: parent
  - A `library/bench/battalio-2006-options-bubble.md:44` [Replication and critique] (direct) - It does not address the parent and subsidiary gaps in [[mitchell-2002-limited-arbitrage]].
  - B `map/6-markets/sentiment/limits-to-arbitrage.md:64` [Real example] (direct) Parent and subsidiary gaps, as documented in [[mitchell-2002-limited-arbitrage]].

### nyc-doi-2020-nypd-floyd-protests

Orphan figures (4):
- **T2** `330 damaged`, `82000000 dollar`, via direct: `cases/movements/black-lives-matter-2020.md:41` [Timeline] The inquiry gives two additional deaths, about 330 damaged buildings and an estimated 82 million dollars of property damage in Minneapolis ([[nyc-doi-2020-nypd-floyd-protests]], p. 7).
- **T2** `330 damaged`, `82000000 dollar`, via direct: `cases/movements/black-lives-matter-2020.md:85` [Rival explanations] Minneapolis alone had about 330 damaged buildings and an estimated 82 million dollars of damage, per the NYC inquiry ([[nyc-doi-2020-nypd-floyd-protests]], p. 7).

### simoiu-2019-wisdom-at-scale

Conflicts (2 pairs, 2 groups):
- **T3** sim 0.53; direction few~most (confident)
  - A `library/bench/simoiu-2019-wisdom-at-scale.md:90` [What it changes in the map] (own) A shown running consensus lowered crowd rank and locked in bad starts; showing a few recent or confident answers did not.
  - B `map/5-judgment-uncertainty/vigilance-wisdom/wisdom-of-crowds.md:59` [Evidence] (carried) Showing the three most recent or most confident answers did not differ from control.
- **T5** sim 0.59; figures 20 question / 1707 people; 20 question / 510000 answer; shared 1000
  - A `library/bench/simoiu-2019-wisdom-at-scale.md:62` [Method] (own) 1,000 questions in 50 domains of 20 questions each: 20 domains with numerical (open-ended) answers and 30 with categorical answers (p. 173; Table 3 caption, p. 177).
  - B `map/5-judgment-uncertainty/vigilance-wisdom/wisdom-of-crowds.md:59` [Evidence] (direct) - [[simoiu-2019-wisdom-at-scale]]: 1,000 questions in 50 domains, 1,707 people, about 510,000 answers (Method).

### us-senate-2021-capitol-attack-security-review

Orphan figures (4):
- **T2** `200 proud`, `300`, via direct: `cases/movements/capitol-january-6-2021.md:45` [Timeline] The Senate report says Capitol Police knew of large crowds at the Capitol, including about 200 Proud Boys, and notes that an AP report gives about 300 ([[us-senate-2021-capitol-attack-security-review]], p. 22, note 65).
- **T2** `75 minute`, via direct: `cases/movements/capitol-january-6-2021.md:46` [Timeline] Per the Senate report, the President speaks for about 75 minutes, repeats fraud claims and encourages supporters to go to the Capitol; crowds start leaving the Ellipse for the Capitol before he finishes ([[us-senate-2021-capitol-attack-security-review]], p. 22).
- **T2** `02:11 time`, via direct: `cases/movements/capitol-january-6-2021.md:49` [Timeline] The Senate report: about 2:11 p.m. rioters smash first-floor windows and enter, and the Senate recesses at 2:13 p.m., two minutes later ([[us-senate-2021-capitol-attack-security-review]], pp. 24-25).

### velez-2026-stealth-ai-persuasion

Conflicts (1 pairs, 1 groups):
- **T5** sim 0.41; figures 0.068 standard / 0.034 s; shared 0.36
  - A `frontier/hypothesis-ai-persuasion-attention-cap.md:145` [Why the threshold is one half, not one tenth] (direct) The preregistered complier estimate sizes the second cut: among people reached because of assignment, the effect was 0.068 standard deviations against 0.36 for one overt chat, about a fifth ([[velez-2026-stealth-ai-persuasion]], Key findings, complier estimate).
  - B `frontier/hypothesis-ai-persuasion-edge-fades.md:223` [What is already tested] (direct) The effect was 0.034 s.d., against 0.36 for one overt chat ([[velez-2026-stealth-ai-persuasion]], section Key findings).

Orphan figures (3):
- **T3** `25 point`, `0.7`, `17.9 point`, via name: `frontier/hypothesis-ai-persuasion-attention-cap.md:174` [Proposed test] 25 points; correlation 0.7 between intake and two-day scores, so a residual s.d. of about 17.9 points; a two-day forced effect F of 5 points; a true ratio of one third, the Velez five-week exposure share.

### aral-2012-influential-susceptible

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.52; direction more~less (influential)
  - A `library/bench/aral-2012-influential-susceptible.md:28` [Thesis] (own) Some people really are more influential, and they sit together in the network.
  - B `map/4-collective-dynamics/networks/network-degree-and-hubs.md:46` [Evidence] (carried) Influential people were less susceptible than others and clustered together in the network.

### card-2008-tipping-segregation

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.53; direction minority~most (city)
  - A `library/bench/card-2008-tipping-segregation.md:26` [Method] (own) The authors look for a jump in later white population change at a candidate minority share in each city.
  - B `map/4-collective-dynamics/thresholds-tipping/schelling-tipping.md:55` [Real example] (direct) One found tipping-like jumps in white population flows in most cities studied ([[card-2008-tipping-segregation]]).

### cftc-2022-ftx-complaint

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.53; direction held~failed (asset)
  - A `cases/markets/crypto-cycle-2021.md:135` [Rival explanations] (direct) The regulator alleges customer assets were held by a trading firm and mixed with its funds ([[cftc-2022-ftx-complaint]], para 4).
  - B `library/frontier-2020s/cftc-2022-ftx-complaint.md:29` [Thesis] (own) The regulator alleges that the FTX exchange failed because customer assets were taken and used by its sister trading firm, not because of a market panic alone.

### cornelli-2023-crypto-shocks-retail-losses

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.74; direction less~above (bitcoin)
  - A `frontier/hypothesis-run-chatter-follows-large-exits.md:172` [What is already tested] (carried) - **Who held less bitcoin, by wallet size.**
  - B `library/frontier-2020s/cornelli-2023-crypto-shocks-retail-losses.md:73` [Key findings] (own) - Selling: in the days after both shocks, bitcoin held in wallets above 1,000 bitcoin fell, while bitcoin held in medium wallets, and still more in small wallets, rose (p. 3; Graph 1.C).

### dasgupta-2011-trade-persistence

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.59; direction outperform~underperform (sold)
  - A `library/bench/dasgupta-2011-trade-persistence.md:37` [Key findings] (own) - Stocks sold persistently outperform stocks bought persistently at long horizons.
  - B `map/6-markets/microstructure/positioning-and-crowding.md:50` [Evidence] (direct) - [[dasgupta-2011-trade-persistence]]: stocks bought by institutions for several quarters in a row later underperform stocks sold persistently.

### ferrara-2015-measuring-emotional-contagion

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.55; direction positive~negative (exposur)
  - A `library/bench/ferrara-2015-measuring-emotional-contagion.md:30` [Key findings] (own) - Positive posts followed exposure to 4.50% more positive content than baseline.
  - B `map/3-emotion-identity/emotional-contagion/digital-emotion-contagion.md:47` [Evidence] (carried) Negative posts followed exposure to 4.34% more negative content than baseline.

### fishkin-2021-america-one-room

Orphan figures (1):
- **T1** `500 voter`, via direct: `ledger/claims/group-polarization-in-deliberation.md:24` [Why this grade] [[fishkin-2021-america-one-room]] found large depolarization among more than 500 voters, but in mixed groups, so it marks a limit and does not contradict the claim.

### forssberg-2019-pre-movement-time

Conflicts (1 pairs, 1 groups):
- **T4** sim 0.52; figures 46.6 s / 44 s
  - A `frontier/frontier-crowd-safety-and-dynamics.md:192` [Suspected] (direct) A library lead points the same way for staff: in night-club drills, mean pre-movement time was 46.6 s with active staff against 65.4 s with passive staff, but each is one drill, and alarm type also differed between them (voice against siren) ([[forssberg-2019-pre-movement-time]], Key findings, Tabl…
  - B `frontier/hypothesis-staff-guidance-cuts-delay.md:148` [Strongest counter-evidence] (direct) In cinema drills, mean pre-movement time was 44.0 s under a voice alarm (891 people, 14 drills) against 32.5 s under a bell (880 people, 10 drills) ([[forssberg-2019-pre-movement-time]], section Key findings, Tables 3 and 6).

Orphan figures (1):
- **T3** `29 percent`, via carried: `frontier/hypothesis-staff-guidance-cuts-delay.md:175` [Proposed test] It is smaller than the gap of about 29% in that study's confounded night-club pair, so the test is sized for an effect below the one that pair hints at.

### gauthier-2026-x-feed-algorithm

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.78; negated: direction
  - A `frontier/hypothesis-hostile-content-dose.md:184` [What is already tested] (carried) Affective polarization did not move in either direction; the text calls these precisely estimated nulls.
  - B `library/frontier-2020s/gauthier-2026-x-feed-algorithm.md:52` [Key findings] (own) - Affective polarization and partisanship: the text describes precisely estimated nulls in both directions.

Orphan figures (2):
- **T3** `408 percent`, `508 percent`, via name: `frontier/hypothesis-hostility-edge-from-ranking.md:253` [What is already tested] The ranked X feed shows posts with about five to six times the likes, reposts and comments (increases of 408% to 508%; Gauthier full text, above).

### hartung-2025-msmi-tic-followup

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.62; direction change~null (social)
  - A `frontier/hypothesis-tic-wave-recedes-with-restrictions.md:216` [Why it is plausible] (direct) [[hartung-2025-msmi-tic-followup]] found that change in daily social media time did not predict outcome, which weakens a simple dose model; that measure is total social media time, not time on tic content ([[hartung-2025-msmi-tic-followup]], section Key findings).
  - B `library/frontier-2020s/hartung-2025-msmi-tic-followup.md:45` [Replication and critique] (own) The null result for social media time weakens a simple dose model of exposure.

### horta-ribeiro-2023-parler-deplatforming

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.55; direction fall~gained (fring)
  - A `frontier/frontier-misinformation-and-correction.md:242` [Suspected] (direct) When Parler went offline, its prior users visited other fringe sites more, and their total fringe activity did not fall significantly ([[horta-ribeiro-2023-parler-deplatforming]], Key findings).
  - B `library/frontier-2020s/horta-ribeiro-2023-parler-deplatforming.md:41` [Key findings] (own) During the shutdown, other fringe sites gained so much that total fringe activity was higher than before.

### huang-2023-ai-persuasion-meta-analysis

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.71; direction weaker~better (ai)
  - A `ledger/claims/llms-persuade-as-well-as-humans.md:212` [Why this grade] (direct) [[huang-2023-ai-persuasion-meta-analysis]] found AI weaker than humans on behavioural intentions.
  - B `library/frontier-2020s/huang-2023-ai-persuasion-meta-analysis.md:49` [Key findings] (own) - On behavioural intentions alone, humans did better than AI.

### hull-2021-tics-tiktok

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.59; direction after~before (onset)
  - A `cases/digital/tiktok-tics-2021.md:72` [Rival explanations] (direct) In the two patient sources that report exposure, it was reported after onset, with no comparison group ([[hull-2021-tics-tiktok]], abstract; [[martino-2022-functional-tic-registry]], abstract).
  - B `ledger/claims/mass-social-media-induced-illness.md:22` [Why this grade] (direct) - All six patients in [[hull-2021-tics-tiktok]] reported exposure to one online personality before onset.

### jack-2023-tic-incidence-covid

Orphan figures (3):
- **T2** `6.5`, via direct: `frontier/hypothesis-tic-wave-recedes-with-restrictions.md:191` [Hypothesis] The published 2021 rate is 13.1 per 10,000 person-years ([[jack-2023-tic-incidence-covid]], section Key findings), so half of it is about 6.5; the test uses the re-extracted 2021 rate (see Precondition).
- **T2** `52 first`, via direct: `frontier/hypothesis-tic-wave-recedes-with-restrictions.md:195` [Hypothesis] With about 52 first records a month (628 in 2021; [[jack-2023-tic-incidence-covid]], section Key findings), the month of a peak cannot be located well: if the true peak sat near either end of the window, noise alone would decide the result.
- **T3** `6.5`, via carried: `frontier/hypothesis-tic-wave-recedes-with-restrictions.md:237` [Proposed test] The claim needs a further fall from there to below about 6.5, which is still above the 2015-2019 rate of 2.5.

### kakhbod-2023-finfluencers

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.51; direction followed~before (optimistic)
  - A `library/frontier-2020s/kakhbod-2023-finfluencers.md:112` [What it changes in the map] (own) The optimistic tweets followed by price reversals in the 2025 version bear on the price-pressure-then-reversal step.
  - B `map/6-markets/retail-era/finfluencers.md:53` [Mechanism] (direct) In the May 2025 revision, the low-skill accounts' tweets are overly optimistic and come before price reversals ([[kakhbod-2023-finfluencers]]).

### kennedy-2026-confidence-scientists-2025-wave

Conflicts (2 pairs, 2 groups):
- **T4** sim 0.38; figures 64 percent / 77 percent; 64 percent / 76 percent
  - A `library/frontier-2020s/kennedy-2026-confidence-scientists-2025-wave.md:47` [Key findings] (own) - White Republicans: 64% at least a fair amount, against 85% in April 2020.
  - B `library/frontier-2020s/tyson-2024-trust-scientists-policymaking.md:128` [Replication and critique] (direct) Its figures are recorded in [[kennedy-2026-confidence-scientists-2025-wave]]: 77% had at least a fair amount of confidence, against 76% here; Democrats 90% and Republicans 65%, both largely unchanged from this wave, with a party gap the report calls broadly similar in every survey since 2021.
- **T5** sim 0.40; figures 49 percent / 76 percent; shared 77
  - A `library/frontier-2020s/kennedy-2026-confidence-scientists-2025-wave.md:43` [Key findings] (own) - 77% have at least a fair amount of confidence: 28% a great deal and 49% a fair amount.
  - B `library/frontier-2020s/tyson-2024-trust-scientists-policymaking.md:128` [Replication and critique] (direct) Its figures are recorded in [[kennedy-2026-confidence-scientists-2025-wave]]: 77% had at least a fair amount of confidence, against 76% here; Democrats 90% and Republicans 65%, both largely unchanged from this wave, with a party gap the report calls broadly similar in every survey since 2021.

### kim-2015-network-targeting-trial

Conflicts (2 pairs, 1 groups):
- **T3** sim 0.53; direction most~few (peopl)
  - A `ledger/claims/influencers-start-cascades.md:36` [Why this grade] (carried) Seeding the people with the most ties did no better than random seeding for either product tested.
  - B `library/bench/kim-2015-network-targeting-trial.md:30` [Thesis] (own) If seeding a few people can spread a behaviour, who should be seeded?
  - same figures in 1 more pair(s)

### kirk-2025-relationship-seeking-ai

Orphan figures (1):
- **T1** `981 person`, via direct: `map/7-media-digital-crowds/ai/companion-bots.md:76` [Boundary conditions] Both used general-purpose models, ChatGPT and a steered Llama-3.1-70B, not a companion app. The 981-person trial had no arm without a chatbot; the 2,028-person trial compared variants of one model with each other ([[kirk-2025-relationship-seeking-ai]], Method, v2 pp. 2-3).

### matthes-2018-spiral-silence-meta

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.52; direction better~weaker (link)
  - A `library/bench/hampton-2014-social-media-spiral.md:39` [Replication and critique] (direct) The size of the general link is better taken from [[matthes-2018-spiral-silence-meta]], which found r = .10 across 66 studies and no online-offline difference.
  - B `library/bench/matthes-2018-spiral-silence-meta.md:33` [Key findings] (own) - The link was not weaker online than offline.

### maybin-2017-attention-span-myth

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.50; direction followed~led (back)
  - A `ledger/claims/the-8-second-attention-span.md:24` [Why this grade] (direct) [[maybin-2017-attention-span-myth]] followed the figure back through the press to a 2015 Microsoft Canada marketing report.
  - B `library/bench/maybin-2017-attention-span-myth.md:34` [Key findings] (own) - Press coverage led back to a 2015 report by Microsoft Canada's Consumer Insights team, which surveyed 2,000 Canadians and recorded brain activity in 112 people.

### mehrvarz-2021-mina-trauma-management

Orphan figures (3):
- **T3** `700`, via name: `cases/physical/mina-hajj-crush-2015.md:50` [Mechanisms that fired] A toll of 700 (Saudi ministry, day one) to at least 2,431 (Mehrvarz abstract) in one incident fits.
- **T3** `700`, via name: `cases/physical/mina-hajj-crush-2015.md:77` [Rival explanations] The toll ranges threefold, from 700 (Saudi ministry, day one) to at least 2,431 (Mehrvarz abstract).
- **T3** `860`, via name: `cases/physical/mina-hajj-crush-2015.md:77` [Rival explanations] The Saudi day-one injured count, over 860, is below the 1,633 referrals to one Iranian team in the Mehrvarz abstract.

### mullen-1994-cohesiveness-decision-quality

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.56; direction worse~more (leader)
  - A `ledger/claims/groupthink-causes-fiascos.md:21` [Why this grade] (carried) Cohesive groups decided worse when a directive leader was also present, as group size grew, and mainly when cohesion meant liking one another.
  - B `map/2-social-influence/group-decisions/groupthink.md:45` [Mechanism] (carried) Cohesion adds harm mainly when a directive leader is present, and more when it rests on personal liking.

### potter-2003-letters-fcc-war-worlds

Orphan figures (3):
- **T2** `2000 call`, `15 minute`, via direct: `cases/digital/war-of-the-worlds-1938.md:31` [Timeline] Potter reports that the New York Times switchboard counted 875 calls, and that news stories of the time estimated more than 2,000 calls to New York police headquarters within one 15-minute span ([[potter-2003-letters-fcc-war-worlds]], para 5).
- **T3** `50 percent`, via name: `cases/digital/war-of-the-worlds-1938.md:86` [What was foreseeable] Potter reports that CBS and AIPO surveys found 40 to 50 percent of listeners tuned in late (para 12).

### ssci-2019-russian-social-media

Conflicts (2 pairs, 2 groups):
- **T5** sim 0.50; figures 470 facebook / 61500; 80000 post / 61500; shared 10400000
  - A `frontier/frontier-generative-ai-and-synthetic-crowds.md:321` [Shown] (direct) Scale: [[mueller-2019-russian-interference-report]] records 470 Facebook accounts, 80,000 posts and a platform estimate of up to 126 million people reached; [[ssci-2019-russian-social-media]] counts 10.4 million tweets; [[linvill-2020-troll-factories]] describes five account types.
  - B `library/bench/ssci-2019-russian-social-media.md:77` [Key findings] (own) Facebook posts numbered over 61,500, Instagram posts 116,000, and tweets 10.4 million.
- **T5** sim 0.41; figures 61500 facebook / 470 facebook; 61500 facebook / 80000 post; 116000 instagram / 470 facebook; shared 10400000
  - A `cases/digital/ira-troll-farm-2016.md:200` [What stayed unpredictable] (direct) The Senate committee gives 10.4 million tweets, over 61,500 Facebook posts and 116,000 Instagram posts ([[ssci-2019-russian-social-media]], p. 7, finding 5).
  - B `frontier/frontier-generative-ai-and-synthetic-crowds.md:321` [Shown] (direct) Scale: [[mueller-2019-russian-interference-report]] records 470 Facebook accounts, 80,000 posts and a platform estimate of up to 126 million people reached; [[ssci-2019-russian-social-media]] counts 10.4 million tweets; [[linvill-2020-troll-factories]] describes five account types.

Orphan figures (1):
- **T2** `84 percent`, via direct: `cases/digital/ira-troll-farm-2016.md:145` [Timeline] The Senate committee gives Instagram up 238 percent, Facebook 59 percent, Twitter 52 percent and YouTube citations 84 percent ([[ssci-2019-russian-social-media]], p. 8, finding 8).

### stray-2026-prosocial-ranking-challenge

Conflicts (1 pairs, 1 groups):
- **T4** sim 0.49; figures 1.5 / 1.2; shared 1.1
  - A `frontier/hypothesis-hostility-edge-from-ranking.md:314` [Searched] (direct) Re-read the [[gruning-2026-nextdoor-filtering]] and [[stray-2026-prosocial-ranking-challenge]] notes as rewritten from full text: neither splits users' engagement by attack and praise; the Challenge's engagement rates on toxic and on political or civic posts are preregistered and pending (supplemen…
  - B `library/frontier-2020s/stray-2026-prosocial-ranking-challenge.md:105` [Replication and critique] (own) - **Preregistered against pending** (supplementary text 1.1 to 1.2).

Orphan figures (1):
- **T2** `13900`, via direct: `frontier/hypothesis-hostile-content-dose.md:240` [Proposed test] - **Feasibility:** the Challenge drew 17,095 installs ([[stray-2026-prosocial-ranking-challenge]], section Method), so 13,900 is within reach.

### thomas-2023-disrupting-hate-deplatforming

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.68; direction more~less (hate)
  - A `frontier/hypothesis-superspreader-supply-substitution.md:180` [Why it is plausible] (direct) - For it in the short term, and for another kind of content: just after Facebook removed the core members of hate organizations, the quartile of the audience that had watched them most viewed and posted more hate ([[thomas-2023-disrupting-hate-deplatforming]], section Key findings).
  - B `library/frontier-2020s/thomas-2023-disrupting-hate-deplatforming.md:66` [Thesis] (own) When Facebook removed the core members of hate organizations all at once, the people who had been watching those members saw and posted less hate on average.

### us-doj-2016-neshoba-murders-report

Orphan figures (3):
- **T2** `01:00 time`, `01:30 time`, via direct: `cases/movements/freedom-summer-1964.md:56` [Timeline] Between about 1:00 and 1:30 a.m. on 22 June, per the report, the killers leave the farm, and their victims' car is set on fire in a swamp ([[us-doj-2016-neshoba-murders-report]], p. 8).
- **T2** `22 people`, via direct: `cases/movements/freedom-summer-1964.md:60` [Timeline] The report's note 3 says 22 people were charged in all ([[us-doj-2016-neshoba-murders-report]], p. 4).

### van-de-rijt-2019-self-correcting

Conflicts (1 pairs, 1 groups):
- **T3** sim 0.54; direction better~worse (option)
  - A `ledger/claims/social-influence-makes-hits-unpredictable.md:29` [Why this grade] (carried) In reanalysed experiments and a new one run to convergence, the better option won.
  - B `map/4-collective-dynamics/feedback/feedback-loops.md:51` [Best counter-evidence] (direct) - [[van-de-rijt-2019-self-correcting]] reanalysed experiments where early signals favoured the worse option and ran a new one to convergence.

### altay-2022-quantifying-infodemic

Conflicts (2 pairs, 2 groups):
- **T5** sim 0.63; figures 14 percent / 6.8 percent; 2.3 percent / 6.8 percent; 14 percent / 1.4 percent
  - A `frontier/frontier-misinformation-and-correction.md:228` [Shown] (direct) [[altay-2022-quantifying-infodemic]], four countries, 2017 to 2021: untrustworthy outlets drew 2.3% of visits on the web and 14.0% of engagement on Facebook.
  - B `library/frontier-2020s/altay-2022-quantifying-infodemic.md:61` [Key findings] (own) - Outlets that often publish false content: 1.4% of web visits and 6.8% of Facebook engagement.
- **T5** sim 0.58; figures 2.3 percent / 6.8 percent; 14 percent / 6.8 percent
  - A `frontier/frontier-pandemic-collective-behaviour.md:256` [Shown] (direct) [[altay-2022-quantifying-infodemic]], four countries, 2017 to 2021: untrustworthy outlets drew 2.3% of web visits overall; their share of Facebook engagement was 14.0%.
  - B `library/frontier-2020s/altay-2022-quantifying-infodemic.md:61` [Key findings] (own) - Outlets that often publish false content: 1.4% of web visits and 6.8% of Facebook engagement.

### bass-1969-new-product-growth

Orphan figures (2):
- **T3** `20 percent`, `30 percent`, via carried: `map/4-collective-dynamics/diffusion/bass-diffusion-model.md:49` [Best counter-evidence] In typical marketing settings, market size can be underestimated by 20% and imitation overestimated by 30%.

### bond-1996-culture-conformity

Conflicts (2 pairs, 1 groups):
- **T4** sim 0.59; figures 133 asch-type / 125 asch-type
  - A `ledger/claims/asch-minority-yields-to-wrong-majority.md:21` [Why this grade] (direct) [[bond-1996-culture-conformity]] is a meta-analysis of 133 Asch-type studies from 17 countries and still finds the effect.
  - B `library/core-50/bond-1996-culture-conformity.md:42` [Replication and critique] (own) - Bond followed up on majority size with a meta-analysis of 125 Asch-type studies (2005, 10.1177/1368430205056464; abstract read at https://api.openalex.org/works/doi:10.1177/1368430205056464).
  - same figures in 1 more pair(s): `ledger/claims/conformity-under-ambiguity-and-unanimity.md:20`

### brady-2026-redesigning-algorithms-norms

Conflicts (1 pairs, 1 groups):
- **T4** sim 0.34; figures 4.39 point / 3.75 point
  - A `frontier/hypothesis-hostility-edge-from-ranking.md:242` [What is already tested] (carried) The supplementary conditional models show a different pattern for ranked against time-ordered: engagement with intergroup posts 0.51 percentage points higher, with negative-valence posts 4.39 points lower, with toxic posts 1.56 points lower (same note, Key findings, SI p. 185-186).
  - B `library/frontier-2020s/brady-2026-redesigning-algorithms-norms.md:48` [Key findings] (own) On a 0-100% scale, EB users perceived less toxic content before the election, 3.75 points lower (p = .005), but not after (1.28 lower, p = .381) (SI p. 153, section 7.5).

### bundestag-1994-enquete-sed-diktatur

Orphan figures (2):
- **T2** `100000 signature`, via direct: `cases/movements/leipzig-monday-demonstrations-1989.md:48` [Timeline] The inquiry says the founding call of one of them, New Forum, gathered about two hundred thousand signatures ([[bundestag-1994-enquete-sed-diktatur]], p. 208).
- **T2** `1000 people`, via direct: `cases/movements/leipzig-monday-demonstrations-1989.md:50` [Timeline] Per the inquiry, police act brutally at the anniversary demonstrations and arrest more than one thousand people; the passage does not say in which cities ([[bundestag-1994-enquete-sed-diktatur]], p. 91; [[bundestag-1994-enquete-sed-diktatur]], p. 209).

### choi-2025-itaewon-bystander-cpr

Conflicts (1 pairs, 1 groups):
- **T4** sim 0.41; figures 218 patient / 217; 218 patient / 228 filmed; shared 59
  - A `cases/physical/itaewon-crush-2022.md:41` [Timeline] (direct) Per the Choi 2025 abstract, ambulance crews attend 218 patients, and the median ambulance response time is 59 minutes ([[choi-2025-itaewon-bystander-cpr]], abstract).
  - B `frontier/frontier-crowd-safety-and-dynamics.md:206` [Unknown] (direct) One registry study raises the question: median ambulance response 59 minutes, and 217 of 228 filmed bystander attempts were compression-only ([[choi-2025-itaewon-bystander-cpr]]).

### cookson-2026-social-media-bank-run

Orphan figures (2):
- **T3** `38 hit`, `23 hit`, via name: `frontier/hypothesis-run-chatter-follows-large-exits.md:239` [Searched] OpenAlex, from 2023: 'social media posts deposit withdrawals intraday timing bank run 2023' (38 hits, first 10 titles read; the nearest are the Cookson study and the 2025 dissertation, both above); 'tweets payment outflows bank run high frequency lead lag' (23 hits, first 10 titles read; nothing ne…

### doj-oig-2024-fbi-sources-january-6

Conflicts (2 pairs, 2 groups):
- **T6** sim 0.83; negated: fbi, undercover
  - A `cases/movements/capitol-january-6-2021.md:92` [Rival explanations] (name) The Inspector General found nothing showing FBI undercover employees in the crowds or at the Capitol.
  - B `frontier/frontier-movements-and-mobilization.md:201` [Suspected] (direct) The inspector general found no FBI undercover employees in the crowd ([[doj-oig-2024-fbi-sources-january-6]]).
- **T6** sim 0.74; negated: fbi
  - A `cases/movements/capitol-january-6-2021.md:92` [Rival explanations] (name) The Inspector General found nothing showing FBI undercover employees in the crowds or at the Capitol.
  - B `library/frontier-2020s/doj-oig-2024-fbi-sources-january-6.md:35` [Key findings] (own) - No evidence of FBI undercover employees in the protest crowds or at the Capitol.

### drolsbach-2023-community-fact-checked

Conflicts (2 pairs, 2 groups):
- **T6** sim 0.79; shared 36.62; negated: mislead
  - A `frontier/frontier-misinformation-and-correction.md:241` [Suspected] (direct) [[drolsbach-2023-community-fact-checked]] finds misleading community-checked posts got 36.62% fewer retweets.
  - B `ledger/claims/false-news-spreads-faster-than-true.md:23` [Why this grade] (carried) There, misleading posts got an estimated 36.62% fewer retweets than posts rated not misleading.
- **T6** sim 0.71; shared 36.62; negated: mislead
  - A `ledger/claims/false-news-spreads-faster-than-true.md:23` [Why this grade] (carried) There, misleading posts got an estimated 36.62% fewer retweets than posts rated not misleading.
  - B `map/7-media-digital-crowds/misinformation/misinformation-spread.md:73` [Best counter-evidence] (direct) - On posts checked by Twitter's community fact-checkers, misleading posts got an estimated 36.62% fewer retweets than others ([[drolsbach-2023-community-fact-checked]]).

### fama-2014-two-pillars

Conflicts (2 pairs, 2 groups):
- **T6** sim 0.74; negated: predictabl
  - A `library/frontier-2020s/greenwood-2022-predictable-financial-crises.md:46` [Replication and critique] (direct) - [[fama-2014-two-pillars]] holds that price declines are not predictable.
  - B `map/6-markets/mania-anatomy/minsky-kindleberger-anatomy.md:58` [Best counter-evidence] (direct) - [[fama-2014-two-pillars]]: nobody has shown that large price declines are predictable.
- **T6** sim 0.73; negated: predictabl
  - A `ledger/claims/bubbles-are-identifiable-in-advance.md:29` [Why this grade] (direct) - [[fama-2014-two-pillars]] argues nobody has shown that price declines are predictable.
  - B `library/frontier-2020s/greenwood-2022-predictable-financial-crises.md:46` [Replication and critique] (direct) - [[fama-2014-two-pillars]] holds that price declines are not predictable.

### guess-2020-counter-attitudinal-backlash

Conflicts (2 pairs, 2 groups):
- **T6** sim 0.91; negated: backlash
  - A `ledger/claims/backfire-effect.md:21` [Why this grade] (carried) It found no backlash, even under conditions that theory says should favour it.
  - B `library/frontier-2020s/guess-2020-counter-attitudinal-backlash.md:36` [Key findings] (own) - This held even under conditions that theory says should favour backlash.
- **T6** sim 0.80; negated: backlash
  - A `frontier/frontier-misinformation-and-correction.md:234` [Shown] (direct) [[guess-2020-counter-attitudinal-backlash]] found no backlash in three experiments on attitudes, a wider notion than belief after a factual correction.
  - B `library/frontier-2020s/guess-2020-counter-attitudinal-backlash.md:40` [Replication and critique] (own) Note the scope: this paper tests attitude backlash to persuasive information, a wider notion than belief backfire after a factual correction as in [[nyhan-2010-when-corrections-fail]].

### hrw-2012-world-report-egypt

Orphan figures (2):
- **T2** `30 year`, via direct: `cases/movements/tahrir-square-2011.md:26` [Timeline] Per HRW, Egyptians begin peaceful street protests against Mubarak, in power for 30 years, demanding social justice, democracy and an end to police abuse ([[hrw-2012-world-report-egypt]], introduction, para 1).
- **T2** `23 people`, via direct: `cases/movements/tahrir-square-2011.md:85` [What was foreseeable] Per HRW, a church bombing in Alexandria on 1 January 2011 killed 23 people ([[hrw-2012-world-report-egypt]], section "Freedom of Religion and Sectarian Violence", para 1).

### islam-2020-covid-infodemic-public-health

Orphan figures (2):
- **T2** `204`, `9 percent`, via direct: `cases/digital/covid-infodemic-2020.md:59` [Mechanisms that fired] Per Islam and colleagues, 1,856 of 2,276 rated reports (82%) were false and 204 (9%) were correct ([[islam-2020-covid-infodemic-public-health]], results, para 2).

### janis-1982-groupthink

Orphan figures (2):
- **T3** `23 test`, via name: `ledger/claims/groupthink-causes-fiascos.md:21` [Why this grade] Janis's predictions held in 2 of 23 single-variable tests.
- **T3** `23 test`, via name: `map/2-social-influence/group-decisions/groupthink.md:63` [Best counter-evidence] Janis's predictions held in 2 of 23 single-variable tests.

### keane-2021-consumer-panic-covid

Conflicts (2 pairs, 2 groups):
- **T6** sim 0.74; negated: limit, movement
  - A `frontier/frontier-pandemic-collective-behaviour.md:267` [Suspected] (carried) The trigger index counts school closures and gathering bans as well as limits on movement (Method).
  - B `frontier/hypothesis-stockpiling-follows-announcements.md:177` [What is already tested] (carried) Its index of internal restrictions adds up school closures, bans on gatherings and limits on movement, each dated at announcement, so a one-unit step can be a school closure or a gathering ban, not only a movement limit (same note, section Method).
- **T6** sim 0.72; negated: limit, movement
  - A `frontier/hypothesis-stockpiling-follows-announcements.md:177` [What is already tested] (carried) Its index of internal restrictions adds up school closures, bans on gatherings and limits on movement, each dated at announcement, so a one-unit step can be a school closure or a gathering ban, not only a movement limit (same note, section Method).
  - B `library/frontier-2020s/keane-2021-consumer-panic-covid.md:101` [What it changes in the map] (own) The trigger index is wider than limits on movement: it also counts school closures and gathering bans.

### kogan-2024-cryptos-different

Conflicts (2 pairs, 2 groups):
- **T6** sim 0.93; negated: pric
  - A `cases/markets/bitcoin-bubble-2017.md:114` [Sources] (direct) - [[kogan-2024-cryptos-different]]: retail traders chase crypto prices but not stock prices.
  - B `cases/markets/crypto-cycle-2021.md:167` [Sources] (direct) - [[kogan-2024-cryptos-different]]: retail traders chase crypto prices.
- **T6** sim 0.87; negated: pric
  - A `cases/markets/bitcoin-bubble-2017.md:114` [Sources] (direct) - [[kogan-2024-cryptos-different]]: retail traders chase crypto prices but not stock prices.
  - B `frontier/review.md:696` [4. Meme-stock and crypto herding] (carried) - **Crypto traders chase price.**

### kwon-2022-team-identification-meta-analysis

Conflicts (1 pairs, 1 groups):
- **T4** sim 0.34; figures 0.403 / 0.39; 0.403 / 0.42; shared 13
  - A `library/frontier-2020s/kwon-2022-team-identification-meta-analysis.md:42` [Replication and critique] (own) It pooled 20 and 13 studies and reported .567 for attendance intention and .403 for merchandise intention, so the attendance estimate moved a good deal between the two pools.
  - B `map/7-media-digital-crowds/online-collectives/fandoms.md:47` [Evidence] (direct) A random-effects meta-analysis found a pooled effect of team identification of 0.39 on intention to attend games (13 studies) and 0.42 on intention to buy licensed goods (9 studies) ([[kwon-2022-team-identification-meta-analysis]]).

### laidlaw-2017-online-shaming-privacy

Orphan figures (2):
- **T2** `27`, via direct: `cases/digital/justine-sacco-2013.md:49` [] Laidlaw attributes the one-day counts to a BuzzFeed article dated 21 December 2013 ([[laidlaw-2017-online-shaming-privacy]], section 3, para 2, and its reference 27).
- **T3** `88 times`, via name: `cases/digital/justine-sacco-2013.md:66` [Who moved first] It could matter because, on Laidlaw's figures, it held about 88 times the poster's audience (15,000 against 170).

### landgericht-duisburg-2020-loveparade-einstellung

Orphan figures (2):
- **T3** `15:53 time`, `15:55 time`, via name: `frontier/hypothesis-warning-to-stop-interval.md:186` [Why it is plausible] - Duisburg 2010: the organiser's entry control, after agreeing with the police section, had the stewards shut the east entry at 15:53 and the west entry at 15:55.

### mcadam-1989-biographical-consequences

Conflicts (1 pairs, 1 groups):
- **T4** sim 0.60; figures 241 / 212 respondent
  - A `cases/movements/freedom-summer-1964.md:51` [Timeline] (direct) The 1986 abstract reports applications for 720 people who went to Mississippi and 241 "no shows" ([[mcadam-1986-high-risk-activism]], abstract); the 1989 abstract describes its own no-shows as people who applied, were accepted and did not take part ([[mcadam-1989-biographical-consequences]], abstra…
  - B `library/bench/mcadam-1989-biographical-consequences.md:34` [Method] (own) The abstract reports 212 respondents who went to Mississippi in 1964 and 118 who applied, were accepted and did not go.

### nassauer-2019-situational-breakdowns

Conflicts (2 pairs, 2 groups):
- **T6** sim 0.84; negated: polic
  - A `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md:21` [Why this grade] (carried) It does not confirm that police strategy is the main lever.
  - B `map/1-foundations-history/modern-turn/elaborated-social-identity-model.md:58` [Best counter-evidence] (carried) That cuts against police strategy as the main lever.
- **T6** sim 0.73; negated: polic
  - A `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md:21` [Why this grade] (carried) It does not confirm that police strategy is the main lever.
  - B `map/8-movements-physical-crowds/riots/riot-escalation.md:64` [Best counter-evidence] (carried) That weakens the idea that police strategy is the main lever.

### perry-2019-credibility-incredulity

Conflicts (2 pairs, 2 groups):
- **T6** sim 0.72; shared 18, 23; negated: believ, fully
  - A `library/bench/perry-2019-credibility-incredulity.md:32` [Key findings] (own) - In 18 of 23 variations, participants who fully believed they were causing pain gave lower mean shocks than those who did not fully believe.
  - B `map/2-social-influence/obedience/obedience-to-authority.md:57` [Best counter-evidence] (carried) In 18 of 23 variations, participants who fully believed the shocks were real gave lower shocks than doubters.
- **T6** sim 0.72; negated: believ, fully
  - A `library/bench/haslam-2014-meta-milgram.md:45` [Replication and critique] (direct) [[perry-2019-credibility-incredulity]], which shares the author Gina Perry with this paper, reports that participants who fully believed the learner was in pain gave lower shocks in most variations.
  - B `library/bench/perry-2019-credibility-incredulity.md:32` [Key findings] (own) - In 18 of 23 variations, participants who fully believed they were causing pain gave lower mean shocks than those who did not fully believe.

### petherick-2021-pandemic-fatigue-adherence

Conflicts (1 pairs, 1 groups):
- **T4** sim 0.37; figures 15.5 point / 19.3 point; shared 180
  - A `frontier/frontier-pandemic-collective-behaviour.md:263` [Suspected] (carried) An index of trust in institutions did not change its size (trust in courts alone showed a small slowing); trust between people did: in countries below the median, retail and recreation adherence was 15.5 percentage points lower at 180 to 210 days (same section).
  - B `library/frontier-2020s/petherick-2021-pandemic-fatigue-adherence.md:61` [Key findings] (own) Time at home fell 6.80 percentage points relative to baseline at 150 to 180 days, and retail and recreation visits rose 19.3 points (same section).

### pew-2011-tea-party-religion

Conflicts (1 pairs, 1 groups):
- **T4** sim 0.41; figures 56 percent / 61 percent
  - A `cases/movements/tea-party-2009.md:68` [Mechanisms that fired] (direct) In a September 2010 Pew survey, 88% of supporters preferred smaller government with fewer services, against 56% of all registered voters ([[pew-2011-tea-party-religion]], section "Conservative and Critical of Government").
  - B `library/bench/pew-2011-tea-party-religion.md:39` [Key findings] (own) - 87% of supporters said government is almost always wasteful, against 61% of all registered voters.

### pew-2025-public-trust-government

Orphan figures (2):
- **T3** `46 percent`, `34 percent`, via name: `ledger/claims/trust-migration-from-institutions-to-in-groups.md:105` [Why this grade] A Pew Research Center page, opened on 2026-12-13 at https://www.pewresearch.org/2025/05/08/americans-trust-in-one-another/, reports from the General Social Survey that the share of United States adults saying most people can be trusted fell from 46% in 1972 to 34% in 2018.

### rauchfleisch-2020-bot-detection-false-positives

Conflicts (1 pairs, 1 groups):
- **T4** sim 0.76; figures 80 percent / 90 percent; 80 percent / 76 percent
  - A `frontier/frontier-generative-ai-and-synthetic-crowds.md:336` [Suspected] (carried) At the common 0.76 cut-off, with bots as 15% of accounts, about 41% of flagged accounts would be human and about 80% of bots would be missed.
  - B `library/frontier-2020s/rauchfleisch-2020-bot-detection-false-positives.md:41` [Key findings] (own) - On the German set at the same cut-off, about 76% of flagged accounts would be humans and about 90% of bots would be missed (Results).

### schultz-2024-short-squeezes

Orphan figures (2):
- **T3** `11.4 percent`, `122.97 percent`, via carried: `cases/markets/gamestop-2021.md:143` [What stayed unpredictable] Per the SEC staff report, AMC was a meme stock with short interest of 11.4% of float against GME's 122.97% (p. 21), so short interest alone did not pick the crowd's targets.

### white-2025-ai-effective-giving

Conflicts (1 pairs, 1 groups):
- **T4** sim 0.51; figures 11.87 cent / 12.37 cent
  - A `frontier/frontier-generative-ai-and-synthetic-crowds.md:332` [Suspected] (direct) (1) One three-round GPT-4o chat raised the share of a researcher-funded 1 US dollar given to a malaria charity by 11.87 cents against control, and a single static AI message by 7.27 cents; the chat beat the static message by 4.60 cents ([[white-2025-ai-effective-giving]], p. 5).
  - B `library/frontier-2020s/white-2025-ai-effective-giving.md:39` [Key findings] (own) - Chat arm: allocation to the malaria charity rose 12.37 cents, from about 26.5 to 38.9 cents, a 45.9% rise over the pre-treatment level (p. 5).

### abels-2025-hybrid-human-llm-crowds

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.81; negated: compar
  - A `frontier/frontier-collective-intelligence-and-forecasting.md:207` [Unknown] (direct) - No note or found study compares pooling gain between equal model and human panels at matched member accuracy on forecasts; the nearest, [[abels-2025-hybrid-human-llm-crowds]], compares equal-size groups on classification with unequal member accuracy.
  - B `frontier/hypothesis-model-ensembles-share-errors.md:245` [Searched for a direct test] (direct) The nearest, [[abels-2025-hybrid-human-llm-crowds]], compares equal-size groups on a classification task with unequal member accuracy.

### allen-2020-fake-news-ecosystem

Conflicts (1 pairs, 1 groups):
- **T5** sim 0.53; figures 0.15 percent / 14.2 percent
  - A `frontier/frontier-misinformation-and-correction.md:228` [Shown] (direct) [[allen-2020-fake-news-ecosystem]]: fake news was 0.15% of the American daily media diet.
  - B `library/frontier-2020s/allen-2020-fake-news-ecosystem.md:73` [Key findings] (own) - News of every kind took no more than 14.2% of the average American's daily media time.

### backstrom-2011-four-degrees

Conflicts (1 pairs, 1 groups):
- **T5** sim 0.53; figures 69000000000 friendship / 4.74 link
  - A `map/4-collective-dynamics/networks/small-world-networks.md:50` [Evidence] (direct) - [[backstrom-2011-four-degrees]]: full Facebook graph, about 721 million users and 69 billion friendship links.
  - B `methods/networks.md:46` [Path length] (direct) On the full Facebook graph the average distance was 4.74 links ([[backstrom-2011-four-degrees]]).

### barber-2024-resolving-paradox

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.88; shared 6.6; negated: heavy, retail
  - A `ledger/claims/retail-attention-herds-predict-poor-returns.md:20` [Why this grade] (carried) They earned -14.8% a year among stocks with heavy retail trading, and +6.6% among other stocks.
  - B `map/6-markets/sentiment/noise-traders.md:60` [Best counter-evidence] (carried) In stocks without heavy retail trading the same strategy earned 6.6% a year.

### battalio-2006-options-bubble

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.72; negated: stock
  - A `cases/markets/dot-com-bubble-2000.md:44` [Timeline] (direct) Per the Battalio and Schultz abstract, at the peak of the internet boom, prices implied by options almost never diverged from stock prices, and the public could short internet stocks cheaply through options ([[battalio-2006-options-bubble]], abstract).
  - B `ledger/claims/limits-to-arbitrage-let-mispricing-persist.md:35` [Why this grade] (direct) - [[battalio-2006-options-bubble]] found that internet stocks could be shorted cheaply through options and that option-implied prices matched stock prices.

### baumeister-1995-need-to-belong

Orphan figures (1):
- **T3** `88 experiment`, via carried: `map/3-emotion-identity/needs/need-to-belong.md:86` [Best counter-evidence] An independent meta-analysis of 88 experiments from the same year found the opposite, moderately lower mood and self-esteem after rejection; the dispute is recorded in the source note and is not settled.

### beknazar-yuzbashev-2026-toxicity-mental-health

Conflicts (1 pairs, 1 groups):
- **T5** sim 0.54; figures 27 point / 4.9 point; shared 10
  - A `frontier/hypothesis-hostile-content-dose.md:231` [Proposed test] (direct) Reported as a standardized symptom index and as the share at or above a moderate-symptom cutoff on either scale: 10 on GAD-7, and 10 on PHQ-8 rescaled to the 27-point PHQ-9 range, the cutoffs that trial used ([[beknazar-yuzbashev-2026-toxicity-mental-health]], section Method, symptom cutoffs, pp. 1…
  - B `library/frontier-2020s/beknazar-yuzbashev-2026-toxicity-mental-health.md:113` [Key findings] (own) - Screening cutoffs: the share meeting the PHQ-9 proxy cutoff rose 10.0 percentage points, the share meeting the GAD-7 cutoff 4.9 points, and the share meeting either 12.1 points (p = 0.0006) (Introduction, p. 2; section 4.1, pp. 19-20).

### bentall-2021-pandemic-buying

Conflicts (1 pairs, 1 groups):
- **T5** sim 0.53; figures 70.3 percent / 23.6 percent; 70.3 percent / 9.1 percent; 53.3 percent / 23.6 percent
  - A `frontier/hypothesis-stockpiling-follows-announcements.md:183` [What is already tested] (direct) Context: in UK and Irish surveys, [[bentall-2021-pandemic-buying]] found that 70.3% of the UK sample and 53.3% of the Irish sample scored below the "very slightly" point on average across nine kinds of goods; the abstract's "about three quarters" is higher than both figures.
  - B `library/frontier-2020s/bentall-2021-pandemic-buying.md:67` [Key findings] (own) - No over-purchasing at all, meaning a score of 1 on all nine items: 23.6% of the UK sample, where it was the most common response, and 9.1% of the Irish sample (same paragraph).

### boissin-2025-ai-perceived-human

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.83; shared 45; negated: label
  - A `frontier/hypothesis-ai-persuasion-attention-cap.md:184` [Rival explanations] (name) In Boissin, the other label was "expert", and 45% of that arm wrote as if to a person (same note, Key findings).
  - B `ledger/claims/ai-dialogue-reduces-conspiracy-belief.md:46` [Why this grade] (direct) [[boissin-2025-ai-perceived-human]] found no label effect, but its other label was "expert", not "human", and only 45% of that arm wrote as if they had talked to a person (boissin note, Method, Label; Key findings, What the expert arm believed).

### bradley-2024-wallstreetbets-research

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.83; shared 93.5; negated: squeez
  - A `frontier/hypothesis-forum-fame-dilutes-signal.md:267` [Proposed test] (carried) With the appendix's 93.5% share of new contributors, about 170 post-squeeze reports came from existing contributors.
  - B `library/frontier-2020s/bradley-2024-wallstreetbets-research.md:69` [Key findings] (own) - The appendix text says 93.5% of post-squeeze reports came from contributors with no report before the squeeze.

### candia-2026-moral-saturation

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.70; negated: moral, word
  - A `library/frontier-2020s/candia-2026-moral-saturation.md:37` [What it changes in the map] (own) A card should not say "more moral words, more spread".
  - B `map/7-media-digital-crowds/virality/virality-drivers.md:54` [Best counter-evidence] (carried) "More moral words, more spread" is wrong as a rule.

### chen-2023-youtube-subscriptions

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.78; negated: time
  - A `ledger/claims/identity-first-sorting-by-feeds.md:41` [Why this grade] (carried) Time on alternative and extremist channels went with hostile sexism measured in 2018 (note, Key findings; Results, Correlates of exposure).
  - B `library/frontier-2020s/chen-2023-youtube-subscriptions.md:121` [Key findings] (own) Hostile sexism measured in 2018 went with more time on alternative and extremist channels, and not with time on mainstream media channels.

### cologna-2025-trust-scientists-68-countries

Conflicts (1 pairs, 1 groups):
- **T5** sim 0.89; figures 71922 people / 68 country
  - A `ledger/claims/trust-migration-from-institutions-to-in-groups.md:97` [Why this grade] (direct) - [[cologna-2025-trust-scientists-68-countries]], a preregistered survey of 71,922 people, found majority trust in scientists in most countries.
  - B `library/frontier-2020s/kennedy-2023-trust-scientists-decline.md:59` [Replication and critique] (direct) - A 68-country survey finds majority trust in scientists: [[cologna-2025-trust-scientists-68-countries]].

### conover-2013-digital-evolution-occupy

Orphan figures (1):
- **T2** `30 percent`, via direct: `cases/movements/occupy-wall-street-2011.md:64` [Who moved first] Per the study, in the months before the first protest nearly 30% of their targeted retweets and almost a quarter of their mentions already involved other future Occupy users ([[conover-2013-digital-evolution-occupy]], section Results).

### cookson-2023-echo-chambers

Orphan figures (1):
- **T3** `0.3 because`, via carried: `frontier/hypothesis-finfluencer-audience-ignores-accuracy.md:130` [Proposed test] The design keeps +0.3 because it is the conservative sign for condition (2).

### deverna-2024-superspreaders-low-credibility

Conflicts (1 pairs, 1 groups):
- **T5** sim 0.71; figures 73 percent / 34 percent; 78 percent / 34 percent
  - A `frontier/hypothesis-superspreader-supply-substitution.md:160` [What is already tested] (direct) Deleting the top 1,000 accounts from the 2020 retweet network removed 73 to 78% of retweeted low-credibility content ([[deverna-2024-superspreaders-low-credibility]], section Key findings).
  - B `library/frontier-2020s/deverna-2024-superspreaders-low-credibility.md:34` [Key findings] (own) - Removing the 10 top-ranked accounts removed about 34% of retweeted low-credibility content in the following eight months.

### ehret-2022-group-identities-tipping

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.70; negated: stopp
  - A `frontier/frontier-generative-ai-and-synthetic-crowds.md:338` [Suspected] (direct) A partisan label stopped tipping in [[ehret-2022-group-identities-tipping]].
  - B `ledger/claims/committed-minorities-flip-conventions.md:168` [Why this grade] (direct) [[ehret-2022-group-identities-tipping]] adds a hard limit: a partisan label that changed no payoff stopped tipping.

### epstein-2021-local-trends

Conflicts (1 pairs, 1 groups):
- **T5** sim 0.41; figures 549 voter / 434 image; shared 16, 2370
  - A `ledger/claims/social-influence-makes-hits-unpredictable.md:22` [Why this grade] (carried) Its full text shows 549 voters and 2,370 votes in 16 worlds, four per condition.
  - B `library/frontier-2020s/epstein-2021-local-trends.md:34` [Replication and critique] (own) In the experimental page 549 users cast 2,370 votes on 434 images, spread over 16 worlds, four per condition.

### ernst-2022-loneliness-meta-analysis

Conflicts (1 pairs, 1 groups):
- **T5** sim 0.87; figures 19 longitudinal / 34 study; 19 longitudinal / 215026 participant; shared 0.27
  - A `map/1-foundations-history/mass-society-propaganda/arendt-mass-atomization.md:96` [Best counter-evidence] (carried) Across 19 longitudinal studies loneliness rose by a standardized mean difference of 0.27, a small amount.
  - B `map/7-media-digital-crowds/ai/companion-bots.md:85` [Evidence] (direct) A meta-analysis of 34 studies, 215,026 participants, found loneliness rose during the pandemic by a small amount: standardized mean difference 0.27 in longitudinal studies ([[ernst-2022-loneliness-meta-analysis]]).

### fcic-2011-financial-crisis-inquiry-report

Orphan figures (1):
- **T2** `27000000`, via direct: `cases/markets/us-housing-bubble-2008.md:99` [Strongest counter-account] He puts subprime and other high-risk loans at 27 million, half of all US mortgages ([[fcic-2011-financial-crisis-inquiry-report]], p. 444).

### federal-reserve-2023-svb-review

Orphan figures (1):
- **T2** `41 percent`, via direct: `cases/markets/silicon-valley-bank-run-2023.md:235` [Timeline] Per the Fed review, about 94% of the bank's deposits were uninsured, against 41% at large peer banks ([[federal-reserve-2023-svb-review]], pp. 21, 23, table 1).

### feliciani-2023-crowd-accident-trends

Conflicts (1 pairs, 1 groups):
- **T5** sim 0.37; figures 24 event / 193; shared 15
  - A `frontier/hypothesis-warning-to-stop-interval.md:198` [Proposed test] (name) Public press data cannot stand in: Feliciani's file holds 24 non-fatal events, only 15 of them with a crowd size, and no clock times (note's own count, Key findings), so it could not run even the attendance half of condition (2) at the planned size.
  - B `library/frontier-2020s/feliciani-2023-crowd-accident-trends.md:168` [Key findings] (own) - Crowd size is above 0 in 193 of the fatal rows and 15 of the non-fatal rows.

### fsoc-2022-digital-asset-risks

Orphan figures (1):
- **T2** `60 percent`, via direct: `cases/markets/crypto-cycle-2021.md:95` [Timeline] The report says Voyager's loan to the fund was reportedly about 60 percent of Voyager's loan book at year-end 2021 ([[fsoc-2022-digital-asset-risks]], p. 38).

### godel-2021-crowdsourced-fact-checking

Orphan figures (4):
- **T2** `20`, via direct: `frontier/hypothesis-fresh-falsehood-discernment-gap.md:158` [Proposed test] The last two are set near the Godel sample, where 57 of 135 articles were rated false and 20 had no consensus or could not be determined ([[godel-2021-crowdsourced-fact-checking]], section Key findings).
- **T4** `272 kept` (= 163+109), `109 false` (= 272-163), `163 true` (= 272-109), via carried: `frontier/hypothesis-fresh-falsehood-discernment-gap.md:158` [Proposed test] That gives about 272 kept articles, 109 false and 163 true, each rated about 62 times at each age.

### grossmann-2023-societal-change-forecasts

Conflicts (2 pairs, 1 groups):
- **T5** sim 0.43; figures 546 forecast / 86 team; shared 120
  - A `library/frontier-2020s/grossmann-2023-societal-change-forecasts.md:39` [Method] (own) Tournament 2, six months later with a chance to update on new data, had 120 teams and 546 forecasts.
  - B `map/5-judgment-uncertainty/forecasting-mimesis/forecasting-and-calibration.md:99` [Evidence] (direct) - [[grossmann-2023-societal-change-forecasts]]: two tournaments with preregistered forecasts, 86 and 120 teams of social scientists, monthly forecasts for one year.
  - same figures in 1 more pair(s): `frontier/frontier-collective-intelligence-and-forecasting.md:186`

### gu-2025-collective-oscillations

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.72; negated: motion
  - A `cases/physical/mina-hajj-crush-2015.md:83` [What was foreseeable] (direct) Per the library's note on that paper, a 2025 full-text re-analysis describes the motion as periodic rather than turbulent; the label is disputed, not the motion ([[gu-2025-collective-oscillations]]).
  - B `frontier/frontier-crowd-safety-and-dynamics.md:190` [Suspected] (carried) Whether the motion is periodic or turbulent is disputed.

### guess-2023-reshares

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.77; negated: month, reshar
  - A `cases/digital/meta-election-studies-2020.md:48` [Timeline] (direct) A random set of consenting US users gets feeds with no reshares for 3 months ([[guess-2023-reshares]], abstract).
  - B `library/core-50/guess-2023-reshares.md:38` [Method] (own) A random set of consenting US users received feeds with all reshared content removed for 3 months.

### gurcay-2015-social-influence-estimation

Orphan figures (1):
- **T3** `99 percent`, via carried: `frontier/hypothesis-exchange-helps-mean-hurts-vote.md:87` [What is already tested] The thresholds were set after the fact, at every percentile from 1% to 99% of each trial's first answers, and nothing was compared with groups that did not exchange (same note, section Method, pp. 17-19).

### hackenburg-2024-llm-microtargeting

Orphan figures (1):
- **T3** `0.83 point`, via carried: `frontier/hypothesis-ai-persuasion-attention-cap.md:174` [Proposed test] Under these, D is minus one sixth of F, about -0.83 points.

### hackenburg-2025-levers-political-persuasion

Orphan figures (1):
- **T2** `17150`, via direct: `frontier/hypothesis-ai-persuasion-attention-cap.md:177` [Proposed test] One panel study of AI persuasion logged 76,977 participations by 42,357 different people ([[hackenburg-2025-levers-political-persuasion]], section Method), so 17,150 is within reach.

### hassanpour-2014-media-disruption

Conflicts (1 pairs, 1 groups):
- **T6** sim 1.00; negated: total, turnout
  - A `library/bench/hassanpour-2014-media-disruption.md:47` [Replication and critique] (own) It measures dispersion more than total turnout.
  - B `map/8-movements-physical-crowds/mobilization/networked-protest.md:71` [Best counter-evidence] (carried) The measure is dispersion, not total turnout.

### hobolt-2023-partisan-echo-chambers

Conflicts (1 pairs, 1 groups):
- **T5** sim 0.40; figures 1 point / 5 point; shared 724
  - A `frontier/frontier-collective-intelligence-and-forecasting.md:192` [Suspected] (direct) [[hobolt-2023-partisan-echo-chambers]], preregistered, 724 partisans: same-party talk widened the policy gap by more than 1 point on a 0 to 10 scale against mixed talk.
  - B `frontier/frontier-feeds-and-polarization.md:197` [Suspected] (direct) A preregistered experiment with 724 English partisans found one 30-minute same-party discussion raised affective polarization by about 5 points on a scale from -100 to +100, relative to mixed groups ([[hobolt-2023-partisan-echo-chambers]]).

### home-office-2006-london-bombings-account

Orphan figures (1):
- **T2** `08:50 time`, via direct: `cases/physical/london-bombings-2005.md:34` [Timeline] The Home Office account calls them almost simultaneous and gives about 8.50am ([[home-office-2006-london-bombings-account]], para 2).

### house-of-commons-1980-bristol-disturbance

Orphan figures (1):
- **T2** `10:55 time`, via direct: `cases/physical/st-pauls-riot-1980.md:28` [Timeline] The dated sequence comes from one document: the Home Secretary's statement to Parliament at 10.55 am the next morning, which relays what the chief constable of Avon and Somerset had told him ([[house-of-commons-1980-bristol-disturbance]], column 659).

### howard-2018-ira-polarization-report

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.73; negated: advertisement
  - A `cases/digital/ira-troll-farm-2016.md:201` [What stayed unpredictable] (direct) - That unpaid posts, not advertisements, carried the campaign ([[ssci-2019-russian-social-media]], p. 7, finding 5; [[howard-2018-ira-polarization-report]], abstract).
  - B `library/bench/howard-2018-ira-polarization-report.md:68` [Thesis] (own) Unpaid posts carried further than advertisements, and the campaign grew after 2016 instead of stopping.

### jacobs-2020-anomalies-across-globe

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.75; negated: reliabl
  - A `ledger/claims/anomaly-returns-persist-where-arbitrage-is-costly.md:29` [Why this grade] (carried) Only the United States showed a reliable post-publication decline.
  - B `library/frontier-2020s/jacobs-2020-anomalies-across-globe.md:36` [Key findings] (own) - No other market shows a reliable decline after publication.

### johnson-1987-who-concert

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.71; negated: get
  - A `cases/physical/the-who-cincinnati-1979.md:75` [Strongest counter-account] (direct) This case, following Johnson, reads most competition as an effort to escape the crush, not to get in ([[johnson-1987-who-concert]], abstract).
  - B `map/1-foundations-history/classical-crowd-theory/mcdougall-group-emotion.md:65` [Real example] (carried) Most of the competition was an effort to get out of the crush.

### kelly-2025-rushing-to-judgment

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.79; shared 10; negated: dealt
  - A `frontier/frontier-retail-investors-and-social-finance.md:180` [Unknown] (direct) Runs on five crypto lenders in 2022, whose clients dealt with them only online, mostly through apps, lasted 10 days on average ([[kelly-2025-rushing-to-judgment]], pp. 30-31).
  - B `library/frontier-2020s/kelly-2025-rushing-to-judgment.md:82` [Key findings] (own) - Pp. 30-31: runs on five crypto lenders in 2022, whose clients had no branches and dealt with them electronically, mostly through apps, lasted 10 days on average and took about 21% of funds.

### knuckey-2012-suppressing-protest

Orphan figures (1):
- **T2** `24 hour`, via direct: `cases/movements/occupy-wall-street-2011.md:106` [What was foreseeable] Per the report, the park's permit required 24-hour public access, and the eviction came at the owner's request ([[knuckey-2012-suppressing-protest]], p. 7; [[knuckey-2012-suppressing-protest]], p. 8).

### kross-2019-counting-emotion-words

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.71; negated: word
  - A `library/bench/kross-2019-counting-emotion-words.md:26` [Method] (own) First, data from 4 experience-sampling studies of young adults, who reported their feelings through the day; these reports were compared with the emotion words in the same people's Facebook posts.
  - B `map/3-emotion-identity/emotional-contagion/digital-emotion-contagion.md:53` [Best counter-evidence] (carried) Across 4 experience-sampling studies of young adults, emotion-word counts in Facebook posts did not predict self-reported feelings, and feelings did not predict word counts.

### letexier-2019-debunking-spe

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.74; negated: told
  - A `ledger/claims/stanford-prison-experiment-roles-create-cruelty.md:21` [Why this grade] (carried) He found that experimenters told the guards in detail how to treat prisoners, that participants could guess what was wanted, and that the records are selective.
  - B `map/1-foundations-history/what-died/what-died-and-why.md:73` [Real example] (direct) The archival study by [[letexier-2019-debunking-spe]] found that guards were told how to treat prisoners, were not told their own conduct was under study, and could guess what the experimenters wanted.

### liu-2026-terra-luna-run

Conflicts (2 pairs, 1 groups):
- **T5** sim 0.55; figures 368000000 ust / 45000000 ust; 368000000 ust / 175000000; shared 05:00
  - A `frontier/frontier-retail-investors-and-social-finance.md:191` [What changed since 2020] (direct) On the open Terra ledger, the largest holders still left first: two wallets took 368 million UST out of the savings protocol on 7 May 2022, the first at about 05:00 UTC, and holders of 1,000 to 10,000 UST began almost two days after the largest ones ([[liu-2026-terra-luna-run]], Key findings; p. 9,…
  - B `frontier/hypothesis-run-chatter-follows-large-exits.md:170` [What is already tested] (carried) On 7 May 2022 (UTC), one wallet took 45 million UST out of the Anchor savings protocol at about 05:00, and a second took 175 million at about noon.
  - same figures in 1 more pair(s): `cases/markets/crypto-cycle-2021.md:107`

### ludwig-2023-news-recommender-polarization

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.71; negated: recommender
  - A `frontier/frontier-feeds-and-polarization.md:208` [Unknown] (direct) Among the library's notes, the only non-US ranking or recommender experiment with an attitude outcome is a single-session German experiment with 750 people: no recommender moved polarization on average, and a negativity-weighted recommender went with more affective polarization the longer people us…
  - B `frontier/review.md:653` [2. Algorithmic feeds] (direct) Among the library's notes, the only non-US ranking or recommender experiment with an attitude outcome is a single-session German recommender experiment ([[ludwig-2023-news-recommender-polarization]], Key findings).

### manacorda-2020-liberation-technology

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.76; negated: media, social
  - A `ledger/claims/social-media-lowers-protest-coordination-costs.md:37` [Why this grade] (carried) This is phones, mostly before social media.
  - B `map/8-movements-physical-crowds/mobilization/networked-protest.md:53` [Boundary conditions] (carried) That study covers phones, not social media.

### mcphail-1994-dark-side-purpose

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.73; negated: account, riot
  - A `library/bench/mcphail-1994-dark-side-purpose.md:34` [Key findings] (own) - The review concludes that structural strain accounts and the deprivation-frustration-aggression chain must be rejected as explanations of riot participation.
  - B `map/1-foundations-history/modern-turn/mcphail-critique.md:44` [Evidence] (direct) - [[mcphail-1994-dark-side-purpose]]: review arguing that strain and the frustration-aggression chain fail as accounts of riot participation.

### muchnik-2013-social-influence-bias

Orphan figures (1):
- **T3** `11.02 percent`, via name: `ledger/claims/social-influence-makes-hits-unpredictable.md:35` [Why this grade] It is not one: a random up-vote raised Reddit posts by 11.02% on average but did nothing for comments, the item type Muchnik treated.

### mueller-2019-russian-interference-report

Conflicts (1 pairs, 1 groups):
- **T5** sim 0.53; figures 3814 twitter / 470 facebook; 3814 twitter / 80000 post; 1400000 user / 470 facebook; shared 126000000
  - A `cases/digital/ira-troll-farm-2016.md:185` [Rival explanations] (direct) The Special Counsel report gives Facebook's estimate of up to 126 million people reached, at least 29 million US persons reached by the posts, 3,814 Twitter accounts and about 1.4 million users notified ([[mueller-2019-russian-interference-report]], p. 15; p. 26).
  - B `frontier/frontier-generative-ai-and-synthetic-crowds.md:321` [Shown] (direct) Scale: [[mueller-2019-russian-interference-report]] records 470 Facebook accounts, 80,000 posts and a platform estimate of up to 126 million people reached; [[ssci-2019-russian-social-media]] counts 10.4 million tweets; [[linvill-2020-troll-factories]] describes five account types.

### muravyev-2025-anomalies-short-sale-costs

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.71; shared 12; negated: date, stock
  - A `ledger/claims/anomaly-returns-persist-where-arbitrage-is-costly.md:30` [Why this grade] (carried) Without the 12% of stock-dates with high fees, no profit remained even before fees.
  - B `library/frontier-2020s/muravyev-2025-anomalies-short-sale-costs.md:36` [Key findings] (own) - High-fee observations are 12% of stock-dates.

### newburn-2021-urban-riot

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.76; negated: onset
  - A `cases/physical/st-pauls-riot-1980.md:100` [Lessons] (direct) A riot study should cover spread, ending and aftermath, not only onset ([[newburn-2021-urban-riot]], abstract).
  - B `library/frontier-2020s/newburn-2021-urban-riot.md:51` [Key findings] (own) - It proposes a model of the riot life cycle that covers spread, ending and aftermath as well as onset.

### piven-1991-collective-protest

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.70; negated: open, verifi
  - A `library/bench/piven-1991-collective-protest.md:37` [Key findings] (own) - Beyond that opening argument, the detailed claims of the essay were not read on an opened page and are not verified here.
  - B `map/8-movements-physical-crowds/mobilization/resource-mobilization.md:63` [Best counter-evidence] (carried) Only the opening argument of this essay was verified.

### pooley-2013-panic-myth

Orphan figures (1):
- **T2** `100 percent`, via direct: `cases/digital/war-of-the-worlds-1938.md:41` [Timeline] Pooley and Socolow report that Cantril's audience figure came from the AIPO poll, which by Cantril's own admission ran more than 100 percent above any other measure ([[pooley-2013-panic-myth]], para 11).

### postmes-1998-deindividuation

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.81; negated: produc
  - A `ledger/claims/anonymity-makes-crowds-antisocial.md:22` [Why this grade] (carried) It found little support for the idea that anonymity and group immersion produce norm-breaking.
  - B `map/1-foundations-history/classical-crowd-theory/le-bon-group-mind.md:54` [Best counter-evidence] (carried) Anonymity and group immersion did not produce general norm-breaking.

### pressman-2022-protests-under-trump

Orphan figures (1):
- **T2** `19 lockdown`, via direct: `cases/movements/capitol-january-6-2021.md:41` [Timeline] A sustained right-wing counter-mobilisation begins around COVID-19 lockdowns, policing and race, and the false election claim ([[pressman-2022-protests-under-trump]], abstract).

### prime-ministers-office-2021-step-4

Orphan figures (1):
- **T2** `24 month`, via direct: `frontier/hypothesis-tic-wave-recedes-with-restrictions.md:193` [Hypothesis] The version of 2026-12-14 also claimed that the monthly rate rose over the 12 months before 19 July 2021, the planned end of most restrictions in England ([[prime-ministers-office-2021-step-4]], section Key findings), turned down at that date and fell over the 24 months after it.

### rauchfleisch-2026-persuasive-intent-disclosure

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.72; negated: reach
  - A `frontier/hypothesis-synthetic-majority-perception.md:120` [What is already tested] (carried) But 98% of the unlabelled arm already took the partner for an AI, so the label told them nothing new, and the authors say the result does not reach feeds where the source is unknown (same note, Key findings, SI C.4; Replication and critique).
  - B `library/frontier-2020s/rauchfleisch-2026-persuasive-intent-disclosure.md:70` [Thesis] (own) The first result has a narrow reach: almost everyone in the unlabelled arm already took the partner for an AI, so the label told them nothing new.

### reicher-1996-battle-westminster

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.79; negated: polic
  - A `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md:19` [Why this grade] (carried) The 1996 study traces how students were drawn into conflict with police during one demonstration; its abstract does not describe the police tactics.
  - B `map/8-movements-physical-crowds/riots/riot-escalation.md:51` [Evidence] (carried) It traces how students were drawn into conflict with police.

### satyanath-2017-bowling-for-fascism

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.76; negated: federal, stat
  - A `library/bench/satyanath-2017-bowling-for-fascism.md:34` [Method] (own) They also compared federal states with more and less stable governments.
  - B `map/1-foundations-history/mass-society-propaganda/arendt-mass-atomization.md:93` [Best counter-evidence] (carried) The effect was absent in federal states with more stable governments.

### schoenegger-2024-silicon-crowd

Conflicts (1 pairs, 1 groups):
- **T5** sim 0.53; figures 12 model / 31 question
  - A `frontier/hypothesis-model-ensembles-share-errors.md:164` [Strongest counter-evidence] (carried) If shared errors crippled model pooling, a median of 12 models should trail a tournament's community median.
  - B `library/frontier-2020s/karger-2025-forecastbench.md:124` [Replication and critique] (direct) - Shares the author Tetlock with [[schoenegger-2024-silicon-crowd]], which found the median of twelve models level with a tournament's community median on 31 questions.

### siddiqui-2025-bangladesh-repression-backfire

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.81; shared 0.0489, 0.2221; negated: day
  - A `frontier/hypothesis-police-force-next-week-turnout.md:98` [What is already tested] (carried) With division and day fixed effects, more local deaths on the prior day went with more local protest events, coefficient 0.2221 (robust SE 0.0489, p < 0.001) (same note, section Key findings, Sec. IV.B, Table II).
  - B `library/frontier-2020s/siddiqui-2025-bangladesh-repression-backfire.md:41` [Key findings] (own) - Two-way fixed effects: prior-day local deaths have a positive coefficient, 0.2221 (robust SE 0.0489, p < 0.001); prior-day local events are not significant once day effects are in (Section IV.B, Table II).

### sigelman-1986-birg-replication

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.83; negated: keep, yard
  - A `library/bench/sigelman-1986-birg-replication.md:30` [Thesis] (own) If people display ties to winners and hide ties to losers, supporters of a winning candidate should keep their yard signs up longer than supporters of a loser.
  - B `map/7-media-digital-crowds/online-collectives/fandoms.md:53` [Best counter-evidence] (direct) Supporters of winning candidates did not keep yard signs up longer than supporters of losers ([[sigelman-1986-birg-replication]]).

### socolow-2008-hyped-panic

Orphan figures (1):
- **T3** `5000 household`, via carried: `cases/digital/war-of-the-worlds-1938.md:30` [Timeline] Hooper ratings service phones 5,000 households.

### sparkman-2022-false-social-reality

Conflicts (2 pairs, 1 groups):
- **T5** sim 0.59; figures 90 percent / 66 percent; shared 6119, 80
  - A `frontier/hypothesis-synthetic-majority-perception.md:133` [Why it is plausible] (direct) In a survey of 6,119 United States adults, 80 to 90% underestimated support for climate policies ([[sparkman-2022-false-social-reality]]).
  - B `ledger/claims/pluralistic-ignorance-is-common-and-correctable.md:25` [Why this grade] (direct) [[sparkman-2022-false-social-reality]] found it in a representative United States sample of 6,119 adults: true support for climate policies was 66 to 80%, and the average guess was 37 to 43%.
  - same figures in 1 more pair(s): `map/2-social-influence/norms/pluralistic-ignorance.md:48`

### terren-2021-echo-chambers-systematic-review

Conflicts (1 pairs, 1 groups):
- **T6** sim 0.73; negated: evidenc, used
  - A `library/frontier-2020s/terren-2021-echo-chambers-systematic-review.md:41` [Key findings] (own) - Every study reporting clear evidence of echo chambers used digital trace data.
  - B `map/7-media-digital-crowds/polarization/echo-chambers.md:75` [Evidence] (direct) A systematic review of 55 studies found the method predicts the answer: every study with clear evidence of echo chambers used digital trace data, and every study with no evidence used self-reports ([[terren-2021-echo-chambers-systematic-review]]).

### texas-task-force-2022-concert-safety

Orphan figures (1):
- **T2** `911 service`, via direct: `cases/physical/astroworld-2021.md:66` [Mechanisms that fired] Per the task force, the county held permitting power while city 911 services answered the calls, and officials said no permits were obtained ([[texas-task-force-2022-concert-safety]], p. 4; p. 6).

### who-2020-situation-report-13-infodemic

Orphan figures (1):
- **T2** `0.1`, via direct: `cases/digital/covid-infodemic-2020.md:46` [Timeline] Per the WHO and UN joint statement of 23 September 2020, the World Health Assembly passes Resolution WHA73.1, which asks member states to give reliable content and to counter mis- and disinformation ([[who-2020-situation-report-13-infodemic]], para 6 of the joint statement recorded in this note).
