# Red-team round 1, part L4: results

Date: 2026-12-26. Auditor: skeptic. Units: 30 library source notes (`work/redteam-r1-parts.md`, heading L4).

**Counts: units 30, pass 13, minor 13, fail 4, fail rate 13.3% (4 of 30).**

- Fails by class: W50 later item missed, 2 (one of them also W49 twin drift); W53 full text contradicts the note, 1; W25 shared authors stated as independent, 1.
- Minors: 4 on content (W44 or wording), 9 on the "Cards that depend on it" line only (W42).
- All 30 notes were audited. No note is unaudited.

## How the audit was run

- Record: OpenAlex and Crossref fetched by DOI for the 25 DOI notes; the Pew, Slate, Saudi ministry (2 pages), Meta newsroom and Internet Archive pages fetched for the 5 URL notes; Open Library fetched for McDougall.
- Text: every sentence under Thesis, Method and Key findings compared with the abstract or page fetched today. Open full texts were opened for Novelli (PLOS XML), Ruck (First Monday galley), McDougall (Archive text), the CFTC-SEC report (pp. 2 to 3) and Slovic (OpenAlex open copy).
- Later items: Crossref `update-to` and `relation`, OpenAlex `is_retracted`, Europe PMC `commentCorrectionList`, an OpenAlex search of citing works for reply, comment, replication, erratum and critique titles, and a grep of the library for every note that names the unit.
- Wording: `python3 tools/wording_check.py --offline --notes <30 slugs>`: 0 prose hits, 0 quote-rule hits. `--cross --paths <30 files>`: 0 prose hits, 0 long quotes.
- "Cards that depend on it" (check 6): grep of each slug across `map`, `cases`, `ledger/claims`, `frontier`, `mind`, `synthesis`, `applications`, `exams`, `methods`. Rule used: `minor` when the line is stale or when no file it names cites the note; no downgrade when at least one named card, case or claim does cite it. The full list is in the last table so a stricter rule can be applied.

## Table

| # | unit | verdict | class | finding |
|---|---|---|---|---|
| 1 | `library/bench/mcadam-1989-biographical-consequences.md` | minor | W42 | Content matches the abstract. Dependents line names three cards; only the Freedom Summer case cites the note. |
| 2 | `library/bench/mcdougall-1920-group-mind.md` | pass | | Quote, paradox, panic passage and the five conditions found in the Archive text. |
| 3 | `library/bench/mclean-2016-academic-research-predictability.md` | pass | | 97, 26%, 58%, 32% and the Hou figures match the abstracts. One outside find. |
| 4 | `library/bench/mcphail-1994-dark-side-purpose.md` | minor | wording, W44 | A quoted phrase is not the source's wording; one critique is credited to a chapter the library has not read. |
| 5 | `library/bench/menkveld-2019-flash-crash-fragmented.md` | pass | | Matches the abstract; the CFTC-SEC sentence confirmed on p. 3 of the report. |
| 6 | `library/bench/mercier-2020-not-born-yesterday.md` | minor | W44, W42 | Three Key findings details are not in the publisher description that was opened; dependents line names no file that cites it. |
| 7 | `library/bench/molleman-2014-learning-strategy-differences.md` | pass | | Matches the Europe PMC abstract. |
| 8 | `library/bench/muchnik-2013-social-influence-bias.md` | **fail** | W50 | Omits glenski-2017-rating-effects-reddit, a later randomized test held in the library that did not reproduce the comment result and found down-votes stuck. |
| 9 | `library/bench/navajas-2018-debates.md` | pass | | 5,180, groups of five and "four" match the arXiv abstract. |
| 10 | `library/bench/newson-2018-football-warriors.md` | minor | W42 | Content matches the Semantic Scholar abstract (N = 465). Dependents line names no file that cites it. |
| 11 | `library/bench/novelli-2013-crowdedness-identification.md` | **fail** | W53, W44 | "Two field surveys ... 48 people at a crowded outdoor music event" is wrong: Study 1 was an online questionnaire in March 2011 about an event on 13 July 2002. |
| 12 | `library/bench/pew-2012-viral-kony-video.md` | pass | | Every figure found on the report and methodology pages. Dependents line is exact. |
| 13 | `library/bench/pooley-2013-panic-myth.md` | minor | W42 | Every figure found on the Slate page. Dependents line names cards; a case, a claim and the synthesis cite it. |
| 14 | `library/bench/pressgrove-2017-what-is-contagious.md` | minor | W42 | Content matches the abstract. "None yet" is stale: the Ice Bucket case cites it. |
| 15 | `library/bench/reicher-2001-crowd-dynamics.md` | minor | W42 | Record and headings match. None of the three named cards cites it; the Canetti card does. |
| 16 | `library/bench/romero-2011-hashtag-diffusion.md` | pass | | Matches the abstract. |
| 17 | `library/bench/rubin-1998-self-esteem-hypothesis.md` | pass | | Matches the abstract. |
| 18 | `library/bench/ruck-2019-ira-twitter-polls.md` | pass | | Abstract and full text agree with the note; the Dutta passage agrees with the Dutta note. |
| 19 | `library/bench/salamati-2016-mina-stampede-intervention.md` | minor | W42 | Content matches the abstract; volume 5(2) confirmed on Europe PMC. Only the Mina case cites it. |
| 20 | `library/bench/salganik-2009-web-experiments-cultural-markets.md` | pass | | 2,930 and 48 match the abstract. |
| 21 | `library/bench/saudi-moh-2015-mina-statements.md` | minor | W42 | Both ministry pages match. Only the Mina case cites it. |
| 22 | `library/bench/schroepfer-2014-research-at-facebook.md` | minor | W42 | Page matches. Only the Facebook case cites it. |
| 23 | `library/bench/shanks-2013-priming-intelligent-behavior.md` | **fail** | W25 | Says Shanks 2013 and the 2018 registered report are "independent teams". Shanks and Newell are authors of the registered report. |
| 24 | `library/bench/sigelman-1986-birg-replication.md` | **fail** | W50, W49 | Omits Boen 2002, a later political sign study with the opposite result that the cialdini-1976 note already records; "not shown in political yard signs" is no longer true. |
| 25 | `library/bench/slovic-1987-perception-of-risk.md` | minor | W50 (weak), W31 | Limits are given "from general knowledge" although the library holds sjoberg-2006, which names this note; an open copy supports the dread factor. |
| 26 | `library/bench/sohn-2017-ice-bucket-delivers.md` | minor | W42 | Every figure found in the publisher PDF text (cached copy). "None yet" is stale. |
| 27 | `library/bench/stambaugh-2012-short-of-it.md` | pass | | Matches the NBER abstract; 200 million, 11 and 43 match; Novy-Marx abstract confirmed. |
| 28 | `library/bench/stott-1998-how-conflict-escalates.md` | minor | W44 | Thesis clause "and not by a crowd mind" is not in the abstract, the only text read. |
| 29 | `library/bench/tajfel-1971-social-categorization.md` | pass | | Matches the abstract. One outside find. |
| 30 | `library/bench/temin-2004-riding-south-sea-bubble.md` | pass | | Matches the abstract; the Shea sentence matches its abstract. |

## Failed units

### 8. muchnik-2013-social-influence-bias: fail (W50)

- Evidence. `library/bench/glenski-2017-rating-effects-reddit.md` (lines 36 to 46) holds a later randomized study that "reuses the random-vote idea of [[muchnik-2013-social-influence-bias]]". Its abstract, re-opened today at `https://api.openalex.org/works/doi:10.1145/2963104`, reports positive herding for posts (final rating up 11.02% on average), none for positive treatments on comments, and, in its words "contrary to the results of related work", negative herding for down-votes (posts down 5.15%, comments down 37.4%). OpenAlex lists it among the works citing Muchnik (filter `cites:W2063248556,doi:10.1145/2963104`, count 1).
- Defect. The Muchnik note's Replication and critique names four later studies (van de Rijt 2014 and 2019, Godinho de Matos, Lederrey) and omits this one. Comments are the item type Muchnik treated, so this is a partial failed replication held in the library.
- Exact correction. Add to Replication and critique: "A later randomized test on Reddit by another team, [[glenski-2017-rating-effects-reddit]], found the positive effect for posts (final rating up 11.02% on average) but not for comments, the item type treated here. It also found that down-votes stuck: final ratings fell 5.15% for posts and 37.4% for comments. The upward-only asymmetry found here did not carry over to that platform." In "What it changes in the map", change "herding is stronger upward than downward on rating systems" to "on this site herding was stronger upward than downward; a Reddit test found down-votes stuck".
- Twins that restate the asymmetry without Glenski: `map/2-social-influence/persuasion/social-proof.md` lines 48 and 59; `map/4-collective-dynamics/diffusion/cumulative-advantage.md` lines 51 and 58; `ledger/claims/social-influence-makes-hits-unpredictable.md` line 58. `map/4-collective-dynamics/feedback/feedback-loops.md` lines 43 to 44 already carries both.

### 11. novelli-2013-crowdedness-identification: fail (W53, W44)

- Evidence. PLOS full text, `https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0078983&type=manuscript`, Study 1, Method: the questionnaire "was hosted online via the Bristol Online Survey website in March 2011"; 48 people completed it "for a fee of £5 each"; the event was a free Fatboy Slim event in Brighton on 13 July 2002. The Study 1 discussion names as the first key limitation that the data were collected some time after the event and memories may have faded. Study 2 was a cross-sectional survey at a UNISON march and rally for the NHS in central London on 3 November 2007, with data collected at the assembly point and at the rally.
- Defect. The note's Method says "Two field surveys. One sampled 48 people at a crowded outdoor music event." Study 1 was not a field survey and was not taken at the event. It was a paid online questionnaire answered more than eight years later. The note's limits list (small, self-report, self-selected, cross-sectional) leaves out the recall gap, which the authors themselves put first. The note says only the abstract was read; the article is open access.
- Exact correction. Method: "Two surveys. Study 1: an online questionnaire in March 2011, completed by 48 people who had attended a free Fatboy Slim beach event in Brighton on 13 July 2002. They answered from memory more than eight years later and were paid 5 pounds each. Study 2: a cross-sectional survey of 112 people at a trade-union march and rally for the NHS in central London on 3 November 2007, with data collected at the assembly point and at the rally. Full text read on PLOS." Replication and critique: add "Study 1 relies on recall after more than eight years; the authors name this as its first limitation." Record the full-text URL.
- Second point, minor. Drury, Novelli and Stott 2015 (`library/bench/drury-2015-averting-disaster-music-event.md`) reports a questionnaire survey with N = 48 at an outdoor music event by three of the same four authors (abstract at `https://api.openalex.org/works/doi:10.1002/ejsp.2108`). This note carries `independence_group: reicher-crowd-identity`; that note and `alnabulsi-2014-hajj-density-safety` carry `sussex-social-identity-crowds`; no `shares_authors_with` joins them. Add `shares_authors_with: [drury-2015-averting-disaster-music-event, alnabulsi-2014-hajj-density-safety]`, and have the librarian check whether the two N = 48 samples are one data set. I did not confirm that on an opened page.
- Twin: `map/1-foundations-history/mass-society-propaganda/canetti-crowd-types.md` line 63 ("two field surveys, 48 people at an outdoor music event").

### 23. shanks-2013-priming-intelligent-behavior: fail (W25)

- Evidence. Crossref record `https://api.crossref.org/works/10.1177/1745691618755704` (Registered Replication Report: Dijksterhuis and van Knippenberg 1998) lists 124 authors, among them "David R. Shanks" and "Ben R. Newell", the first two authors of this note's paper.
- Defect. Replication and critique says of the registered report: "so the two notes are independent teams on one target". They share two authors. Neither note has an `independence_group` or a `shares_authors_with` entry, so a count of independent units treats them as two.
- Exact correction. Replace the sentence with: "That report replicates the same original finding by Dijksterhuis and van Knippenberg (1998). Its 124 authors include Shanks and Newell (Crossref record for doi 10.1177/1745691618755704), so the two notes share authors and count as one independent unit." Add `shares_authors_with: [odonnell-2018-professor-priming-rrr]` to the frontmatter.
- Second point, minor (W42). "Planned ledger claim on behavioural priming" is stale: `ledger/claims/behavioural-priming.md` exists and cites the note.
- Twins: `ledger/claims/behavioural-priming.md` line 17 ("failed when independent teams reran them") and line 19 ("These teams share no first author"): the independent-unit count there should treat Shanks 2013 and the registered report as one unit. `library/bench/odonnell-2018-professor-priming-rrr.md` line 41 calls Shanks 2013 "the earlier single-lab failure" and does not record the shared authors.

### 24. sigelman-1986-birg-replication: fail (W50, W49)

- Evidence. `library/bench/cialdini-1976-basking-reflected-glory.md`, Replication and critique, already records "A second political test went the other way": Boen and colleagues 2002, doi 10.1207/s15324834basp2403_3. Abstract re-opened today at `https://api.openalex.org/works/doi:10.1207/s15324834basp2403_3`: observers logged houses with at least one party poster (N = 482) or one removable lawn sign (N = 180) two days before the Flemish elections and checked them the day after; the better the party's result, the more houses still showed the poster or sign. OpenAlex lists Boen 2002 among the 24 works citing Sigelman (filter `cites:W2330266834`).
- Defect. The Sigelman note does not mention it. Its "What it changes in the map" says display after a win is "not shown in political yard signs" and that generalization is "untested". Both lines are false against a study the library records in the sibling note.
- Exact correction. Add to Replication and critique: "A later political test went the other way. Boen and colleagues (2002, Basic and Applied Social Psychology 24(3), 205-214, doi 10.1207/s15324834basp2403_3; abstract opened on OpenAlex; it cites this paper) tracked houses in Flanders with party posters (N = 482) or lawn signs (N = 180) and found that displays stayed up more often the better the party had done. It has no note here." Change "What it changes in the map" to: "Display of group ties after a win is documented in sport. In political signs the two field tests disagree: none here, present in Flanders in 2002. Treat generalization as contested, not as absent."
- Twins: `map/8-movements-physical-crowds/ritual-crowds/sport-crowds.md` line 56; `map/7-media-digital-crowds/online-collectives/fandoms.md` lines 41 and 53 ("It did not appear for political yard signs"). Boen 2002 needs a note before a card can cite it.

## Minor units

### 4. mcphail-1994-dark-side-purpose (wording, W44)

- The note puts "restrained rationality" in quote marks as Waddington's conclusion. The Waddington abstract (`https://api.openalex.org/works/doi:10.1111/j.1751-9020.2007.00079.x`) says "a guiding and restraining rationality". Correction: drop the quote marks, or quote the source's words.
- "Critics from the social identity tradition say an individual control loop cannot explain why purposes are shared across strangers or why targets are selective; see [[reicher-2001-crowd-dynamics]]." The reicher-2001 note says its full text was not read and that claims about what the chapter says "are not verified from an opened page". Correction: add "not verified on an opened page" to the sentence, or cut the link.

### 6. mercier-2020-not-born-yesterday (W44, W42)

- Pages opened: Crossref and OpenAlex records for doi 10.1515/9780691198842; the only text is the publisher description. Three Key findings details are not in it: "The default reaction to an unwelcome message is rejection"; the named cues "competence, shared interest and argument quality" (the description says only that the mechanisms use "a variety of cues"); "Repetition and volume are weak". The note's own Method says the records were what was opened. Correction: mark the three as "from the book, not on an opened page", or cut them to what the description states.
- The note does not link `mercier-2017-how-gullible`, whose note says the book expands the article and "the two count as one source", nor the counter-evidence that note lists (dellavigna-2007-fox-news, yanagizawa-drott-2014-propaganda-rwanda, adena-2015-radio-nazis) or `dechene-2010-truth-effect-meta`, which the sperber-2010 note cites against the repetition point. Correction: add one sentence with these links.
- Dependents line names six topics. The files that cite it are `bernays-engineering-consent`, `ellul-total-propaganda` and the claim `mass-persuasion-is-easy`. The `epistemic-vigilance` card does not cite it.
- Pfänder figures (303, 67, 194,438, 40, d = 1.12, d = 0.32) match the abstract. Both review DOIs resolve on Crossref.

### 25. slovic-1987-perception-of-risk (W50 weak, W31)

- Replication and critique gives the limits of the psychometric approach "from general knowledge" and "not verified". The library holds a verified critique that names this note: `library/bench/sjoberg-2006-meaning-of-affect.md` line 47 ("The dread factor in [[slovic-1987-perception-of-risk]] ... should not be read as pure emotion"). It targets the affect reading of risk perception, not this 1987 article directly, so I grade the omission minor, not fail. Correction: replace the unverified sentence with a link to sjoberg-2006 and to finucane-2000-affect-heuristic.
- The note says the dread factor "is not verified on an opened page", yet "What it changes in the map" says the article "supplies the variable, dread". OpenAlex's open copy for this DOI (`https://scholarsbank.uoregon.edu/bitstreams/0439bd1c-eca4-4e9e-95b7-3082de3bc55b/download`, a Decision Research typescript headed "Risk Perception") opened today and states that the most important factor is "Dread Risk" and that a hazard's score on it goes with higher perceived risk. It is a typescript, not the printed article; the librarian should read it and record what it supports.
- 12,496 citing works on OpenAlex today; "more than 12,000" holds.

### 28. stott-1998-how-conflict-escalates (W44)

- Thesis: "Football crowd violence is not explained by violent fans alone, and not by a crowd mind." The abstract (Crossref and OpenAlex, doi 10.1177/0038038598032002007) argues against the "hooligan" disposition account and says nothing about a crowd mind. The note says the full text was not read. Correction: cut "and not by a crowd mind", or label it as the note's reading.
- Consequence to check: `ledger/claims/the-group-mind.md` line 7 lists this note under `opposing`.

### W42-only minors (nine)

The content of each note passed. Only the "Cards that depend on it" line fails check 6. Correction for each: replace the line with the files that cite it.

| unit | line today | files that cite it |
|---|---|---|
| mcadam-1989-biographical-consequences | three card topics | `cases/movements/freedom-summer-1964.md` |
| newson-2018-football-warriors | three topics | `sport-crowds` card; claim `crowds-follow-shared-identity-and-norms` |
| pooley-2013-panic-myth | "Mass panic myth" and two more | case `war-of-the-worlds-1938`; claim `war-of-the-worlds-mass-panic`; `synthesis/unified-model.md` |
| pressgrove-2017-what-is-contagious | "None yet. Intended for ..." (stale) | case `ice-bucket-challenge-2014` |
| reicher-2001-crowd-dynamics | three topics | `canetti-crowd-types` card |
| salamati-2016-mina-stampede-intervention | three card topics | case `mina-hajj-crush-2015` |
| saudi-moh-2015-mina-statements | three card topics | case `mina-hajj-crush-2015` |
| schroepfer-2014-research-at-facebook | three topics | case `facebook-emotional-contagion-2014` |
| sohn-2017-ice-bucket-delivers | "None yet. Intended for ..." (stale) | case `ice-bucket-challenge-2014`; `synthesis/unified-model.md` |

## Not re-opened

- `https://www.nature.com/articles/550S113a` and its PDF returned HTTP 503 twice today. Not worked around. The Sohn figures were checked against the copy of the publisher PDF that `tools/wording_check.py` fetched earlier (cache file for `https://www.nature.com/articles/550S113a.pdf`, 2 pages): all figures in the note are there. Not in that text: "sponsored but editorially independent" supplement.
- Navajas: the publisher page named in `verified_via` was not opened (same host). The abstract was read at the arXiv API (1703.00045v3); Crossref and OpenAlex confirm the record.
- Jacobs 2020 (241 anomalies, 39 markets) in the McLean note: OpenAlex holds no abstract for doi 10.1016/j.jfineco.2019.06.004; not re-opened.
- Mehrvarz 2021 "at least 2,431 dead" in the Saudi note and the Mercier 2022 figures in the Navajas note: compared with their own library notes only, which agree.
- Kirilenko 2017 in the Menkveld note: compared with its library note only.
- Details that are not in the abstract opened and were not contradicted: Muchnik, "positive next rating" (abstract: "likelihood of positive ratings"); Tajfel, "anonymous" recipient; Molleman, "Laboratory" experiments; Stambaugh, "Baker-Wurgler" index (the NBER abstract says "investor sentiment").
- Reicher 2001 full text; McAdam 1989, Stott 1998, Rubin 1998, McPhail 1994, Sigelman 1986, Temin 2004 full texts (abstract only, as the notes say).
- The Pew topline PDF link on the methodology page.

## Outside finds (W40, no note; not fails)

- Jensen, Kelly and Pedersen 2023, "Is There a Replication Crisis in Finance?", Journal of Finance, doi 10.1111/jofi.13249. Cites McLean and Pontiff; bears on the Hou reading in the McLean note. Title seen in the OpenAlex citing list; abstract not read.
- Payne, Brown-Iannuzzi and Loersch 2016, "Replicable effects of primes on human behavior", doi 10.1037/xge0000201. Cites Shanks 2013; bears on the behavioural-priming claim. Title only.
- "Addressing replicability concerns via adversarial collaboration: Discovering hidden moderators of the minimal intergroup discrimination effect", 2018, doi 10.1016/j.jesp.2018.05.001. Cites Tajfel 1971. Title only.
- Boen and colleagues 2002, doi 10.1207/s15324834basp2403_3 (recorded in the cialdini-1976 note, no note of its own). Two more works citing Sigelman test the same question: "Yes We Did! Basking in Reflected Glory and Cutting Off Reflected Failure in the 2008 Presidential Election", 2009, doi 10.1111/j.1530-2415.2009.01194.x; "The Impact of Election Outcome on the Display of Political Posters", 2002, doi 10.1111/0162-895x.00286. Titles only.
- "Revisiting Slovic (1987): Perception of Risk", 2026 book chapter, doi 10.1007/978-3-032-30515-2_12. Title only.
- Ruck 2019: the open full text (`https://firstmonday.org/ojs/index.php/fm/article/download/10107/8049`) names the candidate (Trump), states that Clinton's polls were not predicted, and reports a control for re-tweets of Trump's own account. The note is written from the abstract ("one candidate") and could be extended; nothing in it is contradicted.

## "Cards that depend on it": all 30 (check 6)

`ok` means at least one named card, case or claim cites the note; extra citers the line does not name are listed.

| unit | status | citers not named by the line |
|---|---|---|
| mcadam-1989 | wrong | case freedom-summer-1964 |
| mcdougall-1920 | ok | none |
| mclean-2016 | ok | claims limits-to-arbitrage-let-mispricing-persist, anomaly-returns-persist-where-arbitrage-is-costly |
| mcphail-1994 | ok | none |
| menkveld-2019 | ok | none |
| mercier-2020 | wrong | bernays-engineering-consent, ellul-total-propaganda, claim mass-persuasion-is-easy |
| molleman-2014 | ok | none (conformist-transmission card does not cite it) |
| muchnik-2013 | ok | social-proof, feedback-loops, claim social-influence-makes-hits-unpredictable |
| navajas-2018 | ok | two claims, frontier-collective-intelligence-and-forecasting |
| newson-2018 | wrong | sport-crowds, claim crowds-follow-shared-identity-and-norms |
| novelli-2013 | ok | none |
| pew-2012 | exact | none |
| pooley-2013 | wrong | case, claim, synthesis |
| pressgrove-2017 | stale | case ice-bucket-challenge-2014 |
| reicher-2001 | wrong | canetti-crowd-types |
| romero-2011 | ok | none (claim complex-contagion; no card cites it) |
| rubin-1998 | ok | uncertainty-identity |
| ruck-2019 | ok | case ira-troll-farm-2016, frontier review and one theme file |
| salamati-2016 | wrong | case mina-hajj-crush-2015 |
| salganik-2009 | ok | claim only; the cumulative-advantage card does not cite it |
| saudi-moh-2015 | wrong | case mina-hajj-crush-2015 |
| schroepfer-2014 | wrong | case facebook-emotional-contagion-2014 |
| shanks-2013 | stale | claim behavioural-priming |
| sigelman-1986 | ok | sport-crowds |
| slovic-1987 | ok | affect-heuristic |
| sohn-2017 | stale | case ice-bucket-challenge-2014, synthesis |
| stambaugh-2012 | ok | claim investor-sentiment-predicts-returns only |
| stott-1998 | ok | riot-escalation, two cases, two claims, methods/fieldwork |
| tajfel-1971 | ok | ingroup-and-outgroup |
| temin-2004 | ok | none |
