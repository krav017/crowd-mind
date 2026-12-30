# Red-team round 2, part L3: 20 source notes

- Date: 2026-12-28. Reviewer: skeptic. No repo file edited except this one.
- Units: 20. Pass: 9. Minor: 5. Fail: 6. Fail rate: 30% (6 of 20).
- Fails by firmness: 1 firm, 5 JC.
- Fails by class: W50 later held item missed (3: garber, girard, frye), W50/W52 one-sided sentence against a held note (1: eyster), W53 result hidden in the open full text (1: haslam-meta-milgram), W52 absence line false today (1: henrich).

## Checks run on all 20

- Record: OpenAlex and Crossref opened for every DOI. Title, authors, year, venue, volume, issue and pages match the frontmatter in all 20. No retraction flag, no `update-to`, no `updated-by` on any record.
- Thesis, Method and Key findings: each sentence compared with the abstract (OpenAlex, or Semantic Scholar, PubMed, EconPapers where OpenAlex has none) or with an open full text where one was reachable (frijters: LSE accepted manuscript; galton: galton.org scan; gonzalez-bailon: Europe PMC; haslam: Europe PMC; flick: the Jouhki PDF for the second-hand point).
- Four-place search: `python3 tools/carryback.py --unit <slug> --min-score 3` for every unit; the Replication and critique section of every cited note; sibling cards and claims; every absence, "no note" and "only" line by grep over `library/`.
- "No note" lines: 17 named outside studies checked by DOI grep over `library/`. None has a note. No unit says one of the 14 new papers has no note.
- Wording: own 5-, 6- and 7-word run check of each body against its freshly fetched abstract: no run of 7 or more words. `python3 tools/wording_check.py --offline --notes` (second run, cache filled): 20 notes, 16 with abstract, 3 with full text, 0 prose hits, 0 quote-rule hits. `--cross`: 20 files, 1,418 source texts, 0 hits. Quotes: galton has one of 14 words, verified on the scan; no other note breaks the rule.
- Generated "Cited by" line: `python3 tools/dependents.py --check`: 1,200 notes, 0 stale. Present in all 20.

## Table

| # | unit | verdict | class | firmness | finding |
|---|---|---|---|---|---|
| 1 | library/bench/eyster-2010-naive-herding.md | fail | W50, W52 | JC | L39 says the model's direction disagrees with the laboratory record; held ziegelmeyer-2010 points the model's way and is not cited. |
| 2 | library/bench/fischer-2011-bystander-meta-analysis.md | pass | | na | Every sentence matches the abstract; siblings agree. |
| 3 | library/bench/flick-2015-informed-consent-facebook.md | minor | W44 | na | "a weaker but real standard" (L37): "weaker" is not in the abstract; full text not opened. |
| 4 | library/bench/frijters-2019-roommate-health-outcomes.md | pass | | na | Every figure found in the accepted manuscript (LSE eprint 104117). |
| 5 | library/bench/frye-2017-putin-popularity.md | fail | W49, W50 | JC | Held tannenberg-2021 (cites this note) and the Robinson and Tannenberg figure carried by three siblings are absent; "main contrary case" (L43) is behind the library. |
| 6 | library/bench/gal-2018-loss-of-loss-aversion.md | pass | | na | Abstract, two commentaries, reply and the later figures match. |
| 7 | library/bench/galton-1907-vox-populi.md | pass | | na | Every number and the quote read on the galton.org scan. |
| 8 | library/bench/garber-1989-tulipmania.md | fail | W50 | JC | Held critique french-2006, written against Garber's account, is not in Replication and critique. |
| 9 | library/bench/garcimartin-2014-faster-is-slower.md | minor | W49 | na | The same lab's 2015 paper calls these tests preliminary (arXiv 1507.05110v1, p. 3); the frontier file records it, the note does not. |
| 10 | library/bench/girard-1961-deceit-desire-novel.md | fail | W50 | JC | "Nothing to replicate" and "not a prediction tested" while three held notes that cite it report direct tests. |
| 11 | library/bench/goetzmann-2015-bubble-investing.md | pass | | na | Abstract matches; siblings agree. |
| 12 | library/bench/goldstein-2008-room-viewpoint.md | pass | | na | Abstract matches; replication notes agree. |
| 13 | library/bench/gonzalez-bailon-2011-protest-recruitment.md | minor | W49 | na | The sibling claim applies held critique st-onge-2023 to this study; the note carries only shalizi-2011. |
| 14 | library/bench/greenhalgh-2004-diffusion-service-organizations.md | pass | | na | Abstract matches every bullet. |
| 15 | library/bench/griggs-2015-genovese-textbooks.md | pass | | na | Abstract matches; Bartels 2015 matches. |
| 16 | library/bench/gromb-2010-limits-of-arbitrage.md | minor | W49 | na | "Empirical checks in the library" (L45) lists four notes; the library now holds at least nine, two of them opposing. |
| 17 | library/bench/hagger-2010-ego-depletion-meta-analysis.md | pass | | na | Abstract matches; later figures match the held notes and the Dang 2025 abstract. |
| 18 | library/bench/haslam-2014-meta-milgram.md | fail | W53, W30 | JC | Open full text gives the direction the note says is unknown; for legitimacy it runs against the natural reading. |
| 19 | library/bench/heemeijer-2009-expectations-feedback.md | minor | W44, W49 | na | "small student groups" (L34) after Method says group sizes are not verified; sibling's later large-group experiment absent. |
| 20 | library/bench/henrich-1998-conformist-transmission.md | fail | W52 | firm | "its abstract was not available" (L42): PubMed serves it, and it reports a direct contradiction of the model. |

## Fails

### 1. eyster-2010-naive-herding: fail, JC (W50, W52)

- Evidence. L39: "Its direction disagrees with the laboratory record", citing weizsacker-2010 and kubler-2004 only. Held `library/bench/ziegelmeyer-2010-fragility-cascades.md` (Key findings) reports that only about one third of cascades were broken, 15% after five or more matching guesses, and that stated beliefs moved further with every extra matching guess, unlike in equilibrium. That is the direction the model predicts. The note does not link it.
- Second point. L40 says the authors' own experiment was named but its results were not read. OpenAlex record W4301508684 (2018 version, found by title search) serves an abstract: 75% follow the Bayesian benchmark in single file and 25% show redundancy neglect; with four movers at a time correct anti-imitation falls to 35% and 16%, and participants would have earned more by ignoring predecessors.
- Correction. Replace L39 with: "This is a model, not a test. The laboratory record is mixed: [[weizsacker-2010-do-we-follow-others]] and [[kubler-2004-limited-depth-reasoning]] find too little weight on others; [[ziegelmeyer-2010-fragility-cascades]] finds beliefs that keep moving with each matching guess, as this model predicts." Add the 2018 abstract result at L40 with the record URL.

### 5. frye-2017-putin-popularity: fail, JC (W49, W50)

- Evidence. L43 calls [[jiang-2016-lying-or-believing]] "the main contrary case". Held `library/frontier-2020s/tannenberg-2021-autocratic-bias.md` (added 2026-12-27; 37 countries, over 228,000 respondents; shaded regime answers where rule is more autocratic) cites this note. The siblings jiang-2016, shen-2021, kuran-1991 and the claim `preference-falsification-and-sudden-cascades` all carry it. This note does not. Robinson and Tannenberg 2019 (24.5 to 26.5 points in China; OpenAlex abstract opened today) is inline in blair-2020, jiang-2016 and the claim, and absent here.
- Correction. In Replication and critique add: "[[tannenberg-2021-autocratic-bias]] reports shaded regime answers in more autocratic African countries (observational, no size in points). List experiments in China by Robinson and Tannenberg (2019, DOI 10.1177/2053168019856449, no note) put self-censorship at 24.5 to 26.5 points." Change "the main contrary case" to "one contrary case". Add [[shen-2021-self-censorship]] as agreeing evidence.

### 8. garber-1989-tulipmania: fail, JC (W50)

- Evidence. Replication and critique (L34 on) does not mention held `library/bench/french-2006-dutch-monetary-tulipmania.md` (`evidence_type: critique`). That note reviews Garber's work by name, grants his account for rare bulbs, and says it does not fit the common bulbs (Witte Croonen: a 26-fold rise, then a fall to about one twentieth, cited to Garber 1989 p. 556). The slug appears only in the generated deps line.
- Correction. Add: "[[french-2006-dutch-monetary-tulipmania]] accepts the fundamentals account for rare bulbs and disputes it for common bulbs, whose prices rose 26-fold and then fell to about one twentieth."

### 10. girard-1961-deceit-desire-novel: fail, JC (W50)

- Evidence. L35-38: "Nothing to replicate or retract" and the overlap with imitation findings "was not a prediction tested in advance". Three held notes cite this note and report direct tests: `lebreton-2012-mimetic-desires-brain` (its note calls it the first laboratory and brain-imaging test of the idea), `brohmer-2021-goal-contagion-meta` (g = 0.30; bias-corrected 0.15, interval -0.02 to 0.32; its note asks cards built on girard to cite it) and `corcoran-2020-goal-contagion-null`.
- Correction. Add: "Later laboratory tests exist. [[lebreton-2012-mimetic-desires-brain]] tested the idea directly. A meta-analysis of goal contagion, [[brohmer-2021-goal-contagion-meta]], gives g = 0.30, and 0.15 (interval -0.02 to 0.32) after bias correction. [[corcoran-2020-goal-contagion-null]] is a null."

### 18. haslam-2014-meta-milgram: fail, JC (W53, W30)

- Evidence. The note has `access: open` and was written from the abstract. L39 lists "how legitimate" the experimenter was among the predictors and says the abstract gives no direction. L48 calls the list the card's "boundary conditions as a tested list". Full text opened today at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3976349/fullTextXML. Table 5: illegitimacy B = 1.37 (SE 0.47), p = .004, so obedience was higher under the illegitimate authority (a peer). The authors call this surprising and say it may reflect collinearity; Table 4 shows no bivariate link (0.38 against 0.44, p = .42). The card `engaged-followership` (L69) uses "experimenter legitimacy" from this note as indirect support.
- Other directions, same tables: lower obedience with a non-directive experimenter (B = -2.79), inconsistent experimenters (-2.01), group pressure to disobey (-2.49), more experimenter-teacher distance (-1.14), a more intimate teacher-learner relation (-2.03) and closer proximity (linear -1.14); higher with a more indirect teacher-learner relation (2.22). Nagelkerke R-squared 0.30. Obedient: 323 of 740.
- Correction. State the directions from Table 5 and add: "Legitimacy ran against expectation: obedience was higher under the illegitimate authority (B = 1.37, p = .004), with no bivariate difference. The authors suspect collinearity." The belief limit is the authors' own (Discussion), not only Perry 2019's.
- Smaller points, not fails. "Conditions were not randomly assigned across the whole series" is the librarian's caution; the full text does not say it. Perry is on this paper and on perry-2019, and neither note sets `shares_authors_with`; the group tag `milgram-yale-data` joins nothing (milgram-1963 uses `milgram-yale`). No grade depends on it today.

### 20. henrich-1998-conformist-transmission: fail, firm (W52)

- Evidence. L42, on Wakano and Aoki 2007: "Its record was opened; its abstract was not available, so its verdict is not stated here." PubMed serves the abstract (PMID 17561216, opened today at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17561216&rettype=abstract&retmode=text). It agrees with Henrich and Boyd that reliance on social learning rises with the interval between environmental changes. On the strength of conformist bias it reports the opposite of their result and attributes the gap to too few iterations in the 1998 simulations. Conclusion: the conditions that favour heavy social learning are not those that favour strong conformist bias. OpenAlex and Crossref carry no abstract for it, so the line is true only for those two records; it names no search list.
- Knock-on. The card `conformist-transmission` L65 repeats "its verdict is not known here".
- Correction. Replace the sentence with the verdict above, citing the PubMed record. Second point, minor: "Empirical tests" lists two notes; the card also uses morgan-2012, deffner-2020, toyokawa-2019, mcelreath-2008 and molleman-2014.

## Minors

### 3. flick-2015-informed-consent-facebook (W44)
L37 "a weaker but real standard": the abstract proposes a different standard and does not rank it. Full text not opened (403 at publisher and repository, per the note; no Europe PMC copy). Correction: drop "weaker but real", or mark it as the librarian's reading.

### 9. garcimartin-2014-faster-is-slower (W49)
L48 says the group "reported the effect again" in pastor-2015; L51 says the paper moves the effect "to tested claim". The 2015 preprint (arXiv 1507.05110v1, p. 3, opened today) calls the 2014 work preliminary tests and says a robust, definitive experimental proof was still lacking. `frontier/frontier-crowd-safety-and-dynamics.md` L195 records this and declines to count two tests. The pastor-2015 note calls the 2015 paper "a first experimental confirmation". Correction: add "The group's 2015 paper describes these as preliminary tests (preprint, p. 3); the two papers are not two separate confirmations."

### 13. gonzalez-bailon-2011-protest-recruitment (W49)
`ledger/claims/social-media-lowers-protest-coordination-costs.md` L63 applies held critique st-onge-2023-nonlinear-bias to this study. The note (L37) carries only the shalizi-2011 caveat. Correction: add one sentence linking [[st-onge-2023-nonlinear-bias]]. The open full text (PMC3240992) gives 87,569 users and 581,750 messages, which the note could add.

### 16. gromb-2010-limits-of-arbitrage (W49)
L45 lists four empirical checks. The library also holds du-2018-cip-deviations (cites this note), chu-2020-causal-limits-arbitrage, muravyev-2025-anomalies-short-sale-costs, pontiff-1996, mclean-2016, jacobs-2020, griffin-2011, and the opposing hou-2020 and heath-2023 used by the claim `limits-to-arbitrage-let-mispricing-persist`. Correction: update the list or write "among others", and name the two opposing notes.

### 19. heemeijer-2009-expectations-feedback (W44, W49)
L26 says group sizes are not verified; L34 then lists "small student groups" as a limit. Neither word is in the abstract (Semantic Scholar and EconPapers opened today). The sibling hommes-2013 note records a later same-lab experiment with 21 to 32 people per market (Bao and colleagues 2019), which bears on that limit and is absent here. The line "no independent replication was confirmed" holds against the library (grep: three notes, none independent). Correction: write "group sizes not verified" in the limits, and add the 2019 large-group experiment as the sibling records it.

## Not re-opened

- flick: full text (403 per the note); "weaker" standard.
- garcimartin: 2014 full text (repository 403, not worked around); "pushes harder", "told to compete", group size.
- goldstein: "in the bathrooms" (not in the abstract).
- goetzmann-2015: the line "A journal version may exist; it was not looked up". OpenAlex title search shows only the NBER report and a RePEc copy. Stale, not false.
- frijters: publisher version; only the accepted manuscript was opened.
- hagger: Dang 2025 page-level figures (intervals, registered sample counts); the HAL copy timed out. The abstract (14 samples, 2,078, d 0.31 to 0.35, I-squared 0) and the held note agree with the unit.
- heemeijer: full text. Warwick copy reset the connection twice; the CeNDEF link is dead. Group sizes and markets stay unverified.
- henrich: full text of the 1998 paper; no abstract on Crossref, OpenAlex, Semantic Scholar or PubMed (the note's line on that is true).
- eyster: the Eyster, Rabin and Weizsacker full text; abstract only.
- girard: the book itself; editions confirmed on Open Library.

## Outside finds (no note; never fails)

- Eyster, Rabin, Weizsacker, "An Experiment on Social Mislearning" (2018 version, OpenAlex W4301508684): abstract available.
- Dasaratha and He 2021, Games and Economic Behavior, DOI 10.1016/j.geb.2021.04.004 (test of naive herding).
- Chandrasekhar, Larreguy, Xandri, NBER w21468 (naive learning in networks, lab in the field).
- Robinson and Tannenberg 2019, DOI 10.1177/2053168019856449 (inline in three notes, no note).
- Bleichrodt and L'Haridon 2023, DOI 10.1017/jdm.2023.2 (reply on loss aversion).
- Gachter, Johnson, Herrmann 2021, DOI 10.1007/s11238-021-09839-8 (loss aversion in a large sample).
- Galton, "The Ballot-Box", Nature 75(1952), 509-510, DOI 10.1038/075509f0 (his follow-up; record only).
- Hagger and Chatzisarantis 2014, DOI 10.3389/fpsyg.2014.00298 (their reply to Carter and McCullough; abstract opened).
- Cunningham and Baumeister 2016, DOI 10.3389/fpsyg.2016.01639; Baumeister and Vohs 2016, DOI 10.1177/1745691616652878 (inline in carter-2015 only).
- Wakano and Aoki 2007, DOI 10.1016/j.tpb.2007.04.003 (PubMed abstract; direct critique of Henrich and Boyd; deserves a note).
- Bao, Hennequin, Hommes, Massaro 2019, DOI 10.1016/j.jedc.2019.05.009 (inline in hommes-2013).
- Lu, Bao, Yu 2020, DOI 10.1007/s10614-020-10020-6; Bao and Hommes 2019, DOI 10.1016/j.jedc.2019.103730; Sonnemans and Tuinstra 2010, DOI 10.1016/j.joep.2010.08.005 (later positive against negative feedback experiments; records only).
- Haghani and Ronchi 2024, DOI 10.17815/cd.2024.168 (inline in helbing-2000).

## Notes for the orchestrator

- Three dependents repeat the lines that failed: `map/5-judgment-uncertainty/cultural-learning/conformist-transmission.md` L65 (Wakano and Aoki verdict "not known"), `map/2-social-influence/obedience/engaged-followership.md` L69 and `obedience-to-authority.md` L57 (legitimacy, no direction).
- `last_checked` is 2026-12-13 in flick, garber, girard, gromb, heemeijer, henrich and haslam-2014-meta-milgram.

## Second look

- Date: 2026-12-28. Second skeptic. Did not audit this part. No repo file edited except this one.
- Units ruled: 11 (6 auditor fails, 5 auditor minors).
- Rulings: confirmed-fail 6 (1 firm, 5 JC). Confirmed-minor 5. Refuted 0. Downgraded 0. Upgraded 0.
- The fail count for L3 stands at 6 of 20.
- Three of the auditor's corrections need repair before a fixer uses them: eyster (wrong slug, garbled figures), girard (two wrong statements about the held notes), garber (one bulb variety turned into all common bulbs). The repaired text is below.

Pages opened today for this look:
- OpenAlex abstracts by DOI: Eyster 2010, Ziegelmeyer 2010, Flick 2015, Frye 2017, Tannenberg 2021, Robinson and Tannenberg 2019, Garber 1989, French 2006, Garcimartin 2014, Lebreton 2012, Brohmer 2021, Gonzalez-Bailon 2011, St-Onge 2023, Gromb 2010. OpenAlex W4301508684 (Eyster, Rabin, Weizsacker, 2018 version). OpenAlex record for doi 10.2139/ssrn.2704746 (no abstract) and for Wakano and Aoki 2007 (no abstract). Crossref record for Wakano and Aoki 2007 (no abstract).
- arXiv PDF 1507.05110v1 (text layer read around the passage on printed p. 3).
- Europe PMC full text XML of PMC3976349 (Haslam 2014): Tables 3, 4, 5, 6, Results and Discussion.
- Semantic Scholar abstracts: Heemeijer 2009; Bao and colleagues 2019.
- PubMed abstract, PMID 17561216.
- Repo files: each unit note, each held note named in a finding, the claim and card lines named.

Not opened: Flick full text (publisher PDF returned 403 today, left); the Jouhki PDF (not re-opened by me; no finding rests on it); PMC3240992 (timed out once, left), so the 87,569 users and 581,750 messages are the auditor's reading, not mine.

| # | unit | auditor | ruling | firmness |
|---|---|---|---|---|
| 1 | library/bench/eyster-2010-naive-herding.md | fail, JC | confirmed-fail | JC |
| 3 | library/bench/flick-2015-informed-consent-facebook.md | minor | confirmed-minor | na |
| 5 | library/bench/frye-2017-putin-popularity.md | fail, JC | confirmed-fail | JC |
| 8 | library/bench/garber-1989-tulipmania.md | fail, JC | confirmed-fail | JC |
| 9 | library/bench/garcimartin-2014-faster-is-slower.md | minor | confirmed-minor | na |
| 10 | library/bench/girard-1961-deceit-desire-novel.md | fail, JC | confirmed-fail | JC |
| 13 | library/bench/gonzalez-bailon-2011-protest-recruitment.md | minor | confirmed-minor | na |
| 16 | library/bench/gromb-2010-limits-of-arbitrage.md | minor | confirmed-minor | na |
| 18 | library/bench/haslam-2014-meta-milgram.md | fail, JC | confirmed-fail | JC |
| 19 | library/bench/heemeijer-2009-expectations-feedback.md | minor | confirmed-minor | na |
| 20 | library/bench/henrich-1998-conformist-transmission.md | fail, firm | confirmed-fail | firm |

### 1. eyster-2010-naive-herding: confirmed-fail, JC

- Opened. Note L39 and L40. Held note ziegelmeyer-2010-fragility-cascades (Key findings, L36 to L38) and its OpenAlex abstract: about one third of cascades broken, 15% after five or more matching guesses, and beliefs that grow with each extra cascade guess, which the abstract sets against equilibrium. That note's own L41 says it sits in tension with the under-following in weizsacker-2010. So the library's laboratory record runs both ways, and L39 names one side only. The note does not link ziegelmeyer-2010.
- Second point holds in part. L40 is true for the record it names: OpenAlex returns no abstract for doi 10.2139/ssrn.2704746. A second OpenAlex record, W4301508684 (2018 version), does carry one, and it reports redundancy neglect and excess imitation. That is an outside find, not a fail by itself. It does make L39 more one-sided.
- Why JC and not firm. Ziegelmeyer 2010 does not test naive inference. Its abstract never names the model. Reading it as support is an inference.
- The auditor's correction has two errors. The slug `weizsacker-2010-do-we-follow-others` does not exist; the file is `weizsacker-2010-follow-others`. The figures "35% and 16%" are not what "correct anti-imitation falls to": the abstract gives anti-imitation 35% of the time where it is most transparent and 16% overall.
- Correction, L39: "This is a model, not a test. The laboratory record is mixed. [[weizsacker-2010-follow-others]] and [[kubler-2004-limited-depth-reasoning]] find that subjects lean too much on their own signal and follow others too little. [[ziegelmeyer-2010-fragility-cascades]] points the other way: stated beliefs moved further with every extra matching guess, unlike in equilibrium, and better-informed subjects broke only about one third of cascades. That is the direction this model predicts, but that paper does not test the model."
- Correction, L40: "A later paper by Eyster, Rabin and Weizsäcker, "An Experiment on Social Mislearning", tests the idea. The OpenAlex record of the 2015 SSRN version (doi 10.2139/ssrn.2704746) returns no abstract. The record of a 2018 version does (https://api.openalex.org/works/W4301508684, opened 2026-12-28; no note yet). Moving in single file, 75% of participants did what the equilibrium benchmark predicts, and the other 25% tended to neglect redundancy. Moving four at a time, the anti-imitation that the benchmark requires occurred 16% of the time overall and 35% where it was most transparent. Late entries were far too extreme, and participants would on average have earned more by ignoring their predecessors. Abstract only; the full text was not read."
- Twin to check after the fix: `ledger/claims/rational-herding-and-fragile-cascades.md` L39 cites this note for the 2021 test only.

### 3. flick-2015-informed-consent-facebook: confirmed-minor

- Opened. Note L37 and the OpenAlex abstract. The abstract proposes a shift from the medical model of consent to a waiver of normative expectations and calls the shift reasonable. It does not rank the two standards. "Weaker" is the note's word. The publisher PDF returned 403 today and was left. No opened page contradicts the word, so this is an unsupported detail word (W44), not a wrong fact.
- Correction, L37: "For platform research, the author suggests moving from the medical model of consent to a different standard, a waiver of normative expectations, and calls that shift reasonable. The abstract does not say whether the new standard is weaker."

### 5. frye-2017-putin-popularity: confirmed-fail, JC

- Opened. Note L43. Held note tannenberg-2021-autocratic-bias: L78 links this note; its abstract (OpenAlex) gives more than 228,000 respondents in 37 African countries and a bias on trust, approval and corruption questions in more autocratic countries. Sibling notes jiang-2016 (L46), kuran-1991 (L46), shen-2021 (L45), the claim and the card `preference-falsification` (L74) all carry it. This note does not. Robinson and Tannenberg 2019 abstract (OpenAlex): four list experiments in a web survey in China, 24.5 to 26.5 percentage points. It is inline in blair-2020 (L44) and jiang-2016 (L48).
- The defect is real: "the main contrary case" is behind the library. JC is right: Tannenberg 2021 is not a critique of this paper, and no sentence here is wrong about Russia.
- Correction, replace the last sentence of L43 with: "[[jiang-2016-lying-or-believing]] is one contrary case, from one Chinese city. A second held one is cross-national: [[tannenberg-2021-autocratic-bias]] (over 228,000 respondents in 37 African countries, observational) finds that in more autocratic countries people who believed the government had ordered the survey gave more favourable answers on trust, approval and corruption. It gives no size in percentage points. List experiments in a web survey in China put self-censorship of regime support at 24.5 to 26.5 percentage points (Robinson and Tannenberg 2019, Research & Politics, DOI 10.1177/2053168019856449, abstract read on OpenAlex, no note yet; it shares an author with the Tannenberg note). [[shen-2021-self-censorship]] points this note's way on one measure: across countries it mostly finds no extra skipping of regime questions."

### 8. garber-1989-tulipmania: confirmed-fail, JC

- Opened. Note L34 to L35. Held note french-2006-dutch-monetary-tulipmania (`evidence_type: critique`; Method and Key findings) and its OpenAlex record, which carries the article's opening: it names Garber, grants his account for rare bulbs, says it does not explain the Witte Croonen bulb, and cites Garber 1989, p. 556 for a 26-fold rise in January 1637 and a fall to one twentieth of the peak a week later. The garber note's body never links french-2006.
- JC is right. The note already says the last month in common bulbs stays a possible bubble (L31), which is this paper's own abstract. The omission is a held critique by name, not a reversed fact.
- The auditor's correction widens the figures from one variety to "common bulbs" and drops the second-hand route.
- Correction, add to Replication and critique: "[[french-2006-dutch-monetary-tulipmania]] reviews this account by name. It grants the supply-and-demand reading for rare bulbs and says it leaves one common bulb, Witte Croonen, unexplained. French cites this paper (p. 556) for a 26-fold rise in that bulb's price in January 1637 and a fall to one twentieth of the peak a week later; that page was not opened for this note. He points to Dutch monetary conditions instead. That is an argued position, and only the opening of his article was read."

### 9. garcimartin-2014-faster-is-slower: confirmed-minor

- Opened. Note L48 and L51. OpenAlex abstract of the 2014 paper: every Thesis, Method and Key findings line holds. arXiv 1507.05110v1: the sentence that calls reference 17 (this paper) preliminary tests and says a robust and definitive experimental proof was lacking sits on printed p. 3; the paper then states its first goal as an experimental proof for humans. `frontier/frontier-crowd-safety-and-dynamics.md` L195 records this.
- Minor is right. The note already says the 2015 paper is the same lab and not an independent confirmation, and it ends at "contested". No stated fact is wrong. The missing clause changes the weight of one paper, not the bottom line.
- The auditor's second clause says more than any opened page: no page says whether the 2015 runs with people are new drills.
- Correction, L48, after the pastor-2015 sentence: "That 2015 paper calls the tests in this one preliminary and says a robust experimental proof was still lacking (preprint, arXiv 1507.05110v1, p. 3). No opened page says whether its runs with people are new drills or this paper's, so the two papers are not counted as two separate tests." L51: change "to tested claim" to "to a claim with a first, preliminary test in people".

### 10. girard-1961-deceit-desire-novel: confirmed-fail, JC

- Opened. Note L35 to L38 and L41. Held note lebreton-2012-mimetic-desires-brain: its Thesis (L30) links this note and calls the paper the first laboratory and brain-imaging test of the idea. Its OpenAlex abstract: objects were rated more desirable once seen as another agent's goal; the abstract uses the term mimetic desires and does not name Girard. Held note brohmer-2021-goal-contagion-meta: L48 asks cards built on this note to cite it; OpenAlex abstract gives 48 effects, 4,751 participants, g = 0.30 (0.21 to 0.40), selection model 0.15 (-0.02 to 0.32). The card `mimetic-desire` lists all three notes in `sources`.
- The defect is real: the note says the testable core "must be supported by experimental work" and names none, while two held notes that link it supply that work.
- Two statements in the auditor's finding are wrong. Corcoran-2020 does not cite this note (grep: no match; the generated line lists only brohmer-2021 and lebreton-2012). The brohmer note (L45) says goal contagion is a cousin of Girard's claim and not a direct test. Only lebreton-2012 is described as a test of the idea.
- Correction. L35: "Nothing to replicate or retract in the book itself: it is not empirical." L37: "Girard did not state the idea as a testable prediction. Later laboratory work tested its narrow core. [[lebreton-2012-mimetic-desires-brain]] found that objects were rated more desirable once seen as another agent's goal; the same lab repeated it, and no independent direct replication was found. It does not test rivalry, envy or scapegoating. The neighbouring goal-contagion literature is a cousin, not a direct test: the meta-analysis [[brohmer-2021-goal-contagion-meta]] gives g = 0.30 (95% interval 0.21 to 0.40) and 0.15 (-0.02 to 0.32) after correction for publication bias, and [[corcoran-2020-goal-contagion-null]], from the same team, is a null."

### 13. gonzalez-bailon-2011-protest-recruitment: confirmed-minor

- Opened. Note L37. OpenAlex abstract: matches the note. Claim `social-media-lowers-protest-coordination-costs` L63. Held note st-onge-2023-nonlinear-bias and its OpenAlex abstract: a model paper. Neither its note nor its abstract names this study; the note applies it to romero-2011 and state-2015. The link to this study is the claim's own step.
- Minor is right: the held critique is general, the note already carries the observational caveat through shalizi-2011, and no fact is wrong.
- Correction, add to L37: "[[st-onge-2023-nonlinear-bias]] adds a second caution, shown in a model: when settings differ in how easily things pass on and the analyst ignores that, simple spread can look like reinforcement. That paper does not name this study; the caution applies to any reading of observed exposure patterns as complex contagion, this one included." The user and message counts should be added only by someone who opens PMC3240992.

### 16. gromb-2010-limits-of-arbitrage: confirmed-minor

- Opened. Note L45 and L46. OpenAlex abstract: matches. All nine slugs the auditor names exist in `library/`. du-2018-cip-deviations links this note. The claim `limits-to-arbitrage-let-mispricing-persist` lists hou-2020 and heath-2023 as opposing (L7) and uses them against the anomaly evidence and the pilot behind chu-2020 (L68), not against this survey.
- Minor is right: a thin list in a theory survey's note. The line does not say "only", and no opposing note is a critique of the survey.
- Correction, L45: "Empirical checks in the library, among others: [[mitchell-2002-limited-arbitrage]], [[dejong-2009-dual-listed-arbitrage]], [[lamont-2003-carve-outs]], [[brunnermeier-2004-hedge-funds-bubble]], [[du-2018-cip-deviations]], [[chu-2020-causal-limits-arbitrage]], [[pontiff-1996-costly-arbitrage]], [[mclean-2016-academic-research-predictability]], [[jacobs-2020-anomalies-across-globe]], [[muravyev-2025-anomalies-short-sale-costs]], [[griffin-2011-tech-bubble]]. The claim [[limits-to-arbitrage-let-mispricing-persist]] weighs them." L46: "Counter-evidence: [[battalio-2006-options-bubble]] on the short-sale channel. The claim also sets [[hou-2020-replicating-anomalies]] against the anomaly evidence and [[heath-2023-reusing-natural-experiments]] against the pilot behind the causal test."

### 18. haslam-2014-meta-milgram: confirmed-fail, JC

- Opened. Note L38 to L39, L45, L48. Europe PMC full text of PMC3976349. Table 5: illegitimacy B = 1.37 (SE 0.47), Wald 8.50, p = .004; the text says positive B means higher obedience. Results: the authors call it surprising and say it might reflect collinearity. Table 4: 0.38 where illegitimacy is coded 1 against 0.44, chi-square 0.65, p = .420. Discussion: the finding "may be unreliable" but runs against the expectation that more legitimate authorities get more obedience. The code marks two conditions where a confederate peer takes the experimenter's role. Every other direction the auditor lists matches Table 5 (non-directiveness -2.79, inconsistency -2.01, group pressure to disobey -2.49, distance -1.14, intimacy -2.03, indirectness 2.22, proximity linear -1.14). Nagelkerke R-squared 0.30 and 323 of 740 are in Results. The belief limit is in the authors' own Discussion.
- The defect is real (W53): an `access: open` note written from the abstract, a full text that gives every direction, and one direction that reverses the natural reading of "how legitimate". The card `engaged-followership` L69 names "experimenter legitimacy" as indirectly relevant support on that reading.
- JC, not firm: no sentence in the note states a direction, and L38 says the abstract gives none. It sits at the firm end of JC.
- The auditor's correction is right. Exact text for Key findings, replacing L38 to L42: "Eight of the 14 coded properties predicted going to 450 volts in a logistic regression (Table 5; Nagelkerke R-squared 0.30). Obedience was lower with a non-directive experimenter (B = -2.79), inconsistent experimenters (-2.01), group pressure to disobey (-2.49), more distance between experimenter and teacher (-1.14), a more intimate teacher-learner relation (-2.03) and closer teacher-learner proximity (linear term -1.14). It was higher with a more indirect teacher-learner relation (2.22). Legitimacy ran against expectation: obedience was higher where a peer held the authority role (illegitimacy B = 1.37, p = .004). The two-way comparison shows no difference (0.38 against 0.44, p = .42, Table 4). The authors call the result surprising, suspect collinearity among the predictors and say it may be unreliable." Add "323 of 740" to L37. In L45, say the belief limit is also the authors' own (Discussion). In L48, change "as a tested list" to "as a list of coded predictors with their directions; the legitimacy result is unstable". Method: replace "Abstract read on OpenAlex" with the Europe PMC route.
- After the fix (W30), carry it to `map/2-social-influence/obedience/engaged-followership.md` L69, `map/2-social-influence/obedience/obedience-to-authority.md` L57 and `ledger/claims/automatic-obedience.md` L57, which all say the abstract gives no direction.

### 19. heemeijer-2009-expectations-feedback: confirmed-minor

- Opened. Note L26 and L34. Semantic Scholar abstract (OpenAlex has none): it names laboratory experiments and gives no group size and no word on who took part. So "small" and "student" rest on no opened page, and L26 itself says group sizes are not verified. Semantic Scholar abstract of Bao and colleagues 2019: markets of 21 to 32 participants, large bubbles in six of seven. The hommes-2013 note (L42) carries it; it has no note of its own.
- Minor is right: no opened page contradicts the two words, and the 2019 experiment is an inline outside study, not a held note.
- Correction, L34: replace "small student groups" with "laboratory groups whose size and make-up are not verified here". Add: "On group size, a later experiment from the same laboratory ran positive-feedback markets of 21 to 32 people and saw large bubbles in six of seven (Bao, Hennequin, Hommes and Massaro 2019, DOI 10.1016/j.jedc.2019.05.009, abstract read on Semantic Scholar, no note; not independent)."

### 20. henrich-1998-conformist-transmission: confirmed-fail, firm

- Opened. Note L42. PubMed abstract, PMID 17561216, served today. It reports two results from a modified version of the 1998 model. Reliance on social learning rises with the interval between environmental changes and falls as environmental information gets better: the authors say this agrees with Henrich and Boyd. The strength of conformist bias does not rise with that interval and does not fall with information quality: the authors say this directly contradicts Henrich and Boyd. Their own Monte Carlo runs supported both. They believe the 1998 runs had too few iterations to converge. OpenAlex and Crossref return no abstract for this DOI, as the auditor says.
- The absence line names no search list and is false today, and what it hides is a direct contradiction of the note's subject. Firm.
- Correction, replace "Its record was opened; its abstract was not available, so its verdict is not stated here." with: "Its abstract was read on PubMed (PMID 17561216, https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17561216&rettype=abstract&retmode=text, opened 2026-12-28; Crossref and OpenAlex serve none). In a modified version of this model it agrees on one result: reliance on social learning rises as the environment changes less often. On the strength of conformist bias it reports the opposite of this paper's result. The authors believe the 1998 simulations ran too few iterations to converge. Their conclusion: the conditions that favour heavy social learning are not the conditions that favour a strong conformist bias. It has no note yet."
- Twin: `map/5-judgment-uncertainty/cultural-learning/conformist-transmission.md` L65 says the verdict "is not known here". It is the only other file that names the paper (grep for Wakano).
