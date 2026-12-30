# Red-team round 2, part L10

Date: 2026-12-28. Auditor: skeptic. Round = 2. No repo file was edited.

## Counts

- Units: 20
- Pass: 15
- Minor: 4
- Fail: 1 (firm 0, JC 1)
- Fail rate: 5.0% (1 of 20)
- Could not audit: 0

Batch checks on all 20 units: `tools/wording_check.py --offline --notes` 0 body prose hits and 0 quote-rule hits; `--cross --paths` 2 hits, both common phrases (haroon line 40, kirk line 102), no copy; `tools/dependents.py --check -v` 0 stale and 0 without a citer; `tools/carryback.py --unit <slug> --min-score 3` run for every unit.

## Table

| # | unit | verdict | class | finding |
|---|---|---|---|---|
| 1 | library/frontier-2020s/ehret-2022-group-identities-tipping.md | pass | | Crossref, OpenAlex and PubMed 36138223 match; the open working-paper PDF (EconStor, CESifo WP 9737) holds every design figure; 67 citing works screened, no reply or replication. |
| 2 | library/frontier-2020s/fed-oig-2023-svb-material-loss-review.md | pass | | Report PDF opened; every cited page and figure holds; the ten absence searches re-run on the text give the counts the note states. |
| 3 | library/frontier-2020s/ferguson-2025-social-media-experiments.md | pass | | Crossref (with its correction link) and the OpenAlex abstract match; 27 studies and d = 0.088 confirmed on the World Happiness Report 2026 chapter page. |
| 4 | library/frontier-2020s/garz-2023-facebook-news-supply.md | minor | W44 | Thesis and map section say Facebook "said" or "announced" the change; the abstract only says the platform updated its feed algorithm. |
| 5 | library/frontier-2020s/godel-2021-crowdsourced-fact-checking.md | pass | | Full PDF at tsjournal.org opened; every number checked holds; 79 citing works, no comment or replication. |
| 6 | library/frontier-2020s/gonzalez-bailon-2021-bots-less-central.md | pass | | Crossref, OpenAlex and PMC7980437 match; no update on the record; 88 citing works screened. |
| 7 | library/frontier-2020s/graso-2026-behavioural-science-pandemic-response.md | pass | | Crossref and the PubMed abstract (PMID 42642645) match every finding; one citing work, not a reply. |
| 8 | library/frontier-2020s/grechanaya-2026-belarus-telegram-leaders.md | pass | | Crossref and OpenAlex match; findings match the abstract; the publisher page still returns a bot check, as the note says. |
| 9 | library/frontier-2020s/gric-2023-sentiment-meta-analysis.md | fail | W52 (JC) | Line 47 "No second meta-analysis was found" carries no search record and does not hold when tried: an earlier meta-analysis on the same relationship is on OpenAlex (W4382499130, 2021). |
| 10 | library/frontier-2020s/haidt-2026-social-media-harm.md | pass | | Chapter page and OpenAlex record match; the seven lines, the ratings and the disputes are on the page; the Chapter 4 page confirms the overlap figure. |
| 11 | library/frontier-2020s/haroon-2023-youtube-audit.md | pass | | PMC10723127 full text opened; every number checked holds; the "no note" lines hold by grep. |
| 12 | library/frontier-2020s/himmelstein-2021-forecasting-forecaster-accuracy.md | pass | | Cambridge PDF opened; samples, Table 2 and Table 8 correlations and the caption inconsistency are as the note says. |
| 13 | library/frontier-2020s/horta-ribeiro-2023-parler-deplatforming.md | minor | thin related list | All figures hold in PMC10029837. The "Within the library" bullet (line 59) names only mccabe-2024; two held deplatforming notes that link here are not named. |
| 14 | library/frontier-2020s/house-oversight-2021-astroworld-letter.md | minor | W50-thin | Committee page confirms every date, time and count. The held vilanova-2025 note (line 75) records a higher injury figure against this note; this note does not mention it. |
| 15 | library/frontier-2020s/jaidka-2026-elite-effect.md | pass | | Crossref, OpenAlex and the Research Square PDF match every main-text figure; no journal version found today. |
| 16 | library/frontier-2020s/jin-2026-learning-digital-crowd.md | pass | | Crossref abstract and OpenAlex match; the Dim comparison (8% against 20%) agrees with the held dim-2025 note, line 34. |
| 17 | library/frontier-2020s/kalda-2021-smartphone-investing.md | pass | | OpenAlex abstract matches every finding; Crossref and OpenAlex title searches today return only the NBER paper and the two SSRN copies, so the "no journal version" line holds. |
| 18 | library/frontier-2020s/kalla-2020-exclusionary-attitudes.md | pass | | Crossref and OpenAlex abstracts match every figure (230, 6,869, 7, d = 0.08, 0.08, 0.04, four months); no update on the record. |
| 19 | library/frontier-2020s/katsagounos-2021-superforecasting-reality-check.md | minor | W50-thin | Every figure holds in PMC7333631. The Replication section does not name the second outside training test now held, benjamin-2023-hybrid-forecasting (d = 0.56), which the card cites beside this note. |
| 20 | library/frontier-2020s/kirk-2025-relationship-seeking-ai.md | pass | | arXiv record, v2 PDF and v1 PDF opened; every figure and version difference checked holds; 59 citing works screened, no journal version. |

## Blocks: failed and minor units

### 9. gric-2023-sentiment-meta-analysis: fail, W52, JC

- Line: `library/frontier-2020s/gric-2023-sentiment-meta-analysis.md` line 47: "The authors describe it as the first meta-analysis on the topic. No second meta-analysis was found in the search for this note."
- The absence line names no search. Tried today by an OpenAlex title search, it does not hold. Record opened: https://api.openalex.org/works/W4382499130. Mohammadzadeh, Heirany and Taftiyan (2021), "Meta-Analysis of the Relationship between Investor Sentiment and Stock Returns", Journal of Securities Exchange, DOI 10.22034/jse.2020.11249.1460. The abstract says 72 of 134 studies qualified and reports a significant relationship. Abstract only; no library note holds it.
- Why JC and not firm: the line is hedged to its own search, and the item is outside the library. The rest of the note holds: record (International Review of Financial Analysis 89, 102773), 1,311 estimates from 30 studies, and the authors' own "first" wording all match the abstract.
- Twin to check by the owner: `ledger/claims/investor-sentiment-predicts-returns.md` line 54, "The only meta-analysis covers a different measure and a different outcome."
- Exact correction: replace the second sentence of line 47 with: "An earlier meta-analysis exists outside the library: Mohammadzadeh, Heirany and Taftiyan (2021), Journal of Securities Exchange, DOI 10.22034/jse.2020.11249.1460, 72 of 134 studies, significant relationship (abstract read on OpenAlex, W4382499130, 2026-12-28; no note). So the authors' 'first' is their own claim. (searched: OpenAlex title search for meta-analysis, investor sentiment, stock returns, 2026-12-28.)" In the claim, change "The only meta-analysis" to "The only meta-analysis held in the library".
- Lead, not a fail (W46): the open Czech National Bank working paper 10/2021 version (cnb.cz PDF, opened) prints the pooled effect size and the positive bias in two subsamples. The note says the size was not read.

### 4. garz-2023-facebook-news-supply: minor, W44

- Thesis: "When Facebook said its feed would favour quality news"; map section: "announced ranking rules". The abstract (Crossref and OpenAlex, DOI 10.1016/j.infoecopol.2023.101020) says the platform updated its news feed algorithm to raise exposure to quality publisher content. "Said" and "announced" are on no opened page. The findings themselves (about 30%, links, half a standard deviation) match.
- Exact correction: "When Facebook updated its feed to raise exposure to quality publisher content, German publishers supplied more of it" and "publishers respond to ranking changes".
- Also thin: the held sibling `reuning-2022-facebook-algorithm-republicans` links to this note and is not linked back.

### 13. horta-ribeiro-2023-parler-deplatforming: minor, thin related list

- Line 59 lists held related work and names only `mccabe-2024-deplatforming-january-6`. Two held deplatforming notes link to this one and bear on displacement: `mitts-2022-anti-vaccine-removal` (line 96) and `thomas-2023-disrupting-hate-deplatforming` (line 95).
- Exact correction: add to line 59: "Also held: [[mitts-2022-anti-vaccine-removal]], which saw more anti-vaccine talk on Twitter after Facebook removed groups, and [[thomas-2023-disrupting-hate-deplatforming]], which studies removals on Facebook only and does not observe other platforms."

### 14. house-oversight-2021-astroworld-letter: minor, W50-thin

- The note gives the letter's count, "hundreds injured" (confirmed on the committee page). `library/frontier-2020s/vilanova-2025-astroworld-blame.md` line 75 records that its abstract says thousands and names this note. This note's Replication section does not carry the range.
- Exact correction: add to "Replication and critique": "The injury count differs across held sources: hundreds here and in [[texas-task-force-2022-concert-safety]], thousands in the abstract of [[vilanova-2025-astroworld-blame]]. State the range."

### 19. katsagounos-2021-superforecasting-reality-check: minor, W50-thin

- The note's map section says the existence of consistent forecasters has an outside confirmation and that "Trainability does not". The library now holds a second outside test of training: `benjamin-2023-hybrid-forecasting` line 58 (random assignment, one session of about 30 minutes, d = 0.56; one shared author with the first project, same funder, no group sizes). The card `forecasting-and-calibration` line 127 cites it beside this note. This note does not name it. The held `chang-2016-forecasting-training` note (line 69) links here and is not linked back.
- All of this note's own figures hold in the full text (PMC7333631): 314, 195, 86 and 109 against 89, 14 questions (6 and 8), 2 in the top 2% band, 8, 16 and 38, 1 superforecaster per arm, 9 against 7, 24 against 14, not significant on four metrics, stochastic dominance, "inconclusive".
- Exact correction: add to "Replication and critique": "A second outside test of training is held: [[benjamin-2023-hybrid-forecasting]] reports d = 0.56 for one session of about 30 minutes, in one paragraph with no group sizes, from a team that shares one author and the funder with the first project. The first project's own training study is [[chang-2016-forecasting-training]]." Reword the map line to "This study does not confirm trainability".

## Not re-opened

- ehret-2022: nothing material.
- fed-oig-2023: Federal Reserve review PDF pages and Kelly and Rose PDF pages behind the comparison lines (the held notes agree); report pp. 49-50 not read by eye.
- ferguson-2025: the erratum text (10.1037/ppm0000586) and article p. 205 on the publisher's page.
- garz-2023: full text (ScienceDirect not tried; the note records a 403).
- graso-2026: publisher page (503 holding page), so the article type and figure captions.
- grechanaya-2026: publisher page (403 bot check); the abstract was read on Crossref and OpenAlex.
- haidt-2026: Crossref holds no record for the DOI, as the note says.
- haroon-2023: Crossref record (429 twice; OpenAlex and PMC used); SI Appendix and OSF files.
- horta-ribeiro-2023: correction text at PMC10195033 (timeout); supplement.
- house-oversight-2021: the letter PDF itself; "No final committee report was found" could not be tested.
- jaidka-2026: supplement figures (644, Table E5, attrition 48.1, 48.4, 49.8, K31, -1.32 SD); OSF registration (API returned no record).
- jin-2026: SSRN full text (the note records a 403).
- kalda-2021: full working paper; only the abstract was read.
- kalla-2020: full text; the abstract holds every figure in the note.
- kirk-2025: OSF registration dates (3 April 2025, 20 June 2025; OSF API returned an error body); the 6 August 2026 registration 7rfzy; the author's home page.

## Outside finds (W40, not fails)

- Mohammadzadeh, Heirany, Taftiyan (2021), earlier meta-analysis of investor sentiment and stock returns, DOI 10.22034/jse.2020.11249.1460 (abstract read on OpenAlex). Bears on gric-2023 and the claim investor-sentiment-predicts-returns.
- Veber Lopes et al. (2026), medRxiv meta-analysis of social media experiments, DOI 10.64898/2026.06.01.26354614 (OpenAlex W7163216603). Bears on ferguson-2025. Ferguson (2026), Current Psychology, DOI 10.1007/s12144-026-09205-3 (title only).
- Simonov, Mikhailov, Enikolopov (2026), "Platform Power in News Aggregation", DOI 10.2139/ssrn.7166280 (title only). Bears on garz-2023.
- Brock-Petroshius and Gilens (2025), Journal of Social Issues, DOI 10.1111/josi.70012: preregistered deep-canvassing field experiment by another team; effects at 1 week, limited after a counter-message and at 6 months (abstract read on OpenAlex). Bears on kalla-2020. Also Kalla and Broockman, "Which Narrative Strategies Durably Reduce Prejudice?", American Journal of Political Science, and Costello, Pennycook, Willer (2025), OSF preprint 10.31219/osf.io/q7e6u_v4 (titles only).
- Freibauer, Grawert, Rieger (2024), European Journal of Finance, DOI 10.1080/1351847x.2024.2401604: survey of German neobroker users; risk tolerance rises over time (abstract read on OpenAlex). Bears on kalda-2021.
- Hosseinmardi 2024, Ibrahim 2023, Brown 2026 (bear on haroon-2023) and Mekacher 2023, Horta Ribeiro and Jhaver 2025, Buntain and Snegovaya 2025 (bear on the Parler note): abstracts opened; the notes already name them as outside items with no note.
- Observation, not a find: kirk-2025 and the held four-week trial fang-2025-chatbot-psychosocial-rct do not link to each other; the card companion-bots cites both.

## Second look

Second skeptic, 2026-12-28. This skeptic did not audit part L10. No repo file was edited; scratch files are in its own scratch folder (`L10-second/`). Five units.

| unit | auditor | ruling | firmness | reason in one line |
|---|---|---|---|---|
| `library/frontier-2020s/garz-2023-facebook-news-supply.md` | minor, W44 | confirmed-minor | na | "Said" and "announced" are on no opened page; the abstract has an update of the feed algorithm. Findings match. The auditor's rewrite overreaches a little and is replaced. |
| `library/frontier-2020s/gric-2023-sentiment-meta-analysis.md` | fail, W52, JC | confirmed-fail | JC | The absence line names no search and fails on the plainest one: the earlier meta-analysis is the first hit. The auditor's correction names a journal title and a DOI route that I could not confirm; corrected below. |
| `library/frontier-2020s/horta-ribeiro-2023-parler-deplatforming.md` | minor, thin related list | confirmed-minor | na | Both held notes link here and are not named. Neither is a reply, critique or replication, and neither points against any sentence of this note. |
| `library/frontier-2020s/house-oversight-2021-astroworld-letter.md` | minor, W50-thin | confirmed-minor | na | The note reports its own source's count, attributed, and the page holds it. The range lives in the Vilanova note and the case. The auditor's correction credits "hundreds" to a note whose body does not carry it; corrected below. |
| `library/frontier-2020s/katsagounos-2021-superforecasting-reality-check.md` | minor, W50-thin | upgraded-to-fail | JC | Line 121 says trainability has no outside confirmation. The library holds a positive outside test of training that the card and the claim both cite, and the note's own named search cannot reach it. |

Effect on the part's counts if these rulings stand: pass 15, minor 3, fail 2 (firm 0, JC 2), fail rate 10.0% (2 of 20).

### 4. garz-2023-facebook-news-supply: confirmed-minor (W44)

Opened today: the note, lines 33 and 52; OpenAlex `https://api.openalex.org/works/doi:10.1016/j.infoecopol.2023.101020` (W4317677668, abstract, not retracted); Crossref `https://api.crossref.org/works/10.1016/j.infoecopol.2023.101020` (record, no abstract, no update-to); `frontier/frontier-feeds-and-polarization.md` line 241, `frontier/review.md` line 697 and `reuning-2022-facebook-algorithm-republicans` line 53.

- The abstract says the platform updated its feed algorithm, in December 2013 and August 2014, to raise exposure to quality publisher content. It does not say Facebook said or announced anything. The note states its findings are from the abstract only, so line 33 ("said its feed would favour") and line 52 ("announced ranking rules") have no opened page behind them. The defect is real.
- It stays minor. No opened page contradicts the words. The first Thesis sentence and the Method state the event correctly as a ranking change. The three findings (about 30%, Die Linke, half a standard deviation) match the abstract. The three files that restate the study all say "updates" or "ranking change", so the slip has not travelled. This is the same treatment rounds 1 and 2 gave every W44 detail word that no page contradicts.
- The auditor's rewrite, "German publishers supplied more of it", says publishers supplied more quality content. The abstract measures posts about substantive political issues. Use this instead.

Correction. Line 33, second sentence: "When Facebook changed its feed ranking to raise exposure to quality publisher content, German newspapers posted more substantive political stories there, and their political coverage on the platform became more balanced." Line 52: replace "publishers respond to announced ranking rules by changing what they post" with "publishers respond to a ranking change by changing what they post". Optional, thin: name [[reuning-2022-facebook-algorithm-republicans]] in "Replication and critique" as the other held study of a Facebook ranking change (it measures engagement, not what was posted).

Not re-opened: the full text (the note records a 403 and a bot check; not tried again).

### 9. gric-2023-sentiment-meta-analysis: confirmed-fail, JC (W52)

Opened today: the note, lines 47 and 50; EconPapers, the note's `verified_via` page (abstract); OpenAlex `https://api.openalex.org/works/doi:10.1016/j.irfa.2023.102773` (W4382794405, no abstract, not retracted); OpenAlex `https://api.openalex.org/works/W4382499130`; DOAJ `https://doaj.org/api/articles/236241880a134ac5847a01c95a13f489`; Crossref `https://api.crossref.org/works/10.22034/jse.2020.11249.1460` (404); the OpenAlex search `https://api.openalex.org/works?search=meta-analysis investor sentiment stock returns`; `ledger/claims/investor-sentiment-predicts-returns.md` line 54.

- The Gric abstract claims a first for the whole relationship between sentiment and stock returns, not only for survey measures, and gives 1311 estimates from 30 studies. The note's record and figures hold.
- The search I ran returns W4382499130 as its first hit. Mohammadzadeh, Heirany and Taftiyan, dated 2021-11-01, volume 14, issue 55, pages 65 to 86: a meta-analysis of investor sentiment and stock returns. The abstract (same text on OpenAlex and DOAJ) says 72 of 134 studies qualified, that the pool includes master's and doctoral theses, that the studies are heterogeneous, and that the relationship is significant. It gives no direction, no effect size and no sentiment measure. So line 47's second sentence does not hold when tried, and it names no search. Under the brief, an absence line that is false today is a fail.
- JC, as the auditor has it. The line reports the result of the note's own search, so it is false only on the strict reading; the item has no note; nothing in it contradicts a finding of this note; line 50 ("the only pooled estimate in the library") stays true.
- Two points of the auditor's correction I could not confirm. "Journal of Securities Exchange": OpenAlex and DOAJ give the journal title in Persian only, with the publisher as "Securities Exchange", Iran, ISSN 2228-5431, article language Persian. And Crossref holds no record for the DOI (404 today), so the DOI must not be given a Crossref route. The correction should also say that the abstract gives no direction.

Correction. Replace the second sentence of line 47 with: "That claim does not hold on a plain search. An earlier meta-analysis has no note here: Mohammadzadeh, Heirany and Taftiyan (2021), a Persian-language quarterly published by Securities Exchange, Iran (ISSN 2228-5431), 14(55), 65-86, DOI 10.22034/jse.2020.11249.1460. Its English abstract says 72 of 134 studies qualified, theses included, and reports a significant relationship; it gives no direction, no effect size and no sentiment measure (abstract read at OpenAlex W4382499130 and DOAJ, 2026-12-28; Crossref holds no record for the DOI; full text not opened). (searched: OpenAlex, 'meta-analysis investor sentiment stock returns', first 25 of the results, 2026-12-28; no third meta-analysis among them.)" Twin: in `ledger/claims/investor-sentiment-predicts-returns.md` line 54, "The only meta-analysis" becomes "The only meta-analysis held in the library". The auditor's lead on the Czech National Bank working paper stands as a lead; I did not open it.

### 13. horta-ribeiro-2023-parler-deplatforming: confirmed-minor (thin related list)

Opened today: the note, lines 55 to 60 and the dependents line; `mitts-2022-anti-vaccine-removal` (Thesis, Key findings, line 96); `thomas-2023-disrupting-hate-deplatforming` (Thesis, Key findings, line 95); `mccabe-2024-deplatforming-january-6` line 79; library grep for the three DOIs the note calls outside items (no other note holds them, so "none has a source note yet" stands).

- Both held notes are `verified: true`, link to this note, and are not named in its body. Confirmed.
- Not a fail. Mitts is a different event and outcome, and its own note says it is not a replication of this paper. Thomas does not observe other platforms. Neither is a correction, reply, critique or failed replication, so W50 does not apply. Neither points against a sentence of this note: Mitts agrees with displacement, Thomas agrees with the on-platform fall that the note already takes from the McCabe note. The bullet at line 59 does not say "only". A reader is not misled on any reading, so the JC test is not met either.
- The auditor's correction is accurate to both notes. Use it with the direction of Thomas added.

Correction. Add to the bullet at line 59: "Also held: [[mitts-2022-anti-vaccine-removal]], in which accounts tied to anti-vaccine groups that Facebook removed posted more anti-vaccine terms on Twitter afterwards (another event and outcome, abstract only), and [[thomas-2023-disrupting-hate-deplatforming]], in which removing the core of hate organisations on Facebook cut the hate their audience saw and posted there; that study does not observe other platforms."

### 14. house-oversight-2021-astroworld-letter: confirmed-minor (W50-thin)

Opened today: the note; the committee page (the note's `verified_via`, HTTP 200); `vilanova-2025-astroworld-blame` lines 68 and 75; OpenAlex `https://api.openalex.org/works/doi:10.1080/15295036.2025.2533469` (abstract); `texas-task-force-2022-concert-safety` (body); the task force PDF at its `doi_or_url` (9 pages, p. 4); `cases/physical/astroworld-2021.md` line 58.

- The committee page holds every item in Key findings: ten killed and hundreds more injured, 50,000 concertgoers, on stage around 9:00 p.m., first injury reports about twenty minutes later, the police log at 9:38 p.m., the stop at about 10:10 p.m., 7 and 12 January 2022, and the word stampede.
- The Vilanova abstract does say thousands were injured. The note does not carry the range. Confirmed.
- Not a fail. The count is attributed to the release and is what the release says. The Vilanova paper is a study of news coverage, not a correction or critique of this letter. The other official source agrees with "hundreds". The case states the range and calls it unresolved, which is where the Vilanova note sends it.
- One error in the auditor's correction: it credits "hundreds" to the task force note. That note's body gives ten deaths and no injury count (grep: no hit). The figure is in the report itself, p. 4: hundreds sent to hospital with critical injuries. That is a narrower count than "injured".

Correction. Add to "Replication and critique": "Injury counts differ across held sources. This release gives hundreds injured. The task force report gives hundreds sent to hospital with critical injuries ([[texas-task-force-2022-concert-safety]], p. 4 of the report; that note's Key findings do not carry the figure). The abstract of [[vilanova-2025-astroworld-blame]] gives thousands injured. The range is not resolved." Request to the librarian, not part of this unit: add the p. 4 injury count to the task force note.

Not re-opened: the letter PDF itself; "No final committee report was found" was not tested.

### 19. katsagounos-2021-superforecasting-reality-check: upgraded-to-fail, JC (W48 with W52)

Opened today: the note, lines 101, 102, 118 and 121; full text PMC7333631 through NCBI efetch (HTTP 200, 120,192 bytes); `benjamin-2023-hybrid-forecasting` (whole body; line 58); arXiv 2412.10981 v1 PDF, sections 3.6 and 5.5; the card `forecasting-and-calibration` lines 126 and 127; `ledger/claims/forecasting-skill-is-real-and-trainable.md` lines 6, 79, 80 and 90; `chang-2016-forecasting-training` line 69; `himmelstein-2021-forecasting-forecaster-accuracy` line 42; library greps.

The auditor's facts are right. The class is not.

- This note's own figures hold in the full text: 9 against 7 and 24 against 14, not significant on all four metrics; Fig. 3 caption 86 and 109; the Fig. 4 medians; stochastic dominance for the trained group; "inconclusive" in section 5; 314 and 9 months in the abstract.
- Line 121 reads: the existence of consistent forecasters "now has an outside confirmation. Trainability does not". That is an absence line.
- The library holds a positive test of training from outside the first project. The Benjamin note, line 58, and the arXiv text, section 5.5: random assignment to one session of about 30 minutes or to a reading control; trained forecasters did better afterwards, d = 0.56. The card (line 127) and the claim (line 90) both call it a test from outside the first project that favours training, and the card opens the pair with "Two tests of training from outside the first project are held". Both were carried back on 2026-12-26 and 2026-12-27. This note was not: its frontmatter line 101 records that the second outside test was added, but that is the Himmelstein study, which the note itself says does not bear on training.
- The note's search cannot find it. Line 118 counts "one of two outside tests" on a library grep for "superforecast" (12 notes; line 102 adds "only these two are outside tests"). The Benjamin note does not hold that word (grep: 0 hits). A grep for notes holding both "forecast" and "train" returns 25; the tests of training among them are the two papers of the first project, the reanalysis, this note and the Benjamin note. So the absence is wider than its search.
- By the note's own standard the Benjamin study is "outside": line 118 counts Himmelstein as an outside test with a shared author and the same funder, which are the ties the Benjamin study has.

Why a fail. The addendum, item 5: a held item that bears on the unit and whose omission misleads only on a strict reading is a `JC` fail. A reader of this note alone learns that no outside evidence favours training. The library's card and claim say one held study does. This is the round 1 class, a file behind the library.

Why not firm. Read with its colon clause, line 121 is about what this study adds, and for this study it is true. And the Benjamin result is one paragraph with no group sizes; the card says the two tests together do not settle the question, so "confirmation" is arguable.

Correction (replaces the auditor's; his names only the Chang paper as the first project's training study, and leaves line 118's count unreconciled).

1. Line 118, after the sentence that ends "or studies of other questions).", insert: "For training a second outside test is held, and the grep above does not reach it, because its note does not use that word. [[benjamin-2023-hybrid-forecasting]] reports in one paragraph (arXiv version, section 5.5) that forecasters assigned at random to one training session of about 30 minutes were more accurate afterwards than a reading control, d = 0.56. The passage gives no group sizes and no test statistic for that contrast. It comes from the tournament the Himmelstein study uses, and one of its authors also wrote [[mellers-2014-forecasting-tournament]], so the same limits on independence apply. The first project's own training studies are [[mellers-2014-forecasting-tournament]] and [[chang-2016-forecasting-training]]. (searched: library grep for notes holding both forecast and train, 2026-12-28, 25 notes.)"
2. Line 121, replace "Trainability does not: extra training produced" with "This study adds none for trainability: extra training produced", and add at the end: "The one held outside result that favours training is [[benjamin-2023-hybrid-forecasting]]; the card [[forecasting-and-calibration]] reads the two tests together as not settling the question."

Regenerate the dependents lines afterwards: the Benjamin and Mellers 2014 notes gain a citer.
