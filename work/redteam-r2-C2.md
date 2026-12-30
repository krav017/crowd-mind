# Red-team round 2, part C2: 7 model cards

Date: 2026-12-28. Agent: skeptic. Round: 2. No repo file edited except this one.

## Counts

- Units: 7. Pass: 3. Minor: 2. Fail: 2. Fail rate: 29% (2 of 7).
- Fails by class: W53 (the open full text contradicts a sentence of the card): 1. W48 (an absence statement answered by held studies): 1.
- Firm: 1. JC: 1.
- Could not audit: none.

Every unit was re-audited from scratch. For each card: every source note was opened; every sentence under Evidence, Best counter-evidence and Boundary conditions was read against the note, and against the abstract fetched again today (OpenAlex by DOI; Semantic Scholar, PubMed, arXiv, PubMed Central or the journal page where OpenAlex holds no abstract); the grade was counted in independent units; `tools/carryback.py --unit <slug> --min-score 3` was read; the "Replication and critique" section of every cited note was read; sibling cards and ledger claims were opened; every absence, "only one" and "no independent" line was tried by grep over `library/` and `ledger/`. A script confirmed for all seven cards that every source exists, is `verified: true` and is cited in the body, that no link is broken, and that every grade label beside a link equals the linked file's grade. `tools/wording_check.py --offline --cross` over the seven files: 0 prose hits, 0 long quotes. No card carries a buy or sell instruction. None of the 14 newly added notes bears on these cards, and no card says one of them has no note.

## Table

| # | card | verdict | class | finding |
|---|---|---|---|---|
| 1 | `map/3-emotion-identity/identity/collective-narcissism.md` | **fail (firm)** | W53 | Line 65 says the 56-country data showed more readiness to share conspiracy theories. The open full text (PMC9684064, Study 3 Measures) says that dataset did not measure intentions to disseminate them. |
| 2 | `map/3-emotion-identity/needs/need-to-belong.md` | pass | | All 15 notes and 8 abstracts match, and the Cyberball meta-analysis figures match its open full text. Absence lines hold. |
| 3 | `map/3-emotion-identity/needs/status-seeking.md` | pass | | All 14 notes and 13 abstracts match. The GameStop figures match the open full text of Lucchini 2022. Grade and ledger label correct. |
| 4 | `map/3-emotion-identity/needs/uncertainty-identity.md` | pass | | All 12 notes match; 9 abstracts re-opened. The meta-analysis figures and the sign caveat match Choi and Hogg 2019 exactly. No outside or preregistered replication is held or was found. |
| 5 | `map/4-collective-dynamics/diffusion/cumulative-advantage.md` | minor | W49, W44 | Lines 46 and 80 say near-losers "stop competing" and "quit"; Bol 2018 says they applied less often, as the card's own Evidence line says. Line 77 cites DiPrete 2006 for an inference its note marks as the library's own. |
| 6 | `map/4-collective-dynamics/networks/small-world-networks.md` | minor | W49 | Line 99 sits under "costly behaviour" and calls the tested act "a health behaviour". The note, updated today, says it was a free, one-off forum sign-up and that no costly act was tested. Sibling cards carry that scope. |
| 7 | `map/4-collective-dynamics/simulation/agent-based-models.md` | **fail (JC)** | W48 | Line 42 says the micro rule for opinions "is unobserved". Two held experiments measured it and fitted agent-based models to it; the card's own source note flache-2017 and the sibling card name both. |

## Blocks: fails

### 1. collective-narcissism: fail, firm, W53

- Card line 65 (Real example): "In survey data from 56 countries, people who scored higher on national narcissism reported more belief in conspiracy theories about the virus and more readiness to share them."
- Opened: https://pmc.ncbi.nlm.nih.gov/articles/PMC9684064/ (Sternisko and colleagues 2021, open full text). Study 3 is the 56-country secondary analysis (N = 50,757). Its Measures section states that the dataset's authors did not measure intentions to disseminate COVID-19 conspiracy theories. Readiness to share was measured only in Studies 1 and 2, the two national surveys in the United States and the United Kingdom (combined N = 950).
- Evidence line 48 follows the pooled wording of the abstract and is not wrong. The Real example assigns the sharing result to the wrong dataset.
- Exact correction for line 65: "In survey data from 56 countries (N = 50,757), people who scored higher on national narcissism reported more belief in conspiracy theories about the virus. Readiness to share such theories was measured only in the two national surveys, in the United States and the United Kingdom (combined N = 950), and it rose with national narcissism there too."
- Everything else passed. Abstracts of Golec de Zavala 2009, Sternisko 2021, Brewer 1999 and Balliet 2014 match (OpenAlex); Fatfouta 2021 matches (Semantic Scholar, N = 481); the 2022 in-house review abstract (doi 10.1016/j.copsyc.2022.101360) matches the card's description. Grade contested is right: both supporters carry one independence group, and the only held replication is the failed one. The absence lines (no independent meta-analysis, no ledger claim) hold on a library and ledger grep.
- Handed on, outside this unit: the note `sternisko-2021-national-narcissism` files the paper as a primary study because the abstract is silent on preregistration and says no effect sizes are given. The open full text says the hypotheses and analyses of Studies 2 and 3 were preregistered and gives r = .38 for the belief link in Study 3. The card's grade does not change: one author network.

### 7. agent-based-models: fail, JC, W48

- Card line 42 (Boundary conditions): "It is weakest for opinions, where the rule is unobserved."
- Held notes answer the absence. `chacoma-2015-opinion-experiments`: 85 subjects, 20 questions, opinion change measured before and after an influence event; the abstract (OpenAlex, doi 10.1371/journal.pone.0140406, opened today) says the results were used to set the parameters of an agent-based opinion model. `jayles-2017-social-information`: experiments in France and Japan; the abstract (doi 10.1073/pnas.1703695114, opened today) says the authors measured the response to social information and built and calibrated a model on it. Both found that the bounded-confidence rule does not hold: change did not depend on the initial gap (Chacoma), or sensitivity rose with distance (Jayles).
- The card cites `flache-2017-models-social-influence`, whose "Replication and critique" section names both experiments. The sibling card `bounded-confidence-models` (lines 53 and 54) carries both. This card is behind its own source note.
- Why JC and not firm: "unobserved" can be read as "usually unobserved", and both experiments concern estimates of quantities, not political views. The direction of the card's point (opinion models are the weakest case) is not in doubt; the absence is.
- Exact correction for line 42: "It is weakest for opinions, where the rule is seldom measured. Where it was measured, on estimation questions, the rule that bounded-confidence models assume did not hold ([[chacoma-2015-opinion-experiments]], [[jayles-2017-social-information]]). Neither experiment used political opinions." Add both slugs to `sources`. The Flache bullet at line 56 can then point to the same two notes.
- Everything else passed. Bruch and Mare lines (43, 49, 57, 67) match the authors' 2009 reply read in full today (PMC4214614 through NCBI efetch): the code error found while preparing the software for release, the 2006 results for continuous functions called wrong, realistic preferences accepted as enough for high segregation, the threshold rule ahead under mild preferences, both rules high under strong preferences with the continuous one faster, and the commenters' result put down to too few time steps. The comment's preprint abstract (https://export.arxiv.org/abs/0801.0719v1) matches. Line 44 (different rule sets, same output) is supported by the Windrum full text at https://www.jasss.org/10/2/8.html, in its section on the identification or under-determination problem; the abstract alone does not say it. Line 50 matches the abstract of Haghani and Ronchi 2024 (doi 10.17815/cd.2024.168); no note for it exists, as the card says. Line 58 matches the Haghani 2019 abstract (Semantic Scholar: 114 people, faster was never slower) and the Pastor preprint (arXiv 1507.05110v1: 95 volunteers, 69 cm door, three instructed levels, the 2014 paper cited as preliminary tests). The line "No replication, meta-analysis or large preregistered study supports the method's claims about real crowds" holds on a grep of every held note of those three types. No ledger claim covers the method. Grade contested is right.

## Blocks: minors

### 5. cumulative-advantage: minor, W49 and W44

- Line 46 (Mechanism step 6): "Near-losers lose heart and stop competing." Line 80 (Rival explanations): "Losers quit." The Bol 2018 abstract and note say narrow losers applied for other funding less often. The card's Evidence and Real example lines already say "applied less often"; the fix of 2026-12-13 did not reach these two lines. Correction: line 46 "Near-losers apply less often. The field thins"; line 80 "Participation. Narrow losers apply less often. The winner faces fewer rivals."
- Line 77 cites `diprete-2006-cumulative-advantage-review` for "A widening gap is not proof that advantage causes advantage". The note (line 43) says this inference is the library's own and is not in the abstract. Correction: "A widening gap is not proof that advantage causes advantage. This is the library's inference from the review's caution that the term has several meanings ([[diprete-2006-cumulative-advantage-review]])."
- Judged minor: no number, direction or grade changes. Everything else passed: 12 abstracts re-opened and matching (Salganik 2006, 2008, 2009; Muchnik 2013; Glenski 2017; Macy 2019; Godinho de Matos 2016; Lederrey 2018; Epstein 2021; DiPrete 2006; Fox 2021; Wang 2019). The count of three outside reuses, the two held replications, the "no meta-analysis or large preregistered study of the causal step" line and the "no journal version of Fox 2021" line (Crossref and OpenAlex title search today) all hold.
- Advisory: the card does not cite the held `cai-2009`, `tucker-2011` and `krumme-2012` notes, which the ledger claim `social-influence-makes-hits-unpredictable` cites. No card sentence is made wrong by them.

### 6. small-world-networks: minor, W49

- Line 99 (How it fails): the bullet is headed "Assuming shortcuts speed up costly behaviour" and reports that one online experiment found "a health behaviour" spread further in clustered networks. The note `centola-2010-online-network-experiment`, updated today from the author's manuscript, says the act was a free, one-off sign-up for a health forum and that the experiment "did not test a costly or risky behaviour". The note `lee-2025-complex-contagion-field-experiment` says its coupon is cheap too. The sibling cards `simple-versus-complex-contagion` (line 73) and `threshold-models` (line 40) carry the cheap-act scope; this card does not.
- Correction: "One online experiment in built networks found that a free, one-off sign-up for a health forum reached more people, sooner, in clustered networks than in matched random ones", and after the Lee sentence: "Both acts were cheap; neither experiment tested a costly one."
- Judged minor, not a fail: each sentence is true as written and the card never says the act was costly. The slip is in scope. The orchestrator may read it more strictly.
- Everything else passed. Travers and Milgram 1969 (296, 64, 5.2, 48 per cent), Dodds 2003 (60,000, 18, 13, five to seven), Backstrom 2011 (721 million, 69 billion, 4.74), Watts and Strogatz 1998 (three networks; PubMed abstract), Centola and Macy 2007, Ugander 2012 and Aral 2017 match their abstracts. Grade solid for the short-path claim holds: three independent units (Travers and Milgram; the Watts group, counted once; the Facebook team), one a replication. The Kleinfeld line holds: OpenAlex has no abstract, Semantic Scholar withholds it, Europe PMC has no hit. No ledger claim on six degrees exists. No held note measures path length in funding networks.

## Advisories on the three passes (no verdict change)

- need-to-belong, line 76: "General mental health barely moved" cites `sun-2023` only. The held notes `salanti-2024-mental-health-dose-response` and `madigan-2023-youth-depression-anxiety-meta`, cited by the sibling claim `lasting-isolation-residue`, report an early rise and a rise in young people. The sentence is scoped to the general population and its source and is not wrong. Line 82 says "brief exclusion"; "brief" is the librarian's reading, not in the Pfundmair abstract.
- status-seeking: the near-miss finding of Wang, Jones and Wang 2019, recorded in the `bol-2018` note, is carried by the cumulative-advantage card but not by this one.
- uncertainty-identity: Hogg 2007 and Antonakis 2010 have no abstract on OpenAlex; their lines were checked against the notes only.

## Not re-opened

- cumulative-advantage: the Fox 2021 figures (215 users; 71, 56, 43 and 45; Gini 0.38 against 0.60 to 0.66). The OSF PDF returned 403. Not retried.
- need-to-belong: the BMJ correction doi 10.1136/bmj.r2427. Crossref holds no abstract, Europe PMC has no hit, bmj.com returned 403. The card's line that it could not be read still holds.
- agent-based-models: the Garcimartin 2014 full text. The card reports 403 from the publisher and a repository; not tried again. The Haghani 2019 full text is closed; only the abstract was read.
- small-world-networks: Kleinfeld 2002 (no abstract on any record opened); the published Science text of Centola 2010 (the note rests on the author's manuscript); Watts and Strogatz 1998 beyond the abstract.
- collective-narcissism: the 2022 in-house review beyond its abstract.
- uncertainty-identity: Hogg 2007 and Antonakis 2010 (records without abstracts).

## Outside finds (no source note; never a fail)

- Hughes and Machan 2020, Personality and Individual Differences, doi 10.1016/j.paid.2020.110559: a team outside the founding network on collective narcissism and COVID-19 conspiracy belief. Record seen on OpenAlex; bears on the "no independent" lines of collective-narcissism.
- Zemojtel-Piotrowska and colleagues 2024, Journal of Research in Personality, doi 10.1016/j.jrp.2024.104542: agentic and communal collective narcissism and pandemic beliefs. Record seen on OpenAlex.
- Haghani and Ronchi 2024, Collective Dynamics, doi 10.17815/cd.2024.168: open access, abstract opened today. Named in the helbing-2000 note and in the agent-based-models card as having no note; a note is owed.
- Van de Rijt, Siegel and Macy 2009 (doi 10.1086/588795) and the Bruch and Mare reply (doi 10.1086/597599, PMC4214614): named inline in three notes, no note of their own; the reply is open in full.
- Boldi and Vigna 2012, arXiv 1205.5509: the follow-up to the Facebook distance paper; abstract only, no note.
