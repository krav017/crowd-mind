# Red-team round 2, part M2: 3 units (one playbook, two methods guides)

- Date: 2026-12-28. Reviewer: skeptic. No repo file edited except this one.
- Units: 3. Pass: 0. Minor: 0. Fail: 3. Fail rate: 100% (3 of 3).
- Fails by firmness: 3 firm (unit 2 also carries one JC finding; unit 3 carries one advisory that is not counted).
- Fails by class: W49 with W53, twin drift on a design fact that the open full text settles (1: detect-synthetic-consensus); W54 copied run, plus W48/W49 a count line behind the library (1: computational-social-science); W53 with W52, a count and absence line answered by the open full text of a note the unit cites (1: forecasting).

## Checks run on all 3

- Earlier review records were not used as evidence. Each body was read whole and each sentence compared with the note, claim or card it links, as the file stands today.
- Links and grades: every wikilink resolves; every linked source note is `verified: true`; every linked file is `status: verified`. Every grade label beside a link equals today's grade of the linked card or claim (unit 1: 10 labels; unit 2: 12; unit 3: 13). No label is wrong.
- Four-place search: `python3 tools/carryback.py --unit <slug> --min-score 3` (unit 1: 0 candidates, 7 inline; unit 2: 32 candidates, 17 inline; unit 3: 10 candidates, 3 inline; all read); the Replication and critique section of every cited note; sibling card, claim and frontier files; every absence, "only", "two", "three" and "no outside" line tried by grep over `library/` (and `map/`, `ledger/claims/`, `frontier/` where the line names them).
- The 14 new papers: no unit says one of them has no note. Unit 2 links `haroon-2023-youtube-audit`; unit 3 links `dworschak-2023-civil-resistance-streetlight`.
- Wording: `python3 tools/wording_check.py --offline --cross --paths <file>`. Unit 1: 0 prose hits. Unit 3: 0 prose hits. Unit 2: 3 prose hits of 7 tokens (lines 70, 84, 101); two are stock phrases ending in a number, one is a run from the cited source's own abstract (finding 2a).
- Rules: no buy or sell instruction in any unit; unit 1 keeps to detection and defence and names no account holder; no quote over 15 words.
- Tool lines in unit 3, section 9: `python3 tools/score_forecasts.py --check` run (writes nothing): 0 errors, 12 logged, 12 open, 0 resolved, 0 overdue. `forecasts/log.csv`: seven columns, 12 distinct statements, earliest `resolve_by` 2027-06-30. `tools/score_forecasts.py`: `N_BINS = 10`, `MIN_FOR_MURPHY = 10`, `BASELINE = 0.25`, outcome must be empty, 0 or 1. Void rule equals `mind/05-forecasting-protocol.md` line 128 and `forecasts/reasoning-2026-12.md` line 37. Worked Brier example recomputed: (0.04 + 0.09 + 0.81) / 3 = 0.3133.
- Outside pages opened (client name generic): OpenAlex records and abstracts for 6 sources of unit 1, 14 of unit 2 and 18 of unit 3; Europe PMC for Moore 2023; PLOS ONE full texts of Mønsted 2017 and Rauchfleisch and Kaiser 2020; arXiv 2412.10981v1 (Benjamin 2023 full text); Crossref records of the two Science errata. science.org answered 403 for both errata pages; not worked around.

## Table

| # | unit | verdict | class | firmness | finding |
|---|---|---|---|---|---|
| 1 | mind/playbooks/detect-synthetic-consensus.md | fail | W49, W53 | firm | L42 says two held experiments varied the number of bots and that in the Twitter experiment the bots set how many sources reached a user; the PLOS full text shows 39 bots throughout and a source count per user that came from follow-backs, and the sibling hypothesis file already says it was not assigned. |
| 2 | methods/computational-social-science.md | fail | W54; W48, W49 | firm (W54); JC (W48, W49) | L101 shares a 7-word run with the abstract of its own cited source; L82 and L88 count three kinds of feed test and one line of evidence on reranked content, while the library and the sibling claim hold five more trials. |
| 3 | methods/forecasting.md | fail | W53, W52 | firm | L189 and L194 say only two records come near extremizing, both by the first tournament's team, and that no outside test is held; the guide's own search term hits `benjamin-2023-hybrid-forecasting`, whose open full text reports extremized pooled forecasts and a backcast in which less extremizing scored best. |

## Unit 1: mind/playbooks/detect-synthetic-consensus.md (fail, W49 with W53, firm)

Line 42: "Two other held experiments did plant bots and vary their number" and "In a field experiment on Twitter, coordinated bots set how many sources reached a user".

Evidence.

- PLOS ONE full text of Mønsted and colleagues 2017 opened today (https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0184148, HTTP 200). The botnet had 39 bots in every intervention. In phase 2 the bots followed accounts in one area and kept a shared list of accounts that followed any bot back; all bots then followed those accounts. The paper says many users ended up following one or several bots, and that this spread (its Fig 1B) is what let the authors study exposure from several sources. The model's count is the number of bots a user followed that posted the hashtag. The paper states it has no access to actual exposures, only attempted ones. Nothing assigns a user to a number of sources. Interventions ran from 15 November to 2 December 2014; the outcome is retweets.
- Sibling file `frontier/hypothesis-synthetic-majority-perception.md` already carries the full-text reading: the number of bots a user followed "was not assigned" and grew out of who followed back; it says the number of planted voices "was varied, or left to vary". The playbook is behind it.
- The Ye sentence in the same line holds: 2, 3 or 4 bots of 12 seats by design, 16 of 20 groups, no rise with more bots (note `ye-2021-inertia-trend-seeking`).

Exact correction. "One other held experiment planted bots and varied their number by design; a second left the number to vary. [Ye sentence unchanged.] In a field experiment on Twitter, 39 coordinated bots pushed the same hashtags. The number of distinct bots that reached a user was not assigned: it followed from which users had followed the bots back. A model in which sharing depends on the number of sources fitted the retweets better than a simple-contagion model, so this is a model fit on self-selected exposure, not a randomized dose ([monsted-2017-twitter-bots])."

Everything else in the unit held: line 40 against the Lewandowsky and Go notes and abstracts; step 8 (50 to 52% for people judging AI text; near-chance detection in the Go study); step 11 (the narrow claim solid, the parent contested, the absence line on a ledger claim tried by grep and true); line 85 against the Rauchfleisch and Kaiser full text (0.76 threshold, 15% bots, about 41% of flagged accounts human, about 80% of bots missed); the troll-farm claim placed near the bottom of contested.

Twin lines outside this unit that carry the same error (for the owners; not verdicts of this part):

- `map/7-media-digital-crowds/ai/synthetic-consensus.md`, Evidence, last bullet: says two bot experiments varied the number of planted accounts or sources.
- `library/bench/monsted-2017-twitter-bots.md`, Method: says the bots let the authors control how many sources reached a user. The note was written from the abstract; the abstract does not say that.

## Unit 2: methods/computational-social-science.md (fail; W54 firm, W48/W49 JC)

### 2a. W54, line 101 (firm)

Guide: "found verified accounts significantly more visible than unverified bots in two contentious political events".

Abstract of the cited source, González-Bailón and De Domenico 2021, re-fetched at https://api.openalex.org/works/doi:10.1073/pnas.2013443118: "verified accounts are significantly more visible than unverified bots in the coverage".

The shared run is 7 words ("significantly more visible than unverified bots in"), and with the dropped "are" it is 9 of 10 consecutive abstract words in order. `wording_check.py --offline --cross --paths` reports it as a prose hit. It is not a stock phrase. It sits exactly on the 7-word threshold.

Exact correction. "[gonzalez-bailon-2021-bots-less-central] studied two contentious political events. Accounts with the verified mark were seen far more than bots without it, and the gap was statistically significant."

The other two 7-token hits are not counted: line 70 ("used the platform for more than 15") is a criterion that ends in a number; line 84 ("points on a 100 point scale in") matches two unrelated texts.

### 2b. W48/W49, lines 82 and 88 (JC)

Line 82: "The library holds three kinds of test." Line 88: "reranked content moved feeling a little, in one line of evidence".

Held and not carried in the guide (no link to any of the five; grep of the guide for the five slugs: no hit):

- `liu-2025-youtube-filter-bubble`: four experiments, nearly 9,000 people, recommendations slanted or made more extreme on a YouTube-like site. Key findings: nearly all effects on affective polarization indistinguishable from zero.
- `ludwig-2023-news-recommender-polarization`: Germany, 750 readers, no condition differed from random selection on any polarization measure in the main-effect models.
- `rathje-2025-unfollowing-hyperpartisan-influencers`: paid unfollowing for a month on X, out-party feeling warmer, beta = 0.14; preprint.
- `jaidka-2026-elite-effect`: political leaders hidden from X timelines for about a month, no significant change in affective polarization; preprint.
- `levy-2021-social-media-news-polarization`: held under the same claim.

The sibling claim `ledger/claims/algorithms-drive-polarization.md` carries them (line 143, "Two papers tested recommenders in single sessions"; line 149, "Three more trials changed what reaches the feed without reranking it"), and so does `frontier/frontier-feeds-and-polarization.md`. The guide is behind both.

Why JC. No sentence in the guide is contradicted on a plain reading: the paragraph is about field tests of a ranker. On a strict reading, "three kinds" and "one line of evidence" are counts of what the library holds, and both are too low. The Liu result also bears on the reading at line 88: changed recommendation content left feeling toward the other side near zero in one sitting.

Exact correction. Line 82: "The library holds three kinds of field test of a ranker, and two further kinds beside them." Add after the three bullets: "Recommenders tested in one sitting: slanted or more extreme recommendations left affective polarization near zero in four experiments with nearly 9,000 people ([liu-2025-youtube-filter-bubble]); three news recommenders moved no polarization measure on average among 750 readers in Germany ([ludwig-2023-news-recommender-polarization]). What reaches the feed, with no reranking: unfollowing hyperpartisan accounts for a month warmed out-party feeling, beta = 0.14 ([rathje-2025-unfollowing-hyperpartisan-influencers], preprint); hiding political leaders for about a month left affective polarization unchanged ([jaidka-2026-elite-effect], preprint)." Line 88: replace "in one line of evidence" with "in one line of field evidence; a one-sitting test of slanted recommendations found next to nothing, and one of two trials that removed content without reranking found warmer feeling".

Everything else in the unit held against its notes and claims, including the Meta 2020 figures, the X switch experiment (0.12 standard deviations, 0.04 to 0.21), the bot-detection figures, the sampling figures and five absence lines (the only randomized test of feed tone; no note on lost platform access; no outside repeat of the Vosoughi coding check; no third party on the false-news dispute; the one held experiment that switched a ranker on).

## Unit 3: methods/forecasting.md (fail, W53 with W52, firm)

Line 189: "No source note in the library has extremizing as its subject (searched 2026-12-27: grep of `library/` ... for extremiz, away from 0.5, transform and recalibrat). Two records come near it. Both are by the first tournament's own team". Line 194: "No test by an outside team is held."

Evidence.

- The guide's own search term hits a note the guide cites twice. `grep -rn -i recalibrat library/` returns two notes: `mandel-2014-strategic-intelligence-forecasts` (which line 194 does carry, as a result on single forecasts) and `library/frontier-2020s/benjamin-2023-hybrid-forecasting.md`, Method, Aggregation: "recalibration for overconfidence" as a step in pooling the human forecasts (pp. 7-8). The guide does not mention it.
- arXiv 2412.10981v1 opened today (https://arxiv.org/pdf/2412.10981v1, HTTP 200, the version the note read). Section 3.5, p. 7: the SAGE team recalibrated by making individual forecasts less extreme and aggregate forecasts more extreme, closer to 0% or 100%; the net effect was a final aggregate slightly more extreme than with no recalibration; the best-scoring slot raised its extremization parameters over the season. Section 5.1, pp. 10-11: in that slot the aggregate was de-extremized at the start of the season and lightly extremized by the end; in the backcast the authors say that, in retrospect, what set the best human-aggregation model apart was that it "extremized aggregate forecasts less, especially at the start of the season".
- That is a third record near extremizing. It comes from another tournament (the 2019 Hybrid Forecasting Competition) and a team led from another institution; the note records one author shared with the first project. Its direction differs from the two records the guide gives: pushing the pooled forecast out was used, and less of it scored better.

So the count "Two records" is too low, "Both are by the first tournament's own team" is not true of what is held, and "No test by an outside team is held" stands only if "test" means a controlled contrast of an extremized mean against a plain one. The 2019 backcast is a comparison among pooling variants, not such a contrast. The guide's practical advice (log the plain mean; grade extremizing a hypothesis) is not overturned; the 2019 record supports the caution.

Exact correction. "Three records come near it. Two are by the first tournament's own team and neither has a source note. [two bullets unchanged] The third is held: in the 2019 Hybrid Forecasting Competition another team recalibrated its pooled human forecasts, pulling single forecasts in and pushing the pooled forecast out toward 0% or 100% ([benjamin-2023-hybrid-forecasting], arXiv version 1, section 3.5, p. 7). Its best-scoring entry de-extremized the pooled forecast early in the season and extremized it lightly by the end, and the authors judge in retrospect that extremizing less was what set that entry apart (section 5.1, pp. 10-11). It is a backcast over pooling variants with no test printed, and one author also wrote for the first project." Line 194: "No controlled test of an extremized against a plain mean by an outside team is held." The `benjamin-2023-hybrid-forecasting` note needs the two passages added first (librarian), since a guide may cite only what a note holds.

Advisory, not counted in the verdict (it would be JC by itself). Section 2 and the caution "Failures are recorded unevenly" (lines 103 and 109) do not carry the 2026 preprint exchange that the sibling claim and every sibling note carry: `crabtree-2026-peaceful-resistance-evidence` (a second outside re-run of the book, abstract only, low weight by the claim's ruling) and `chenoweth-2026-evidence-surprisingly-strong` (the team's reply, no weight). They contradict no sentence. A reader of line 109 would take the 2016 letter to be the team's only answer and Dworschak to be the only re-analysis. One clause would cure it: "A 2026 preprint by a second team reports the same fragility and the book's authors contest it; both are preprints read as abstracts ([crabtree-2026-peaceful-resistance-evidence], [chenoweth-2026-evidence-surprisingly-strong])." Line 103 also says the Anisin coding "is disputed" without a link to the held reply `onken-2021-criticisms-civil-resistance`.

Everything else in the unit held:

- Section 1 against the notes and the claim `forecasting-skill-is-real-and-trainable`: 0.29 to 0.41 and 0.49 to 0.66; 6 to 11%; the reanalysis of the first 2 years; one superforecaster per arm and the whole-distribution test (section 4.3); d = 0.56 after a session of about 30 minutes (arXiv v1, section 5.5, p. 14, re-read today); about 20 hours; 1,514 forecasts; the card's step 5.
- Section 2: 246 + 47 = 293; 137 incidents, 1883 to 2017; 67 fatal crushes, 1979 to 2025; five lists (grep of `library/` finds no sixth); 323 campaigns; 29 of 50 and 23 of 84; 48% and 30% (abstract re-fetched); 13, 11 and 3 of 11; the absence line on a rate for all 323 (the 2008 abstract re-fetched: no percentages).
- Section 3: decomposition absence line tried by grep (no note); Barrera-Lemarchand 2026 abstract re-fetched (1,140 deliberations, Study 2 N = 240).
- Sections 4 to 6: under half of the variance (abstract re-fetched); the 0 to 2 score variant (arXiv v1, p. 10); Mandel on calibration, discrimination and underconfidence (abstract re-fetched).
- Section 7: the exchange claim's split; Mercier; Frey (15 and 100); Stein (64.0% to 68.5%); 62 of 103; about 0.29 against 0.32 and one of five pooling rules; the Simoiu and Kontalexi sentences; Baron 2014 abstract re-fetched (five authors, four shared with the 2012 report as its note lists them).
- Section 8: 144 people (abstract re-fetched); no direct replication located (grep: only reanalyses are held); the Farrell reply.

Lead for the librarian from this unit: the `benjamin-2023-hybrid-forecasting` note compresses section 3.5 to "recalibration for overconfidence". The paper names two corrections in opposite directions, and the note's "Where the gain came from" bullet leaves out the authors' remark that less extremizing marked the best model.

## Not re-opened

- Unit 1: figures taken from notes whose full texts were not opened again today: Ye 2021 (12 seats, 2 to 4 bots, 16 of 20 groups), Go 2026 (d' = 0.36), Jakesch 2023 (50 to 52%), Lewandowsky 2019 (ten comments, ten names). Each matches its note.
- Unit 2: the texts of the two Science errata to the 2023 Meta feed paper (December 2024 and March 2026). Crossref lists both as corrections to 10.1126/science.abp9364; science.org answered 403 and no index serves the text. Also figures held only in full texts not opened again: Piccardi (about 2 points), Stray (9,386; 0.03), Gauthier (0.12; 0.04 to 0.21), Allcott 2024, Bergeron-Boutin, Beknazar-Yuzbashev, Vosoughi p. 1150, Mosleh (about 7%, Fig. 3B), Brady 2026, Milli (806), Haroon (100,000), Ibrahim (323). Each matches its note.
- Unit 3: Himmelstein correlations (publisher PDF), Katsagounos section 4.3 (PMC full text), Dworschak Figure 1 and pp. 6 to 8 (White Rose manuscript), Yang pp. 5 to 6, Vanumu, Edelmann, Feliciani section 2.1, Frey Tables 1 and 2, Stein p. 5, Da p. 12, Simoiu Table 3, Kontalexi Figure 7, the 2012 first-year report (Figure 3, pp. 39 to 42), Mercier Figure 2. Each matches its note. The Brier 1950 paper was never opened by anyone, as the guide says.

## Outside finds (no note; never a fail)

- Unit 1: Gallwitz and Kreil 2022 (doi 10.1007/978-3-031-18253-2_5); Martini and colleagues 2021 (doi 10.1177/20539517211033566); Yang, Ferrara and Menczer 2022 (doi 10.1007/s42001-022-00177-5); Diel and colleagues 2024 (doi 10.1016/j.chbr.2024.100538).
- Unit 2: Hosseinmardi and colleagues 2024 (doi 10.1073/pnas.2313377121); Ibrahim and colleagues 2023 (doi 10.1093/pnasnexus/pgad264); Brown and colleagues 2026 (doi 10.1080/10584609.2026.2671765); Horta Ribeiro, Veselovsky and West 2023 (doi 10.1609/icwsm.v17i1.22223); Fraxanet and colleagues 2025 (doi 10.1140/epjds/s13688-025-00585-3); González-Bailón and Lazer 2025 letter (doi 10.1073/pnas.2522011122); Wagner commentary (doi 10.1126/science.adi2430); Wang and Inbar 2022 (doi 10.1037/xge0001247); Lachanski and Pav 2017; Allcott, Gentzkow and Wittenbrink 2026 (doi 10.1257/pol.20240806); Allcott, Kiefer and Tangkitvanich 2025 (doi 10.2139/ssrn.5341362).
- Unit 3: Baron and colleagues 2014 (doi 10.1287/deca.2014.0293); Ungar and colleagues 2012 (AAAI Technical Report FS-12-06, pp. 37-42); Barrera-Lemarchand and colleagues 2026 (doi 10.1038/s41467-026-76365-y); Benoit and Dubra 2011 (doi 10.3982/ecta8583); Mellers and colleagues 2023 (doi 10.1177/17456916231185339); Karimi and Carvalho 2026 (doi 10.1287/deca.2025.0484); Stein and colleagues 2026 (doi 10.1073/pnas.2518472123); Manekin and Mitts 2021 (doi 10.1017/s0003055421000940); Abbs and Gleditsch 2021 (doi 10.17813/1086-671x-26-1-21); Anisin 2021 rejoinder (doi 10.1177/08969205211028279); the 2016 letter of the book's first author (Comparative Politics 48(4), 580-582).

## Note on the validator

`python3 tools/validate.py` reported 1 error before this file was written, in another part's results file (`work/redteam-r2-L3.md`, a wikilink to a slug that does not exist). This file uses no wikilinks, so it adds none.
