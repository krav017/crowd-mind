# Red-team round 1, part L3: 30 library source notes

- Date: 2026-12-26. Reviewer: skeptic. No repo file edited except this one.
- Units: 30. Pass: 2. Minor: 23. Fail: 5. Fail rate: 16.7% (5 of 30).
- Fails by class: W52 1 (heath-2001), W49 with a wrong fact 1 (kross-2019), W48/W53 1 (maruyama-1963), W50 1 (mcadam-1986), unjustified `evidence_type` with held later trials omitted 1 (kim-2015).
- Of the 23 minors, 14 are minor only for the "Cards that depend on it" line (class D below). 9 carry a second small defect.
- Every note: record re-fetched on OpenAlex and Crossref (PubMed for kim-2015 and johnson-1979; the PDF or archive text for home-office-2011, house-of-commons-1721 and maruyama-1963; Open Library for hatfield-1994). Title, authors, year, venue, volume and pages match in all 30. No record carries `is_retracted: true` or a Crossref `updated-by`.
- Wording: `python3 tools/wording_check.py --offline --notes <30 slugs>`: 0 prose hits, 0 quote-rule hits. `--cross --paths <30 files>`: 0 prose hits, 0 long quotes. The tool had no text for johnson-1979, lakonishok-1992 and maruyama-1963; I ran my own 6-token check of lakonishok against the NBER abstract and the Frey working paper pp. 4 to 8, of maruyama against the linked copy, of johnson against the Spears chapter, and of the two report notes against their texts: no copied run.

Class D (deps line): the "Cards that depend on it" line names a card or topic that no file citing the note matches. The brief rates this minor. It is in 25 of the 30 notes (22 of the minors and 3 of the fails), so it is a library-wide habit from phase 1 (topic names written before the cards existed), not 24 separate slips.

## Table

| # | unit | verdict | class | one-line finding |
|---|---|---|---|---|
| 1 | library/bench/haslam-2014-happy-service.md | minor | D | Deps line names "Obedience to authority (Milgram)"; `obedience-to-authority` does not cite the note. Content matches the abstract. |
| 2 | library/bench/hatfield-1994-emotional-contagion.md | minor | D, date wording | Deps line names four topics with no citing card. "Crossref dates the online record 24 September 1993": that is Crossref's print date; its online date is 2012-06-05. |
| 3 | library/bench/heath-2001-emotional-selection.md | **fail** | W52 | "No direct replication ... was found" and "one genre, one emotion" stand against two later studies by another team that re-test the disgust bias on the choice to pass a story on. |
| 4 | library/bench/hertwig-2004-decisions-from-experience.md | minor | D | Deps line names "Heuristics and biases"; that card does not cite the note. Content matches. |
| 5 | library/bench/hess-2013-emotional-mimicry-social-regulation.md | pass | | |
| 6 | library/bench/hogg-2001-social-identity-leadership.md | minor | D | Deps line names "Leader prototypicality" (no such card) and omits `uncertainty-identity`, which cites it. |
| 7 | library/bench/holbrook-2011-unconscious-vigilance.md | pass | | |
| 8 | library/bench/home-office-2011-disorder-overview.md | minor | locator, D | The 5,175 footnote is footnote 6 on page 10, not page 9. All figures right. Deps line names three cards; only the case cites the note. |
| 9 | library/bench/hoppit-2002-myths-south-sea-bubble.md | minor | D | Only the case cites it; two named cards do not exist. |
| 10 | library/bench/house-of-commons-1721-committee-of-secrecy.md | minor | D | Every figure found in Report No. 1. Deps line: one named card does not exist. |
| 11 | library/bench/hsieh-2009-human-stampedes-epidemiology.md | minor | D | No card cites it; `crowd-crush` is named and does not cite it. Content matches. |
| 12 | library/bench/huang-2015-sentiment-aligned.md | minor | D | Three named topics have no card. Content matches. |
| 13 | library/bench/huang-2018-hard-propaganda.md | minor | D, W27 | `arendt-mass-atomization` is named and does not cite it. A held later study with the opposite sign, shen-2025, links here; this note does not link back. |
| 14 | library/bench/isenberg-1986-group-polarization-meta.md | minor | D, W44 | "It supports the laboratory effect" is not in the part of the abstract that could be opened. |
| 15 | library/bench/jiang-2016-lying-or-believing.md | minor | D, W44 | "from direct questions" and "from less direct items" are not in the abstract. Venue lacks volume and pages. |
| 16 | library/bench/johnson-1979-valence-of-cues.md | minor | D | "Norm cues under anonymity" has no card. Result pattern matches the Spears chapter. |
| 17 | library/bench/kim-2015-network-targeting-trial.md | **fail** | evidence_type, W50 | Typed `large-preregistered`; the registry shows first submission on 2012-08-20, after the interventions of 4 to 14 August 2012. Two later seeding trials held in the library are not mentioned. |
| 18 | library/bench/konvalinka-2011-synchronized-arousal-firewalking.md | minor | group, D | Body says it is not independent of xygalatas-2013; the two notes carry different `independence_group` values. |
| 19 | library/bench/kross-2019-counting-emotion-words.md | **fail** | W49, wrong fact | "All three infer emotion from word counts" is false for ferrara-2015, which used a sentiment algorithm; the ferrara note says so. |
| 20 | library/bench/krumme-2012-quantifying-social-influence.md | minor | D | No card cites it; three cards are named. "Part of this team" is one shared author. |
| 21 | library/bench/kuran-1991-now-out-of-never.md | minor | D, group | Body calls it one source with kuran-1995; neither note has an `independence_group`. Venue lacks volume and pages. |
| 22 | library/bench/lakonishok-1992-institutional-trading.md | minor | D | Three named topics have no card. NBER abstract and Frey working-paper locators all hold. |
| 23 | library/bench/larson-2019-networks-protest.md | minor | D | `threshold-models` is named and does not cite it. Content matches. |
| 24 | library/bench/luo-2018-agenda-setting-meta.md | minor | D, W44 | `ellul-total-propaganda` is named and does not cite it. "Most pooled studies are cross-sectional" is not in the abstract. |
| 25 | library/bench/lurigio-2015-genovese-half-truths.md | minor | D | No card, claim or case cites the note. |
| 26 | library/bench/mandel-2014-strategic-intelligence-forecasts.md | minor | D | Second named topic has no card. Content matches. |
| 27 | library/bench/martin-2016-limits-prediction.md | minor | group | Body says it is not independent of goel-2016; `independence_group` is empty while goel-2016 is in `watts-diffusion-group`. |
| 28 | library/bench/maruyama-1963-second-cybernetics.md | **fail** | W48, W53 | "The essay does not say when amplification stops": the linked copy says it on pp. 7, 14 and 15. |
| 29 | library/bench/mawson-2005-mass-panic.md | minor | D | "Panic myth" is named; `panic-myth` does not cite the note. Content matches. |
| 30 | library/bench/mcadam-1986-high-risk-activism.md | **fail** | W50, wrong order, group | Two later papers on the same applicant files are held and not mentioned; "Later work" points to a 1973 paper; `independence_group` is empty. |

## Failed units

### 3. heath-2001-emotional-selection (fail, W52)

Line: "One emotion and one genre were tested. A later transmission-chain experiment ... supports the general idea with a different outcome, recall. It has no source note yet. No direct replication of the three original studies was found."

Evidence, all opened today:
- `https://api.openalex.org/works?filter=cites:W4244541774,title.search:...` (one query on works citing the paper) lists Eriksson and Coultas 2014.
- `https://api.openalex.org/works/doi:10.1163/15685373-12342107` (Eriksson and Coultas 2014, Journal of Cognition and Culture, abstract read): serial-transmission experiments with stories based on urban legends, written high or low in disgust. The abstract says emotional selection had been shown before in the choose-to-transmit phase, and that their results support it in all three phases: choosing to receive, encoding and retrieval, and choosing to transmit. Same manipulation and same outcome as Heath Study 2, different team.
- `https://api.openalex.org/works/doi:10.1163/15685373-12342171` (Eriksson, Coultas and de Barra 2016, same journal, abstract read): the first study found the bias for disgusting content among Americans but not among Indians.

So the result has been re-tested on its own outcome, with support in one country and a failure to carry over in another. The note presents one recall study as the only later test. The word "direct" does not rescue the paragraph: the limits it draws (stated willingness untested since, one culture not mentioned) are wrong today. Neither study has a library note (grep for both DOIs and "eriksson" + legend: none), so each is also an outside find.

Correction: replace the last three sentences with: "Eriksson and Coultas (2014, Journal of Cognition and Culture, DOI 10.1163/15685373-12342107, abstract opened on OpenAlex, no note yet) ran serial-transmission experiments with legends written high or low in disgust and report support for emotional selection in three phases, including the choice to pass a story on. Eriksson, Coultas and de Barra (2016, DOI 10.1163/15685373-12342171, abstract opened, no note yet) found the disgust bias among Americans and not among Indians. Stubbersfield, Tehrani and Flynn (2017, ...) add recall. No exact replication of the three original studies was found." Twin: `map/7-media-digital-crowds/virality/virality-drivers.md` line 44 needs the cultural limit once notes exist.

Not re-opened: the open copies of Eriksson and Coultas 2014 (diva-portal 404, Sussex repository 202 with an empty body).

### 17. kim-2015-network-targeting-trial (fail, evidence_type; W50)

Finding 1, `evidence_type: large-preregistered`.
- `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25952354&rettype=abstract&retmode=text`: the villages received the interventions between 4 and 14 August 2012.
- `https://clinicaltrials.gov/api/v2/studies/NCT01672580`: `studyFirstSubmitDate` 2012-08-20, first posted 2012-08-27, start date 2012-08.
- The record was first submitted six days after the last village was treated. No opened page shows a registration, or an analysis plan, dated before the trial began. `DECISIONS.md`, 2026-12-19, set kirk-2025 to `primary-study` for a registration dated after data collection had started. The note's own review line keeps the label because "the trial is registered", which is a different thing.
- Correction: set `evidence_type: primary-study`, and add to Method: "First submitted to ClinicalTrials.gov on 20 August 2012, after the interventions of 4 to 14 August 2012 (registry record)." If the full text shows an outcome plan fixed before 4 August, cite its page and restore the label. Twins: `ledger/claims/influencers-start-cascades.md` lines 30 and 32 repeat the label; the card `network-degree-and-hubs` and `methods/networks.md` say "registered", which is true and can stay.

Finding 2, later trials held and not mentioned.
- `library/frontier-2020s/alexander-2022-seeding-urban-india.md` (same group; 2,491 women in 50 Mumbai buildings; friend targeting and pair targeting both raised adoption; abstract re-opened at `https://api.openalex.org/works/doi:10.1073/pnas.2120742119`). This is a later trial of the same friend-nomination rule. The note names only Airoldi 2024.
- `library/frontier-2020s/beaman-2021-network-targeting.md` (another team; 200 Malawian villages; abstract re-opened at `https://api.openalex.org/works/doi:10.1257/aer.20200295`: targeting central farmers was important to start diffusion). The note says "High degree alone is a poor targeting rule" and "No independent replication of the null result for high-indegree seeding was found", and does not say that the nearest independent trial held in the library points the other way for a centrality rule. The card `network-degree-and-hubs` already cites beaman-2021; the note lags the card.
- Correction: add both links to Replication and critique. For beaman-2021 say that the seeds were chosen by a network model, not by raw indegree, and that the comparison was not with random seeds as far as the abstract shows, so it is contrary evidence and not a failed replication.

Finding 3, `independence_group`. kim-2015 is `christakis-fowler-honduras`, alexander-2022 is `christakis-lab`, christakis-2007 is `framingham-christakis-fowler`. Three labels for one lab; the two seeding trials would count as independent units. Correction: one shared value for the two seeding trials (and Airoldi 2024 when it gets a note).

Everything else in the note matches the PubMed abstract: 32 villages, 5773 people, 9 villages per rule per product, 5% seeded, 74.3%, 66.2%, 61.0%, 12.2% (95% CI 6.9 to 17.9), 25 to 541 people per village, the comment in the same Lancet issue. The Airoldi figures (176 villages, 24,702 people) match its OpenAlex abstract.

Not re-opened: the PubMed Central full text (Europe PMC returned 503, then 500); the Lancet comment.

### 19. kross-2019-counting-emotion-words (fail, W49 with a wrong fact)

Line, Replication and critique: "The finding strikes at the measure used in [[kramer-2014-facebook-emotional-contagion]], [[coviello-2014-detecting-emotional-contagion]] and [[ferrara-2015-measuring-emotional-contagion]]: all three infer emotion from word counts."

Evidence:
- `https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0142390&type=manuscript` (Ferrara and Yang, open full text, Methods): tweets were annotated with the SentiStrength sentiment algorithm. No emotion-word count.
- `https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0090315&type=manuscript` (Coviello and colleagues): LIWC word classification. The line is right for this one.
- `library/bench/ferrara-2015-measuring-emotional-contagion.md`, Replication and critique, as signed today: Kross "tested a close relative of this measure ... The test was not run on Twitter or on the scoring method used here, so it is a caution and not a refutation." The two notes now disagree.

Correction: "The finding strikes at the measure used in [[kramer-2014-facebook-emotional-contagion]] and [[coviello-2014-detecting-emotional-contagion]], which class posts by counting emotion words. [[ferrara-2015-measuring-emotional-contagion]] scored tweets with a sentiment algorithm, a close relative that this paper did not test." Twin to check: `ledger/claims/parasocial-crowds-synchronize-like-physical-ones.md` line 35 ("All three measure words in posts"), which is looser and may stand, and its use of Kross as a test of "that measure".

The rest matches the abstract: 4 experience-sampling studies, young adults, no prediction either way, 3 of 6 simulation models with the wrong sign, judges' ratings predict feelings. Deps line is right.

### 28. maruyama-1963-second-cybernetics (fail, W48 and W53)

Line, Replication and critique: "The essay does not say when amplification stops. Later experiments fill that gap from both sides".

Evidence: the copy the note links, `http://pespmc1.vub.ac.be/books/Maruyama-SecondCybernetics.pdf` (HTTP 200, 509,155 bytes, 16 pages), read today.
- p. 14: a loop with an even number of negative influences amplifies and one with an odd number counteracts; whether the whole system amplifies or counteracts depends on the strength of each loop; an amplifying loop can turn into a counteracting one under some conditions. The example is diminishing returns: as profit grows, income tax bites and in the end stabilises the size of capital.
- pp. 14 to 15: a culture is said to reach its own equilibrium once the counteracting components predominate.
- p. 7: in a population with a middling mutation rate, amplification "does not last very long" and counteraction takes over.

The note's Method says only "the first pages" of the copy were read. The absence line is about pages that were not read, and those pages answer it.

Correction: "The essay gives no quantitative rule for when amplification stops. It says the outcome depends on the relative strength of the amplifying and counteracting loops, and that an amplifying loop can become a counteracting one, as when rising tax stabilises capital (linked copy, pp. 7, 14 and 15). Later experiments test that balance: ..." Also change Method to say the whole copy was read once it has been. Twin: `map/4-collective-dynamics/feedback/feedback-loops.md` lines 30 and 41 do not repeat the false line; no change needed there.

The other statements hold in the copy: journal, year, pages 164 to 179, the "5:2" misprint, no DOI on the OpenAlex record, capital, the crack in the rock, the farmer and the city, process over initial condition, direction of the kick. Deps line: `cumulative-advantage` is named and does not cite the note (class D).

### 30. mcadam-1986-high-risk-activism (fail, W50; wrong order; group)

Finding 1, later items held and not mentioned. The note says: "A follow-up on the same applications, Fernandez and McAdam (1988, ...), appears in Crossref. It was not opened". The library holds two more papers on the same applicant files, both `verified: true`:
- `library/bench/mcadam-1993-social-ties-activism.md` (McAdam and Paulsen 1993; abstract re-opened at `https://api.openalex.org/works/doi:10.1086/230319`). The abstract says earlier work on ties and recruitment suffers from a troubling imprecision, names three faults, and tests a fuller model on Freedom Summer applicants. That is the author's own later critique and refinement of the 1986 finding on ties.
- `library/bench/mcadam-1989-biographical-consequences.md`, whose Replication section says the three notes "count as one evidence group".
Neither is linked from this note.

Finding 2, a wrong statement. "Later work on weak and strong ties in mobilization is in [[granovetter-1973-weak-ties]]." 1973 is 13 years before this paper. The later work the library holds is mcadam-1993.

Finding 3, `independence_group` is empty. mcadam-1989 and mcadam-1993 both carry `mcadam-freedom-summer-applicants`. Eight cards, cases and frontier files cite mcadam-1986; counted by group, it reads as independent of its two siblings.

Correction: set `independence_group: mcadam-freedom-summer-applicants`. Replace the Granovetter bullet with: "The idea that ties recruit goes back to [[granovetter-1973-weak-ties]]. The author's own later paper on the same files, [[mcadam-1993-social-ties-activism]], says earlier tie findings were imprecise and tests which ties matter and what happens when ties pull in opposite directions. [[mcadam-1989-biographical-consequences]] follows the same applicants two decades on. The three notes are one evidence group."

The numbers hold: 720 participants, 241 no-shows, and the three distinguishing factors are in the abstract (`https://api.openalex.org/works/doi:10.1086/228463`). Crossref returned 429 for this DOI; volume and pages were confirmed on OpenAlex. Deps line is right.

## Minor units

Class D only (fix: list the files that cite the note today, or cut the topic names):
- 1 haslam-2014-happy-service: cited by `engaged-followership` only.
- 4 hertwig-2004: cited by `prospect-theory` only.
- 6 hogg-2001: cited by `identity-leadership-model`, `charisma`, `uncertainty-identity`.
- 9 hoppit-2002 and 10 house-of-commons-1721: cited by `cases/markets/south-sea-bubble-1720.md` only.
- 11 hsieh-2009: cited by the claim `crowd-crushes-come-from-density-not-panic`, the case `mina-hajj-crush-2015`, three frontier files and two methods guides; no card.
- 12 huang-2015: `sentiment-measures` and the claim `investor-sentiment-predicts-returns`.
- 16 johnson-1979: `deindividuation-and-side` and the claim `anonymity-makes-crowds-antisocial`.
- 20 krumme-2012: the claim `social-influence-makes-hits-unpredictable` only. Also: "Part of this team later ran [[epstein-2021-local-trends]]" rests on one shared author, Pentland; say so.
- 22 lakonishok-1992: `institutional-herding` and the claim `institutional-herding-is-modest`.
- 23 larson-2019: `networked-protest` and the claim `social-media-lowers-protest-coordination-costs`.
- 25 lurigio-2015: nothing outside the library cites it. Either a card or claim should use it, or the line should say none does.
- 26 mandel-2014: `forecasting-and-calibration`, two claims, `methods/forecasting.md`.
- 29 mawson-2005: `collective-resilience`, `collective-fear`, two claims, two cases; `panic-myth` does not cite it.

With a second finding:
- 2 hatfield-1994. Crossref (`https://api.crossref.org/works/10.1017/cbo9781139174138`) gives `published-print` 1993-09-24 and `published-online` 2012-06-05. Correction: "Crossref dates the record 24 September 1993 (print); the online edition is dated 2012." The Coles, Wagenmakers, Parkinson, Dezecache and Hess lines match their abstracts. "Inconclusive" for the pen-in-mouth arm is a little stronger than the abstract's "less conclusive"; "less conclusive" is the safer word.
- 8 home-office-2011. PDF in `verified_via` re-fetched (35 pages). Footnote 6, with 5,175 crimes across 20 forces, is on page 10; page 9 holds no such figure. Correction: "(footnote 6 on page 10)". All other figures found in the executive summary, pp. 3 to 5. Publication date 24 October 2011 confirmed on the gov.uk content API. The 3,103 figure confirmed in the Ministry of Justice bulletin PDF of 13 September 2012.
- 13 huang-2018. `library/frontier-2020s/shen-2025-forced-selective-propaganda.md` (six survey experiments in China, 5,165 respondents) says in its own body that huang-2018 found a loss of regime approval while it finds a gain under forced reading. This note does not mention it. It is not a replication of the hard-propaganda design, so I rate the missing link minor; under a wider reading of W50 it would fail. Correction: add one sentence and the link to Replication and critique. Also, the note's `review:` block names a United States extension by the same outside team; the body gives only the Venezuelan one (see outside finds).
- 14 isenberg-1986. "It supports the laboratory effect" (What it changes in the map) is not on any opened page: OpenAlex cuts the abstract at "21 pu", Crossref has none, Semantic Scholar withholds it. Correction: "It is cited as support for the laboratory effect; the result was not read." The line that it is the library's only group-polarization meta-analysis holds (grep of `evidence_type: meta-analysis`). Venue lacks "50(6), 1141-1151", which the Method gives.
- 15 jiang-2016. The abstract says "two synthetic measures for expressed and actual political support" and no more; "from direct questions" and "from less direct items" need the full text or should be cut. Venue: add "49(5), 600-634". The Robinson and Tannenberg figures (24.5 to 26.5 points, four list experiments, web survey) match its abstract.
- 18 konvalinka-2011. `independence_group: xygalatas-ritual-field` has one member. xygalatas-2013 and mogan-2017 are in `fischer-bulbulia-ritual`; all three share Bulbulia, and the body says the 2013 study is not independent. Correction: one shared value. "Spanish village": the abstract says only "Spanish". Deps line: the second topic has no card.
- 21 kuran-1991. The body says this article and kuran-1995 "are one source for grading"; both notes have an empty `independence_group`. Correction: one shared value on both. Venue: add "44(1), 7-48". "The dissidents included" and the threshold model are not in the abstract (it says the East Europeans misled everyone, themselves included).
- 24 luo-2018. "Most pooled studies are cross-sectional" is not in the abstract; mark it as background or cut it. The held notes barbera-2019-who-leads-who-follows and king-2017-news-media-public-expression bear on the direction of influence and cite this note; this note cites only an outside paper for that point.
- 27 martin-2016. `independence_group` is empty; goel-2016, watts-2007 and bakshy-2011 are in `watts-diffusion-group` and the body says this paper is not independent of that line. Correction: set the same value. Content and deps line are right.

## Not re-opened

- haslam-2014: "The feedback was collected after debriefing" (the abstract is silent on timing).
- hatfield-1994: the book text; the three-step chain is on no opened record, as the note says.
- heath-2001: full text of Eriksson and Coultas 2014 (404 and an empty 202).
- huang-2015: full text of Goyal, Welch and Zafirov 2024 (open at the publisher; not fetched; the Lausanne repository returned 503). The note's open question, whether the aligned index survives the re-test, has an answer in an open paper that nobody has read (W53 risk).
- isenberg-1986: the rest of the abstract; the article; "secondary accounts".
- jiang-2016, larson-2019: SSRN copies.
- johnson-1979: the paper itself. The design rests on Wikipedia and on the Spears chapter (`https://pure.rug.nl/ws/files/168782560/oxfordhb_9780199859870_e_25_1_.pdf`, printed pp. 282 to 283, re-opened: no main effect of anonymity, main effect of costume, robes marginally above the identifiable condition; matches the note).
- kim-2015: PubMed Central full text; the Lancet comment.
- kuran-1991, mcadam-1986, luo-2018, mandel-2014, lurigio-2015, hogg-2001, hoppit-2002, mawson-2005: article texts (paywalled); each note is checked against its abstract only. In mcadam-1986, "accepted applicants" and "to register Black voters" are not in the abstract.
- lakonishok-1992: the journal article. No abstract at Crossref, OpenAlex, Semantic Scholar or EconPapers, as the note says. The 0.027 and 52.7% against 47.3% figures are in the Frey working paper, section 2.1, p. 4, and the bias direction in section 2.2.1, p. 7 (PDF re-opened, 36 pages).
- hsieh-2009: the companion review (no abstract on either record, as the note says). The Yang split (246 by Factiva, 47 by two websites, all coded from news articles) re-read in the KIT PDF.
- home-office-2011: page 35 of the PDF has no text layer (back cover).

## Outside finds (no library note)

- Eriksson and Coultas 2014, DOI 10.1163/15685373-12342107; Eriksson, Coultas and de Barra 2016, DOI 10.1163/15685373-12342171 (heath-2001).
- Lutscher and Donnay 2025, Perspectives on Politics, DOI 10.1017/s153759272400272x: preregistered survey in the United States, June 2020; hard propaganda signalled strength to both sides and raised opposition among the president's opponents (huang-2018). A 2026 study in Turkey, DOI 10.1017/s1475676526100942, two preregistered surveys, N = 6,286, is on the same question.
- Fischer, Xygalatas, Mitkidis, Reddish, Tok, Konvalinka and Bulbulia 2014, PLoS ONE, DOI 10.1371/journal.pone.0088355 (record opened, abstract not read): a second fire-walking study that shares three authors with konvalinka-2011.
- ClinicalTrials.gov record NCT01672580 (kim-2015): the dates above.
- Already named in notes and still without notes: Stubbersfield 2017, Lutscher and Donnay 2024, Robinson and Tannenberg 2019, Neuman 2014, Goyal 2024, Airoldi and Christakis 2024, Fernandez and McAdam 1988, Aguirre 2005. Each "no note yet" line is true today.

## Patterns for the owners

1. `independence_group` disagrees with the note's own prose in 5 of 30 notes (kim-2015, konvalinka-2011, kuran-1991, martin-2016, mcadam-1986). Outside the sample, barreto-2017 has no group although Hogg co-wrote it. Grade counts that read the field will over-count independent units. A tool pass that compares the field with shared authors would find the rest.
2. Later studies enter the library with a link back to the older note, and the older note is not updated (alexander-2022 and beaman-2021 to kim-2015; shen-2025 to huang-2018; mcadam-1993 to mcadam-1986; barbera-2019 and king-2017 to luo-2018; the ferrara-2015 correction to kross-2019). Same root as W27 and W30.
3. Absence lines about a source's own content were written from the first pages or the abstract (maruyama-1963). Any "the essay does not say" line needs the whole text read.
