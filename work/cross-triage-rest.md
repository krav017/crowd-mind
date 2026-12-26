# Phase 8, step 2, item R5: triage of cross-source wording hits, part "rest"

- Date: 2026-12-26. Agent: skeptic. No repo file was changed; this file is the only output.
- Input: `work/wording-cross-report.md`, every hit under a `### map/`, `### frontier/`, `### ledger/`, `### library/`, `### exams/`, `### methods/` or `### mind/` heading. The `### cases/` hits belong to the other triage.
- Current text: `python3 tools/wording_check.py --offline --quiet --cross --paths library map ledger frontier mind exams methods` was run twice today, at the start and again just before this file was written. Both runs give the same 186 prose hits as the report, run for run. No hit is `gone`: the 17 files the theorist reworded were already in their new state when the report was made.
- Line numbers are those of the second run. One file moved since the report: `ledger/claims/retail-attention-herds-predict-poor-returns.md`, lines 37 and 39 are now 50 and 52. Lines can move again while the ledger and library edits go on; use the first six words to find the sentence.
- Each hit was read in the file, and the matched source was read at the place of the run (cached text, about 40 words each side). The source note was opened where a replacement touches a number or a hedge.
- Every replacement sentence below was run through the same cross check against the 1,461 source texts: 0 prose hits.
- No source text is stored here. "Sentence starts" gives the first six words of the repo's own sentence.

## Counts by class

| class | hits |
|---|---|
| generic | 85 |
| fact-string | 35 |
| quote | 0 |
| reword | 66 |
| gone | 0 |
| total | 186 |

Of the 186 hits, 44 sit in frontmatter records (the `frontmatter-record` rule): 22 `reword` (replace the stored wording by a pointer), 22 `generic`. No hit sits inside quotation marks, so no hit is a `quote`; the report lists 0 long quotes.

## Counts by folder

| folder | hits | generic | fact-string | quote | reword | gone | files with hits | files that need a reword | of these, body text | of these, frontmatter record only |
|---|---|---|---|---|---|---|---|---|---|---|
| map | 63 | 14 | 18 | 0 | 31 | 0 | 50 | 26 | 23 | 3 |
| frontier | 36 | 16 | 7 | 0 | 13 | 0 | 12 | 6 | 2 | 4 |
| ledger | 29 | 12 | 6 | 0 | 11 | 0 | 17 | 10 | 8 | 2 |
| library | 51 | 43 | 1 | 0 | 7 | 0 | 47 | 7 | 3 | 4 |
| exams | 3 | 0 | 2 | 0 | 1 | 0 | 1 | 1 | 1 | 0 |
| methods | 3 | 0 | 1 | 0 | 2 | 0 | 3 | 2 | 2 | 0 |
| mind | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 0 |
| total | 186 | 85 | 35 | 0 | 66 | 0 | 131 | 53 | 40 | 13 |

## How the classes were applied

- `fact-string` was kept for a figure with its unit and object, and for a sample description (counts of people, studies, places, with the event name). Where the words around the figure also follow the source's sentence, the hit is `reword`: spiral-of-silence-model, digital-emotion-contagion, finfluencers, limits-to-arbitrage, attention-economy, shorter-attention-wave-half-life, retail-attention-herds-predict-poor-returns, social-media-lowers-protest-coordination-costs, frontier-generative-ai-and-synthetic-crowds (line 367), frontier-misinformation-and-correction (line 258, second run), exam-explain-markets-and-digital (Q23).
- A finding restated in the abstract's own clause is `reword` even at 7 tokens when a plain other wording exists (for example analyst-herding, elaboration-likelihood-model, forced-selling, short-squeezes).
- Frontmatter records: a record that lists numbers, dates, a title or a survey label is `generic`. A record that stores a source sentence or clause, or an `old:` value kept from an earlier wording fix, is `reword` with a pointer. The two Ireland 2026 red-team entries (frontier-pandemic-collective-behaviour line 62, hypothesis-science-trust-fall-is-partisan line 26) carry the abstract's result sentences; one edit per entry clears all its runs.
- Library: the five runs listed in `work/wording-flags-4.md` are `generic` (six rows, because the simoiu sentence gives two runs). Three notes follow another text's wording in the body: festinger-1952-deindividuation (Reicher described in the words of the Spears review), kruglanski-2014-significance-quest (Jasko 2016) and ferguson-2025-social-media-experiments (the note's own article, p. 205, seen through the quotation in the Haidt text; its abstract is cached and gave no run). Four notes need only a record edit: chenoweth-2011, cohen-cole-2008, fowler-2008 and brand-2020. All four records were written today by the re-sign skeptic (`skeptic_resign_p8`), so that review should describe a checked sentence, not restate it.
- Twin wording: the same replacement is given for the same sentence in two files (salganik: cumulative-advantage and mimetic-desire; equals sign: simple-versus-complex-contagion and explain-a-viral-event; lorenz-spreen: attention-economy and shorter-attention-wave-half-life; mclean: limits-to-arbitrage and anomaly-returns-persist-where-arbitrage-is-costly; bursztyn: pluralistic-ignorance and the claim). Keep the twins in step.

## Judged with less than full evidence

- `library/bench/kruglanski-2014-significance-quest.md` line 45: the Jasko 2016 abstract is not in the cache and has no note. The run matches the 2022 review's description of the same study. Classed `reword` as a caution; the replacement keeps the number and the country.
- `library/frontier-2020s/burton-2021-reconsidering-moral-contagion.md` line 31: the matched text is the Brady 2025 paper's account of Burton's result. The note's own abstract and full text are cached and the plain mode reports no such run. Classed `generic`.
- `ledger/claims/fake-news-exposure-is-concentrated.md` line 4: the `claim` field shares a 7-token topic phrase with the Grinberg abstract. Classed `generic`; a change to a claim sentence would touch every file that repeats it.
- `frontier/hypothesis-stockpiling-follows-announcements.md` line 178: the run is the Prime Minister's public wording, quoted in the source. Classed `generic`. If the owner prefers, "had asked people to avoid non-essential contact and travel" removes it.
- The replacements for `limits-to-arbitrage` and `anomaly-returns-persist-where-arbitrage-is-costly` say "predictor portfolios concentrated in" such stocks, as the mclean-2016 note does. That is slightly narrower than the old "in stocks with". Meaning checked against the note, Key findings.

## Triage by file

## map

### map/1-foundations-history/mass-society-propaganda/arendt-mass-atomization.md

| line | sentence starts | class | action |
|---|---|---|---|
| 93 | [[satyanath-2017-bowling-for-fascism]]: new data on associations in | reword | [[satyanath-2017-bowling-for-fascism]]: newly gathered counts of clubs and associations for 229 German towns and cities between the two world wars. |
| 93 | The effect was absent in federal | reword | Where a federal state had a more stable government, the link did not appear. |

### map/1-foundations-history/mass-society-propaganda/canetti-crowd-types.md

| line | sentence starts | class | action |
|---|---|---|---|
| 51 | Stronger identification with the crowd predicted | reword | People who identified more strongly with the crowd reported feeling less crowded, more often stood in the densest part, and reported more positive emotion. |

### map/1-foundations-history/mass-society-propaganda/ellul-total-propaganda.md

| line | sentence starts | class | action |
|---|---|---|---|
| 55 | People who grew up under the | generic | No action. Common phrase. |

### map/1-foundations-history/modern-turn/social-identity-model-of-crowds.md

| line | sentence starts | class | action |
|---|---|---|---|
| 72 | Multi-level accounts: [[waddington-2008-madness-mob]] argues for a | reword | Multi-level accounts: [[waddington-2008-madness-mob]] rejects any single psychological cause of riots and argues for an analysis of many variables that draws loosely on the Flashpoints Model of Public Disorder. |

### map/1-foundations-history/modern-turn/social-identity-theory.md

| line | sentence starts | class | action |
|---|---|---|---|
| 60 | It found no convincing support for | reword | Its verdict: the self-esteem hypothesis, taken in its unqualified version, lacks convincing support. |

### map/1-foundations-history/what-died/what-died-and-why.md

| line | sentence starts | class | action |
|---|---|---|---|
| 56 | [[drury-2009-everyone-for-themselves]]: interviews with 21 survivors of | fact-string | No action. Sample size with its object. |

### map/2-social-influence/norms/dynamic-norms.md

| line | sentence starts | class | action |
|---|---|---|---|
| 45 | Meta-analysis: 79 studies from 49 articles. | fact-string | No action. Study counts. |
| 51 | Direct replication in Britain with three | fact-string | No action. Arm sizes with arm names. |

### map/2-social-influence/norms/pluralistic-ignorance.md

| line | sentence starts | class | action |
|---|---|---|---|
| 51 | Months later the wives were more | reword | A follow-up some months on found their wives had more often applied for jobs and gone to interviews. |

### map/2-social-influence/norms/spiral-of-silence-model.md

| line | sentence starts | class | action |
|---|---|---|---|
| 44 | 42% of Facebook and Twitter users | reword | Among Facebook and Twitter users, 42% said they would post about it on those platforms. |
| 44 | Facebook users who felt their network | reword | On Facebook, a user who thought the network shared their view had roughly double the likelihood of taking part in a discussion there. |

### map/2-social-influence/obedience/engaged-followership.md

| line | sentence starts | class | action |
|---|---|---|---|
| 28 | People carry out harmful or unpleasant | generic | No action. Common connective phrase; matched source is not the cited one. |
| 57 | Obedient participants did not tend to | reword | Obedient participants mostly did not give identification with science as their reason. |

### map/2-social-influence/persuasion/cialdini-principles.md

| line | sentence starts | class | action |
|---|---|---|---|
| 48 | Scarcity: a meta-analysis of 416 effect | fact-string | No action. Effect and study counts. |

### map/2-social-influence/persuasion/elaboration-likelihood-model.md

| line | sentence starts | class | action |
|---|---|---|---|
| 45 | Meta-analysis by an author outside the | reword | Replace the clause after the colon: "the results mostly fit the predicted interaction." |

### map/3-emotion-identity/collective-emotion/collective-fear.md

| line | sentence starts | class | action |
|---|---|---|---|
| 62 | Online: among 62,114 Twitter users after | fact-string | No action. Sample size with event name. |

### map/3-emotion-identity/emotional-contagion/digital-emotion-contagion.md

| line | sentence starts | class | action |
|---|---|---|---|
| 47 | Negative posts followed exposure to 4.34% | reword | Replace both sentences: "On average, users had seen 4.34% more negative content than their baseline before a negative post, and 4.50% more positive content before a positive post." |

### map/3-emotion-identity/emotional-contagion/emotional-contagion-mimicry.md

| line | sentence starts | class | action |
|---|---|---|---|
| 50 | The original difference in funniness ratings | fact-string | No action. Figure with its unit. |

### map/3-emotion-identity/identity/identity-fusion.md

| line | sentence starts | class | action |
|---|---|---|---|
| 51 | Meta-analysis: 90 studies from 55 reports, | fact-string | No action. Study counts. |

### map/3-emotion-identity/identity/shared-fate.md

| line | sentence starts | class | action |
|---|---|---|---|
| 46 | Interviews with 21 survivors of 11 | fact-string | No action. Sample size with its object. |
| 47 | Survey of 1240 adults affected by | fact-string | No action. Sample size with event name. |

### map/3-emotion-identity/leadership/identity-leadership-model.md

| line | sentence starts | class | action |
|---|---|---|---|
| 45 | Meta-analysis, k = 128, N = | generic | No action. Effect-size label with the paper's term. |

### map/3-emotion-identity/needs/status-seeking.md

| line | sentence starts | class | action |
|---|---|---|---|
| 40 | Phylogenetic meta-analysis of 288 associations from | fact-string | No action. Study counts. |

### map/4-collective-dynamics/diffusion/bass-diffusion-model.md

| line | sentence starts | class | action |
|---|---|---|---|
| 50 | [[van-den-bulte-2004-contagion-income-heterogeneity]] found the imitation-to-innovation ratio is | generic | No action. Common phrase; matched source is an unrelated paper. |

### map/4-collective-dynamics/diffusion/cumulative-advantage.md

| line | sentence starts | class | action |
|---|---|---|---|
| 40 | The best songs rarely did poorly | reword | Top-quality songs seldom ended near the bottom, and the lowest-quality songs seldom ended near the top ([[salganik-2006-music-lab]]). |

### map/4-collective-dynamics/networks/clustering-and-weak-ties.md

| line | sentence starts | class | action |
|---|---|---|---|
| 29 | https://api.openalex.org/works/doi:10.1126/science.1081058 (200): Dodds abstract (more than | generic | No action. Frontmatter record: number string, no source sentence stored. |
| 77 | The published analysis reports about 2 | fact-string | No action. Two counts with their objects. |

### map/4-collective-dynamics/networks/homophily.md

| line | sentence starts | class | action |
|---|---|---|---|
| 47 | Ideological segregation in political news was | reword | Ideological segregation in political news was high. It grew at each step: from what users could have seen, to what their feeds showed them, to what they engaged with. |

### map/4-collective-dynamics/networks/simple-versus-complex-contagion.md

| line | sentence starts | class | action |
|---|---|---|---|
| 83 | In March 2013 about 3 million | reword | In March 2013 about 3 million people on Facebook swapped their profile photo for an equals sign to back same-sex marriage. |

### map/5-judgment-uncertainty/cultural-learning/prestige-bias.md

| line | sentence starts | class | action |
|---|---|---|---|
| 48 | Players used it when it signalled | reword | Players relied on it under two conditions: the cue pointed to success, and they had no direct information on who was succeeding. |

### map/5-judgment-uncertainty/forecasting-mimesis/forecasting-and-calibration.md

| line | sentence starts | class | action |
|---|---|---|---|
| 58 | old: improved Brier scores by 6 | reword | Frontmatter record, stores the old copied wording. Replace the stored wording by a pointer: set the `old:` value to "(old wording removed 2026-12-26; see git history)". |
| 71 | Edit 2, Chang bullet: the abstract | reword | Frontmatter record, restates the abstract sentence. Replace the stored wording by a pointer: "Edit 2, Chang bullet: checked against the Chang abstract (training under one hour; Brier gain of 6 to 11% against control; four-year series)." Keep the rest of the entry. |
| 105 | [[hauenstein-2024-teams-training]] reanalysed the first 2 years | generic | No action. Date phrase. |

### map/5-judgment-uncertainty/forecasting-mimesis/mimetic-desire.md

| line | sentence starts | class | action |
|---|---|---|---|
| 67 | The authors report that the best | reword | The authors report that top-quality songs seldom ended near the bottom and the lowest-quality songs seldom near the top ([[salganik-2006-music-lab]]). |

### map/5-judgment-uncertainty/heuristics-prospect/affect-heuristic.md

| line | sentence starts | class | action |
|---|---|---|---|
| 63 | Gigerenzer analysed transport data for the | generic | No action. Plain name of the counted object. |

### map/6-markets/herding/analyst-herding.md

| line | sentence starts | class | action |
|---|---|---|---|
| 52 | Bold forecasts are more accurate than | reword | Forecasts that herd are less accurate than bold ones. |

### map/6-markets/mania-anatomy/narrative-economics.md

| line | sentence starts | class | action |
|---|---|---|---|
| 85 | A series of experiments showed that | reword | A series of experiments showed that the narrative a household holds affects the inflation it expects. |

### map/6-markets/microstructure/forced-selling.md

| line | sentence starts | class | action |
|---|---|---|---|
| 56 | Robinhood users increased their holdings in | reword | During the market fall of March 2020, Robinhood users added to their positions. |

### map/6-markets/microstructure/short-squeezes.md

| line | sentence starts | class | action |
|---|---|---|---|
| 55 | For most stocks the probability of | reword | Replace the second sentence: "Most stocks face a very low chance of a recall-driven squeeze." |

### map/6-markets/retail-era/crypto-cycles.md

| line | sentence starts | class | action |
|---|---|---|---|
| 53 | The same traders are contrarian in | reword | In stocks and gold these retail traders act as contrarians; in cryptocurrencies the same people follow a momentum-like strategy. |

### map/6-markets/retail-era/finfluencers.md

| line | sentence starts | class | action |
|---|---|---|---|
| 67 | Over 50 days, bulls see 62 | reword | Over 50 days, a bull's feed carries 62 more bullish messages than a bear's, and 24 fewer bearish ones. |

### map/6-markets/retail-era/trading-apps.md

| line | sentence starts | class | action |
|---|---|---|---|
| 52 | The same investor in the same | generic | No action. Design phrase. |

### map/6-markets/sentiment/limits-to-arbitrage.md

| line | sentence starts | class | action |
|---|---|---|---|
| 49 | Returns were 26% lower out of | reword | Out of sample, returns were lower by 26%; after publication, by 58%. (Alone this run is a fact-string; reworded because the sentence follows the abstract and the line is edited for the next run.) |
| 49 | What survived sat in stocks with | reword | Returns stayed higher for predictor portfolios concentrated in illiquid stocks with high idiosyncratic risk. |

### map/7-media-digital-crowds/attention-ranking/attention-economy.md

| line | sentence starts | class | action |
|---|---|---|---|
| 39 | A Twitter hashtag stayed in the | reword | The mean time a Twitter hashtag spent in the hourly top 50 fell from 17.5 hours in 2013 to 11.9 hours in 2016 ([[lorenz-spreen-2019-accelerating-attention]]). |

### map/7-media-digital-crowds/attention-ranking/engagement-ranking.md

| line | sentence starts | class | action |
|---|---|---|---|
| 90 | Out-party feeling shifted by roughly 2 | generic | No action. Scale phrase; unrelated paper. |

### map/7-media-digital-crowds/misinformation/debunking.md

| line | sentence starts | class | action |
|---|---|---|---|
| 93 | A meta-analysis of 52 independent samples | fact-string | No action. Effect-size range with its term. |

### map/7-media-digital-crowds/misinformation/misinformation-spread.md

| line | sentence starts | class | action |
|---|---|---|---|
| 31 | where: "Evidence, base-rate bullet", old: "Fake | reword | Frontmatter record, stores the old copied wording. Replace the stored wording by a pointer: set the `old:` value to "(old wording removed 2026-12-26; see git history)". |
| 74 | Against the minimal view: supersharers still | fact-string | No action. Share with its object. |

### map/7-media-digital-crowds/online-collectives/parasocial-bonds.md

| line | sentence starts | class | action |
|---|---|---|---|
| 52 | A study of 62,114 Twitter users | fact-string | No action. Sample size with event name. |

### map/7-media-digital-crowds/online-collectives/pile-ons.md

| line | sentence starts | class | action |
|---|---|---|---|
| 53 | The authors of an experiment and | generic | No action. Method phrase. |

### map/7-media-digital-crowds/polarization/echo-chambers.md

| line | sentence starts | class | action |
|---|---|---|---|
| 33 | where: "Evidence, whole-diets bullet", old: "overlapped | reword | Frontmatter record, stores the old copied wording. Replace the stored wording by a pointer: set the `old:` value to "(old wording removed 2026-12-26; see git history)". |
| 72 | An analysis of more than 100 | fact-string | No action. Item count with its object. |

### map/7-media-digital-crowds/propaganda-agenda-framing/agenda-setting.md

| line | sentence starts | class | action |
|---|---|---|---|
| 48 | A pooling of 67 studies published | fact-string | No action. Statistic with its value. |

### map/7-media-digital-crowds/virality/virality-drivers.md

| line | sentence starts | class | action |
|---|---|---|---|
| 48 | In 22,743 headline tests at Upworthy, | fact-string | No action. Rate with its figure; word order differs from the abstract. |
| 75 | Copying a past hit's emotional recipe | generic | No action. Statistical phrase. |

### map/8-movements-physical-crowds/emergencies/collective-resilience.md

| line | sentence starts | class | action |
|---|---|---|---|
| 53 | [[drury-2009-london-bombings]]: qualitative coding of accounts from | fact-string | No action. Sample sizes with event. |

### map/8-movements-physical-crowds/emergencies/panic-myth.md

| line | sentence starts | class | action |
|---|---|---|---|
| 75 | A fire at The Station nightclub | generic | No action. Event and place name. |

### map/8-movements-physical-crowds/riots/policing-legitimacy.md

| line | sentence starts | class | action |
|---|---|---|---|
| 58 | The meta-analysis did not find a | generic | No action. Statistical phrase; unrelated paper. |

### map/8-movements-physical-crowds/ritual-crowds/festival-crowds.md

| line | sentence starts | class | action |
|---|---|---|---|
| 53 | Identification with the crowd predicted feeling | reword | Replace the second sentence: "Attendees who identified with the crowd felt safer, in part because they expected help from others and trusted them." |
| 69 | Videos show that people stumbled and | reword | On the video recordings people trip and fall onto one another in a chain reaction, which the authors trace to crowd turbulence. |

### map/8-movements-physical-crowds/ritual-crowds/pilgrimage-crowds.md

| line | sentence starts | class | action |
|---|---|---|---|
| 62 | [[tewari-2012-mass-gatherings-wellbeing]]: 416 pilgrims at a month-long | generic | No action. Plain description of the Magh Mela; matched note is a sister study of the same event. |

## frontier

### frontier/frontier-collective-intelligence-and-forecasting.md

| line | sentence starts | class | action |
|---|---|---|---|
| 87 | almaatouq-2020 statements read against the note | generic | No action. Frontmatter record: number string. |
| 206 | Lay people tell true news from | generic | No action. Category labels. |
| 225 | Wherever feedback was given it came | generic | No action. Common phrase; unrelated paper. |

### frontier/frontier-generative-ai-and-synthetic-crowds.md

| line | sentence starts | class | action |
|---|---|---|---|
| 14 | Talk2AI is recorded in hypothesis-ai-persuasion-edge-fades (What | generic | No action. Frontmatter record: list of three topic names. |
| 250 | Velez pilot: 4,423 assigned, 21 to | reword | Frontmatter record. Replace the stored wording by the body's own wording: "prompt acted only when the user raised social media". |
| 367 | A five-item social-media index moved 0.168 | reword | Replace the clause after the semicolon: "the endline, about nine weeks after removal, showed a gap of about 0.03 s.d., not statistically significant (same bullet)." |

### frontier/frontier-misinformation-and-correction.md

| line | sentence starts | class | action |
|---|---|---|---|
| 226 | [[bergeron-boutin-2026-untrustworthy-sources-meta]], preregistered, all active adult users: | fact-string | No action. Two shares with their objects. |
| 244 | [[allen-2024-vaccine-skeptical-facebook]]: one debunked item lowered stated | fact-string | No action. Figure with its unit. |
| 258 | On the supply side, 11 of | fact-string | No action. Count with its object. |
| 258 | For the United States after 2020 | reword | Replace the clause from "while mean visits" to "P = 0.029)": "while people who did visit made more visits each: a mean of 46.0 in 2024 (95% CI 23.4 to 68.6), up from 22.8 in 2020 (one-tailed P = 0.029)". |

### frontier/frontier-pandemic-collective-behaviour.md

| line | sentence starts | class | action |
|---|---|---|---|
| 61 | New finds that change Unknown and | generic | No action. Frontmatter record: survey item label, found in 3 sources. |
| 62 | New finds that change Unknown and | reword | Frontmatter record, stores the abstract's result sentences. Replace the stored wording by a pointer: keep the citation and the "bears on" part, and put "(figures: see [[ireland-2026-science-versus-scientists-trust]], Key findings; old wording in git history)" in place of the result clauses of this entry. One edit covers every run of this entry. |
| 62 | Strong trust in scientists rose slightly; | reword | Frontmatter record, stores the abstract's result sentences. Replace the stored wording by a pointer: keep the citation and the "bears on" part, and put "(figures: see [[ireland-2026-science-versus-scientists-trust]], Key findings; old wording in git history)" in place of the result clauses of this entry. One edit covers every run of this entry. |
| 62 | Strong trust in scientists rose slightly; | reword | Frontmatter record, stores the abstract's result sentences. Replace the stored wording by a pointer: keep the citation and the "bears on" part, and put "(figures: see [[ireland-2026-science-versus-scientists-trust]], Key findings; old wording in git history)" in place of the result clauses of this entry. One edit covers every run of this entry. |
| 254 | US surveillance fits: emergency visits for | generic | No action. Plain name of the counted object. |
| 275 | A second, independent team found a | fact-string | No action. Figure with its unit. |
| 276 | [[sutin-2022-personality-change-pandemic]] reports trait declines of about | fact-string | No action. Effect size in words. |

### frontier/hypothesis-exchange-helps-mean-hurts-vote.md

| line | sentence starts | class | action |
|---|---|---|---|
| 87 | The authors' model matched 79%, 76% | fact-string | No action. Three shares in the paper's order. |

### frontier/hypothesis-forum-fame-dilutes-signal.md

| line | sentence starts | class | action |
|---|---|---|---|
| 27 | Cookson, Lu, Mullins and Niessner, The | generic | No action. Frontmatter record: reference string (title, journal, year). |
| 214 | In both the working paper and | generic | No action. Statistical phrase; unrelated paper. |

### frontier/hypothesis-hostility-edge-from-ranking.md

| line | sentence starts | class | action |
|---|---|---|---|
| 17 | Primary pages re-opened by the skeptic: | generic | No action. Frontmatter record: number string. |
| 59 | skeptic recheck 2026-12-14, fail reason (bar | generic | No action. Frontmatter record: registered-report boilerplate with a date. |
| 217 | The chronological feed decreased the amount | reword | Frontmatter record, restates the abstract sentence. Replace the stored wording by a pointer: "Guess abstract: on Facebook the time-ordered feed lowered how much uncivil or slur-containing content users saw. An amount, as the edit says." |

### frontier/hypothesis-network-level-feed-effects.md

| line | sentence starts | class | action |
|---|---|---|---|
| 55 | Feasibility uses the stray-2026 note (Replication | reword | Frontmatter record. Replace the last clause: "the Stray html confirms it and adds that the authors expect those second-order effects to be positive." |

### frontier/hypothesis-science-trust-fall-is-partisan.md

| line | sentence starts | class | action |
|---|---|---|---|
| 26 | Ireland 2026, SocArXiv preprint doi 10.31235/osf.io/sbgjq_v1 | reword | Frontmatter record, stores the abstract's result sentences. Replace the stored wording by a pointer: keep the citation and the "bears on" part, and put "(figures: see [[ireland-2026-science-versus-scientists-trust]], Key findings; old wording in git history)" in place of the result clauses of this entry. One edit covers every run of this entry. |
| 26 | Ireland 2026, SocArXiv preprint doi 10.31235/osf.io/sbgjq_v1 | reword | Frontmatter record, stores the abstract's result sentences. Replace the stored wording by a pointer: keep the citation and the "bears on" part, and put "(figures: see [[ireland-2026-science-versus-scientists-trust]], Key findings; old wording in git history)" in place of the result clauses of this entry. One edit covers every run of this entry. |
| 26 | Strong trust in scientists rose slightly | reword | Frontmatter record, stores the abstract's result sentences. Replace the stored wording by a pointer: keep the citation and the "bears on" part, and put "(figures: see [[ireland-2026-science-versus-scientists-trust]], Key findings; old wording in git history)" in place of the result clauses of this entry. One edit covers every run of this entry. |
| 26 | Strong trust in scientists rose slightly | reword | Frontmatter record, stores the abstract's result sentences. Replace the stored wording by a pointer: keep the citation and the "bears on" part, and put "(figures: see [[ireland-2026-science-versus-scientists-trust]], Key findings; old wording in git history)" in place of the result clauses of this entry. One edit covers every run of this entry. |
| 148 | Corrected clause holds: Democrats 88%, and | generic | No action. Frontmatter record: survey item label, found in 3 sources (the same entry needs the edit given for the next run). |
| 148 | Corrected clause holds: Democrats 88%, and | reword | Frontmatter record, restates the page sentence. Replace the stored wording by a pointer: "Corrected clause holds: Democrats 88%, which the page puts close to the pre-pandemic level for that share; Republicans 66%, against 85% in April 2020." One edit covers both runs of this entry. |
| 169 | The two skeptic edits hold as | generic | No action. Frontmatter record: survey item label, found in 3 sources. |

### frontier/hypothesis-staff-guidance-cuts-delay.md

| line | sentence starts | class | action |
|---|---|---|---|
| 32 | The announcement survivors named as an | generic | No action. Frontmatter record: common phrase for the event. |
| 176 | For a two-sided test at 0.05 | generic | No action. Statistical phrase; unrelated paper. |

### frontier/hypothesis-stockpiling-follows-announcements.md

| line | sentence starts | class | action |
|---|---|---|---|
| 178 | The United Kingdom lockdown was announced | generic | No action. Official guidance wording, a public statement; 6 words. |

### frontier/hypothesis-tic-wave-recedes-with-restrictions.md

| line | sentence starts | class | action |
|---|---|---|---|
| 91 | The Discussion repeats that the peak | generic | No action. Frontmatter record: event name with a date. |
| 207 | First UK lockdown announced 23 March | fact-string | No action. Timeline entry with its date. |

## ledger

### ledger/claims/anomaly-returns-persist-where-arbitrage-is-costly.md

| line | sentence starts | class | action |
|---|---|---|---|
| 42 | They were higher in stocks with | reword | They stayed higher for predictor portfolios concentrated in illiquid stocks with high idiosyncratic risk. |

### ledger/claims/anonymity-makes-crowds-antisocial.md

| line | sentence starts | class | action |
|---|---|---|---|
| 37 | It found little support for the | generic | No action. Common phrase of two terms; matched source is not the cited one. |

### ledger/claims/backfire-effect.md

| line | sentence starts | class | action |
|---|---|---|---|
| 21 | [[guess-2020-counter-attitudinal-backlash]] ran three survey experiments, two | reword | [[guess-2020-counter-attitudinal-backlash]] ran three survey experiments: two used Mechanical Turk samples and the third a sample representative of the national population. |

### ledger/claims/ego-depletion.md

| line | sentence starts | class | action |
|---|---|---|---|
| 21 | The data were 4 times more | reword | Replace the sentence that starts "The data were 4 times": "The confirmatory Bayesian test favoured no effect by a factor of 4 over an alternative centred on an effect of 0.30." |

### ledger/claims/exchange-after-first-estimates-helps.md

| line | sentence starts | class | action |
|---|---|---|---|
| 50 | Added: the reanalysis found the mean | generic | No action. Frontmatter record: number string. |
| 64 | Mean improved in 72%, 55% and | generic | No action. Frontmatter record: number string. |
| 109 | On this claim's own measure the | fact-string | No action. Three shares in the paper's order. |

### ledger/claims/fake-news-exposure-is-concentrated.md

| line | sentence starts | class | action |
|---|---|---|---|
| 4 | claim: Exposure to and sharing of | generic | No action. Claim field: topic phrase. |
| 31 | Supersharers reached 5.2% of registered voters | fact-string | No action. Share with its object. |
| 34 | [[bergeron-boutin-2026-untrustworthy-sources-meta]], a preregistered whole-platform study, reports | fact-string | No action. Two shares with their objects. |

### ledger/claims/forecasting-skill-is-real-and-trainable.md

| line | sentence starts | class | action |
|---|---|---|---|
| 33 | https://api.openalex.org/works/doi:10.1017/s1930297500004599 (200): Chang 2016 abstract rebuilt; | generic | No action. Frontmatter record: number phrase. |
| 44 | old: improved Brier scores by 6 | reword | Frontmatter record, stores the old copied wording. Replace the stored wording by a pointer: set the `old:` value to "(old wording removed 2026-12-26; see git history)". |
| 46 | The old text shared a 7-token | reword | Frontmatter record, quotes the copied run. Replace the stored wording by a pointer: "The old text shared a 7-token run with the Chang abstract; the new text shares only the number phrase." |

### ledger/claims/lasting-isolation-residue.md

| line | sentence starts | class | action |
|---|---|---|---|
| 38 | Sun abstract re-opened at https://api.openalex.org/works/doi:10.1136/bmj-2022-074224: the | generic | No action. Frontmatter record: date string. |
| 39 | Other sentences match their notes: 19 | generic | No action. Frontmatter record: effect size in words. |
| 67 | By 2021 to 2022, extraversion and | fact-string | No action. Effect size in words. |

### ledger/claims/parasocial-crowds-synchronize-like-physical-ones.md

| line | sentence starts | class | action |
|---|---|---|---|
| 32 | For part one, [[garcia-2019-collective-emotions-paris]] tracked 62,114 | fact-string | No action. Sample size with event name. |

### ledger/claims/pluralistic-ignorance-is-common-and-correctable.md

| line | sentence starts | class | action |
|---|---|---|---|
| 27 | The best case is [[bursztyn-2020-misperceived-norms]]: Saudi | reword | Replace the last clause of the sentence: "and a follow-up some months on found their wives had more often applied for, and been interviewed for, work outside the home." |

### ledger/claims/prebunking-durability.md

| line | sentence starts | class | action |
|---|---|---|---|
| 62 | In [[maertens-2021-long-term-inoculation]] the effect was no | generic | No action. Statistical phrase; unrelated paper. |

### ledger/claims/retail-attention-herds-predict-poor-returns.md

| line | sentence starts | class | action |
|---|---|---|---|
| 50 | [[barber-2009-retail-trades-move-markets]] found stocks heavily bought by | reword | [[barber-2009-retail-trades-move-markets]] found that the stocks individuals bought most heavily returned 4.4 percentage points less over the following year than the stocks they sold most heavily. |
| 52 | [[da-2011-in-search-of-attention]] used Google searches for Russell | generic | No action. Index name with dates. |

### ledger/claims/shorter-attention-wave-half-life.md

| line | sentence starts | class | action |
|---|---|---|---|
| 16 | On Twitter, a hashtag stayed in | reword | On Twitter, the mean time a hashtag spent in the hourly top 50 fell from 17.5 hours in 2013 to 11.9 hours in 2016. |

### ledger/claims/social-influence-makes-hits-unpredictable.md

| line | sentence starts | class | action |
|---|---|---|---|
| 46 | Its authors read that as a | reword | Its authors conclude that cumulative advantage explains less than earlier work assumed. |

### ledger/claims/social-media-lowers-protest-coordination-costs.md

| line | sentence starts | class | action |
|---|---|---|---|
| 36 | [[enikolopov-2020-social-media-protest]] uses an instrument for VK | generic | No action. Name and date string. |
| 36 | [[enikolopov-2020-social-media-protest]] uses an instrument for VK | reword | Replace the second sentence: "In the published specification, 10% higher penetration made a protest 4.6% more likely in a city and raised its count of protesters by 19%." |

### ledger/claims/troll-farms-shift-opinion.md

| line | sentence starts | class | action |
|---|---|---|---|
| 29 | Social bots deployed to carry out | reword | Frontmatter record, restates the abstract sentence. Replace the stored wording by a pointer: "Monsted abstract rebuilt: a controlled Twitter experiment that used social bots to spread information in a coordinated way; the word hashtag does not appear." |
| 113 | Exposure to Russian accounts was concentrated: | fact-string | No action. Two shares with their objects. |

### ledger/claims/trust-migration-from-institutions-to-in-groups.md

| line | sentence starts | class | action |
|---|---|---|---|
| 28 | https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/ (HTTP 200): Key findings give | generic | No action. Frontmatter record: number and date string. |
| 101 | Across the 95 countries interviewed in | generic | No action. Method and date string. |

## library

### library/bench/aguirre-2011-station-fire.md

| line | sentence starts | class | action |
|---|---|---|---|
| 26 | A quantitative case study of the | generic | No action. Event and place name. |

### library/bench/alnabulsi-2014-hajj-density-safety.md

| line | sentence starts | class | action |
|---|---|---|---|
| 37 | Identification with the crowd moderated the | generic | No action. Statistical phrase. |

### library/bench/balliet-2014-ingroup-favoritism-meta.md

| line | sentence starts | class | action |
|---|---|---|---|
| 28 | People cooperate more with members of | generic | No action. Common phrase. |

### library/bench/celen-2004-cascades-vs-herds.md

| line | sentence starts | class | action |
|---|---|---|---|
| 28 | A herd (everyone acts alike) is | generic | No action. Common phrase; unrelated paper. |

### library/bench/chen-2006-analysts-weighting.md

| line | sentence starts | class | action |
|---|---|---|---|
| 31 | On average, analysts put too much | generic | No action. Common phrase; unrelated paper. |

### library/bench/chen-2014-stock-opinions-social-media.md

| line | sentence starts | class | action |
|---|---|---|---|
| 46 | The authors measure the tone of | generic | No action. Common phrase, 2 unrelated papers. |

### library/bench/chenoweth-2011-why-civil-resistance-works.md

| line | sentence starts | class | action |
|---|---|---|---|
| 35 | Lehoucq sentence checked against the OpenAlex | reword | Frontmatter record, restates the Lehoucq abstract. Replace the stored wording by a pointer: "the note's Lehoucq sentence matches the abstract (failure rates of civil disobedience and of violence against authoritarian regimes put on a par; dictators' choices shape whether the opposition stays peaceful)." |

### library/bench/cohen-cole-2008-obesity-contagious.md

| line | sentence starts | class | action |
|---|---|---|---|
| 32 | Christakis and Fowler sentences checked against | reword | Frontmatter record, restates the abstract clause. Replace the stored wording by a pointer: "a review by the two original authors of their own research, which concedes that the methods now in use have limits, some of them hard to avoid." |

### library/bench/festinger-1952-deindividuation.md

| line | sentence starts | class | action |
|---|---|---|---|
| 41 | [[reicher-1995-side-model]] reinterprets the same conditions as | reword | [[reicher-1995-side-model]] reads the same conditions differently: people move from a personal to a group identity and do not lose their sense of self. |

### library/bench/fowler-2008-spread-happiness.md

| line | sentence starts | class | action |
|---|---|---|---|
| 33 | Christakis and Fowler sentences checked against | reword | Frontmatter record, restates the abstract clause. Replace the stored wording by a pointer: "a review by the two original authors of their own research, which concedes that the methods now in use have limits, some of them hard to avoid." |

### library/bench/goldstein-2008-room-viewpoint.md

| line | sentence starts | class | action |
|---|---|---|---|
| 35 | A norm about guests who stayed | generic | No action. Label of the norm condition. |

### library/bench/henein-2008-crowds-made-of-people.md

| line | sentence starts | class | action |
|---|---|---|---|
| 50 | Its picture matches the interviews in | generic | No action. Common phrase; unrelated report. |

### library/bench/henrich-1998-conformist-transmission.md

| line | sentence starts | class | action |
|---|---|---|---|
| 31 | As the title states, the paper | generic | No action. Standard definition phrase. |

### library/bench/kruglanski-2014-significance-quest.md

| line | sentence starts | class | action |
|---|---|---|---|
| 45 | Its abstract, read there, reports a | reword | Replace the clause before the semicolon: "Its abstract, read there, reports a sample of 1,496 people whose crimes in the United States had an ideological motive". |

### library/bench/rosenthal-1964-thirty-eight-witnesses.md

| line | sentence starts | class | action |
|---|---|---|---|
| 28 | The short book that fixed the | generic | No action. Known coincidence (work/wording-flags-4.md). |

### library/bench/simoiu-2019-wisdom-at-scale.md

| line | sentence starts | class | action |
|---|---|---|---|
| 64 | Conditions.** Each participant was randomly assigned | generic | No action. Known coincidence (work/wording-flags-4.md, same sentence). |
| 64 | Each participant was randomly assigned to | generic | No action. Known coincidence (work/wording-flags-4.md). |

### library/bench/state-2015-equal-sign.md

| line | sentence starts | class | action |
|---|---|---|---|
| 35 | Observational study of Facebook data from | generic | No action. Plain description of the event; 7 tokens. |

### library/bench/strandberg-2017-like-minded-deliberation-norms.md

| line | sentence starts | class | action |
|---|---|---|---|
| 37 | Free discussion without rules produced group | generic | No action. Term phrase. |

### library/bench/van-den-bulte-2004-contagion-income-heterogeneity.md

| line | sentence starts | class | action |
|---|---|---|---|
| 34 | The ratio is higher in countries | generic | No action. Common phrase; unrelated paper. |

### library/core-50/guess-2023-feed-algorithms.md

| line | sentence starts | class | action |
|---|---|---|---|
| 41 | They saw more political content and | generic | No action. Term phrase. |

### library/core-50/vosoughi-2018-true-false-news.md

| line | sentence starts | class | action |
|---|---|---|---|
| 54 | The abstract reports about 126,000 stories, | fact-string | No action. Counts with their objects. |

### library/frontier-2020s/andreoni-2021-social-tipping.md

| line | sentence starts | class | action |
|---|---|---|---|
| 30 | Materials and Methods: subjects paid privately | generic | No action. Frontmatter record: method phrase; unrelated paper. |

### library/frontier-2020s/bail-2020-ira-twitter-attitudes.md

| line | sentence starts | class | action |
|---|---|---|---|
| 31 | The authors found no evidence of | generic | No action. Frontmatter record: common phrase; unrelated paper. |
| 157 | The authors found no evidence of | generic | No action. Common phrase; unrelated paper. |

### library/frontier-2020s/ballot-2026-chatbots-conspiracy-ai-label.md

| line | sentence starts | class | action |
|---|---|---|---|
| 80 | 87 participants who voiced doubts that | generic | No action. Common phrase; unrelated paper. |

### library/frontier-2020s/barr-2023-bethnal-green.md

| line | sentence starts | class | action |
|---|---|---|---|
| 48 | It concedes a point the simple | generic | No action. Common phrase; unrelated report. |

### library/frontier-2020s/bentall-2021-pandemic-buying.md

| line | sentence starts | class | action |
|---|---|---|---|
| 61 | Its time frame is worded as | generic | No action. Response-scale labels. |

### library/frontier-2020s/boulianne-2020-twenty-years-digital-media.md

| line | sentence starts | class | action |
|---|---|---|---|
| 31 | The link between digital media use | generic | No action. Known coincidence (work/wording-flags-4.md). |

### library/frontier-2020s/brand-2020-prestige-online.md

| line | sentence starts | class | action |
|---|---|---|---|
| 36 | New sentences checked against abstracts re-fetched | reword | Frontmatter record. Replace the stored wording: "(conceptual critique: doubts that prestige bias explains more than goal-directed agency does; questions how prestige is defined in empirical work)". |

### library/frontier-2020s/burton-2021-reconsidering-moral-contagion.md

| line | sentence starts | class | action |
|---|---|---|---|
| 31 | The moral contagion model performed no | generic | No action. Model-comparison phrase with the model's name. |

### library/frontier-2020s/carrillo-2026-talk2ai-llm-persuasion.md

| line | sentence starts | class | action |
|---|---|---|---|
| 40 | Analyses: transitions between binned feedback states | generic | No action. Method phrase. |

### library/frontier-2020s/fang-2025-chatbot-psychosocial-rct.md

| line | sentence starts | class | action |
|---|---|---|---|
| 31 | Participants were assigned to one of | generic | No action. Method phrase. |

### library/frontier-2020s/ferguson-2025-social-media-experiments.md

| line | sentence starts | class | action |
|---|---|---|---|
| 32 | So they cannot carry the causal | reword | So they cannot carry the causal claim that adolescents' mental health would get better if they spent less time on social media. |

### library/frontier-2020s/gu-2025-collective-oscillations.md

| line | sentence starts | class | action |
|---|---|---|---|
| 29 | Critique: the note said the finding | generic | No action. Frontmatter record: common phrase; unrelated paper. |

### library/frontier-2020s/hosseinmardi-2021-radical-content-youtube.md

| line | sentence starts | class | action |
|---|---|---|---|
| 93 | Far-right viewers are a small and | generic | No action. Known coincidence (work/wording-flags-4.md). |

### library/frontier-2020s/keane-2021-consumer-panic-covid.md

| line | sentence starts | class | action |
|---|---|---|---|
| 96 | Purchase data from the UK: [[oconnell-2021-pandemic-panic-buying-uk]] | generic | No action. Category label of the spending series. |

### library/frontier-2020s/kennedy-2023-trust-scientists-decline.md

| line | sentence starts | class | action |
|---|---|---|---|
| 46 | 73% said their confidence that scientists | generic | No action. Survey response labels. |

### library/frontier-2020s/kirk-2025-relationship-seeking-ai.md

| line | sentence starts | class | action |
|---|---|---|---|
| 101 | Influence tasks (p. 17; v1 p. | generic | No action. Common phrase across a sentence break. |

### library/frontier-2020s/lemahieu-2025-social-media-abstinence.md

| line | sentence starts | class | action |
|---|---|---|---|
| 34 | Abstinence had no significant effect on | generic | No action. Statistical phrase; unrelated paper. |

### library/frontier-2020s/pew-2025-public-trust-government.md

| line | sentence starts | class | action |
|---|---|---|---|
| 30 | It tracks, from 1958 to 2025, | generic | No action. Standard survey question wording. |

### library/frontier-2020s/prollochs-2021-emotions-rumors.md

| line | sentence starts | class | action |
|---|---|---|---|
| 33 | A companion paper by the same | generic | No action. Frontmatter record: title and journal. |

### library/frontier-2020s/prri-2021-qanon-american-politics.md

| line | sentence starts | class | action |
|---|---|---|---|
| 35 | The page gives a margin of | generic | No action. Survey-method phrase. |

### library/frontier-2020s/prri-2022-persistence-of-qanon.md

| line | sentence starts | class | action |
|---|---|---|---|
| 32 | The pooled data hold 2,776 QAnon | generic | No action. Survey-method phrase. |

### library/frontier-2020s/rauchfleisch-2026-persuasive-intent-disclosure.md

| line | sentence starts | class | action |
|---|---|---|---|
| 79 | Attitudes were measured on a 0 | generic | No action. Method phrase. |

### library/frontier-2020s/stray-2026-prosocial-ranking-challenge.md

| line | sentence starts | class | action |
|---|---|---|---|
| 82 | Preregistered field experiment during and after | generic | No action. Known coincidence (work/wording-flags-4.md). |
| 101 | That includes a 1.5-point drop on | generic | No action. Scale phrase. |

### library/frontier-2020s/tyson-2024-trust-scientists-policymaking.md

| line | sentence starts | class | action |
|---|---|---|---|
| 116 | 76% had confidence, a fair amount | generic | No action. Survey response labels. |
| 119 | Share with a great deal of | generic | No action. Survey response labels. |

### library/frontier-2020s/valkenburg-2022-umbrella-review.md

| line | sentence starts | class | action |
|---|---|---|---|
| 34 | Most reviews describe the association between | generic | No action. Topic phrase, found in 3 sources. |

### library/frontier-2020s/ye-2021-inertia-trend-seeking.md

| line | sentence starts | class | action |
|---|---|---|---|
| 86 | The rate does not rise with | generic | No action. Common phrase; unrelated paper. |

## exams

### exams/exam-explain-markets-and-digital.md

| line | sentence starts | class | action |
|---|---|---|---|
| 75 | Buyers typically paid 10 percent and | reword | A typical buyer put down 10 percent of the price and took a loan for the remainder. |
| 187 | Untrustworthy outlets took 2.3% of web | fact-string | No action. Two shares with their objects (the brief's own example type). |
| 196 | On Twitter, 1% of users accounted | fact-string | No action. Two shares with their objects. |

## methods

### methods/computational-social-science.md

| line | sentence starts | class | action |
|---|---|---|---|
| 55 | A time-ordered feed cut time on | reword | A time-ordered feed cut time on the platform, and users saw more political content and more content from untrustworthy sources ([[guess-2023-feed-algorithms]]). |

### methods/fieldwork.md

| line | sentence starts | class | action |
|---|---|---|---|
| 94 | [[drury-2009-london-bombings]] coded accounts from more than | fact-string | No action. Sample sizes with event. |

### methods/forecasting.md

| line | sentence starts | class | action |
|---|---|---|---|
| 72 | In [[grossmann-2023-societal-change-forecasts]], teams of social scientists | reword | In [[grossmann-2023-societal-change-forecasts]], the average team of social scientists did not beat simple statistical benchmarks or the pooled forecasts of lay people. |

## mind

### mind/playbooks/explain-a-viral-event.md

| line | sentence starts | class | action |
|---|---|---|---|
| 64 | About 3 million Facebook users changed | reword | About 3 million people on Facebook swapped their profile photo for an equals sign to back same-sex marriage. |
