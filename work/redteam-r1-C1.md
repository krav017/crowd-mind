# Red-team round 1, part C1: 14 model cards

- Date: 2026-12-26. Agent: skeptic. No repo file edited except this one.
- Units: 14. Pass: 2. Minor: 6. Fail: 6. **Fail rate: 6 of 14 (42.9%).**
- Three of the six fails are clear: pluralistic-ignorance, collective-fear, moral-outrage. Three are judgement calls and are marked: freud-leader-identification, simple-versus-complex-contagion, threshold-models. **Without the judgement calls: 3 of 14 (21.4%).**
- Fails by class: W50 later or contrary item held in the library and missing from the card 5; W48 false absence line 1. In four of the six (pluralistic-ignorance, collective-fear, moral-outrage, simple-versus-complex-contagion) the linked ledger claim already carries the item and the card does not: W49 twin drift.
- Two of the six minors are judgement calls that a stricter reading would fail: ellul-total-propaganda (a 7-token run at the exact limit) and schelling-tipping (an omitted critique that its authors later withdrew). With those two the count would be 8 of 14.
- All 14 audited. Every card was read in full. All 99 cited library notes were opened (107 citations). 68 abstracts were re-opened today (OpenAlex by DOI for 64, PubMed for 4), plus one full text on PMC and one Crossref record for update notices.

## How three rules were applied

- **W50 (held item missing from the card).** Fail when all three hold: (a) a held note says the item opposes, conflicts with or answers a study the card uses as evidence; (b) the item bears on the card's own Claim sentence; (c) the card's Best counter-evidence does not carry the point in any form. Clear when the card also has a sentence that the item makes false ("only", "one", "without source notes"). Judgement when the item is a contrary empirical study and no card sentence is literally false (the rule used in part L1 for centola-2007). Minor when the omitted item supports the card, was withdrawn, or touches a secondary point.
- **W54 (wording).** `wording_check.py --offline --cross` over the 14 files: 3 prose hits, 4 exempt runs, 0 long quotes. Each hit is judged below. None is a clear copied run.
- **Known open item, not counted.** 12 cited notes with file names g to k read `status: draft` with `verified: true` (haslam-2020, huang-2016, hollander-2017, haslam-2012, gigerenzer-2004, jordan-2016, golec-de-zavala-2009, granovetter-1978, gonzalez-bailon-2011, henrich-2001, kahneman-1979, gal-2018). Every source in every `sources` list is `verified: true`. No broken link. Every grade label beside a link equals the linked file's grade. No buy or sell instruction found.

## Table

| # | card | verdict | class | judgement | finding |
|---|---|---|---|---|---|
| 1 | `map/1-foundations-history/classical-crowd-theory/freud-leader-identification.md` | **fail** | W50 | yes | Counter-evidence cites the charisma critique and the Hitler-speech null. Two held items that answer them are missing: antonakis-2021 (own note) and the 1896 Bryan study (in the selb note). |
| 2 | `map/1-foundations-history/mass-society-propaganda/ellul-total-propaganda.md` | minor | W54 borderline, W50-adjacent | yes | 7-token run shared with the Voigtlander abstract. shen-2025, which its note sets against huang-2018, is not mentioned. |
| 3 | `map/1-foundations-history/modern-turn/deindividuation-and-side.md` | pass | | | All numbers match the notes and the abstracts. The 11-note search line re-run: holds. |
| 4 | `map/2-social-influence/norms/pluralistic-ignorance.md` | **fail** | W50, W49 | no | "The one clear success of correction ... in a single study" and "a direct test in the climate domain failed": the cited andre-2024 note holds a second, positive climate test. The ledger claim carries it; the card does not. |
| 5 | `map/2-social-influence/obedience/engaged-followership.md` | minor | W50-adjacent, wording | | The critics' 2018 rejoinder, held in the hollander note, is missing. 8-token stock phrase in the Claim. Outside find: an independent preregistered test with a null. |
| 6 | `map/3-emotion-identity/collective-emotion/collective-fear.md` | **fail** | W48 | no | "Large maritime datasets, without source notes": both notes exist, verified since 2026-12-13, and the ledger claim lists them as opposing. |
| 7 | `map/3-emotion-identity/collective-emotion/moral-outrage.md` | **fail** | W50, W49 | no | "The spread result has only a same-lab replication and an unresolved independent critique": candia-2026 and rebasso-2026, independent teams, are held and named in the cited brady-2025 note and the ledger claim. |
| 8 | `map/3-emotion-identity/identity/collective-narcissism.md` | minor | W50-adjacent | | The in-house 2022 meta-analytic review, held in the golec note, is not mentioned. It supports the card. |
| 9 | `map/4-collective-dynamics/networks/simple-versus-complex-contagion.md` | **fail** | W50 | yes | aral-2017 (1.1 million runners; the count-of-friends effect does not hold up) is held, conflicts with centola-2010 by its own note, and is cited by the ledger claim. The card omits it. |
| 10 | `map/4-collective-dynamics/thresholds-tipping/schelling-tipping.md` | minor | W50-adjacent | yes | The Bruch and Mare test of the model's preference rule, held in both Schelling notes, is missing. Its authors withdrew the main result in 2009, so the omission does not tilt the card. |
| 11 | `map/4-collective-dynamics/thresholds-tipping/threshold-models.md` | **fail** | W50 | yes | Best counter-evidence has no empirical study against a count-based threshold. Two are held: ugander-2012 (named as a qualification in the cited centola-2010 note) and aral-2017. |
| 12 | `map/5-judgment-uncertainty/forecasting-mimesis/mimetic-desire.md` | minor | W50-adjacent | | "Less predictable" is stated twice from the Music Lab; the held critique van-de-rijt-2019 is not mentioned. Secondary point for this card. |
| 13 | `map/5-judgment-uncertainty/heuristics-prospect/loss-aversion-model.md` | pass | | | All coefficients, intervals and sample sizes match the notes and the abstracts. |
| 14 | `map/5-judgment-uncertainty/heuristics-prospect/prospect-theory.md` | minor | missing link | | The Greater Manchester study is called "described in that note"; it has its own verified note, ivandic-2024, which the card does not link. Grade solid confirmed. |

## Failed units

### 4. pluralistic-ignorance: fail (W50, W49), clear

- Card, Boundary conditions, line 55: "In the sources here, the one clear success of correction was a one-off choice, in a single study."
- Card, Best counter-evidence, line 71: "A direct test in the climate domain failed."
- Evidence in the repo. `library/frontier-2020s/andre-2024-climate-action-support.md`, a source of this card, Replication and critique: "Two later tests of correction point in different directions. The same team reports that correcting norm misperceptions in a United States experiment raised willingness to act (Andre et al., Review of Economics and Statistics, DOI 10.1162/rest_a_01468 ...)". The card reports only the null one (Geiger 2025).
- Evidence on an opened page. https://api.openalex.org/works/doi:10.1162/rest_a_01468, abstract: correcting the misperceptions in an experiment raised willingness to act against climate change and support for climate policies; pro-climate donations are the behavioural measure. https://api.openalex.org/works/doi:10.1177/09567976251335585 (Geiger): 11 countries, n = 3,653, consensus information largely ineffective, apart from a slight rise in willingness to voice a pro-climate opinion.
- Twin drift. `ledger/claims/pluralistic-ignorance-is-common-and-correctable.md` lines 43 to 45 state both tests. The card twin was not carried.
- Correction, line 55: "In the sources here, correction clearly worked twice, both times for a one-off choice: the Saudi job-search sign-up, and a United States experiment by the Andre team in which correcting norm misperceptions raised willingness to act against climate change and support for climate policies. The second has no note of its own, is logged in [[andre-2024-climate-action-support]] and is not independent of it. Correction has worked poorly for a repeated habit such as drinking."
- Correction, line 71: "Two direct tests in the climate domain point in different directions. In 11 countries with 3,653 adults, people underestimated pro-climate views, and telling them the true consensus was largely ineffective for climate action, apart from a slight rise in willingness to voice a pro-climate opinion. A United States experiment by the Andre team found that correction raised willingness to act. Neither has a note of its own; both are logged in [[andre-2024-climate-action-support]]."
- Grade unchanged. All other numbers match (Sparkman 6,119, 66 to 80%, 37 to 43%; Andre 125 countries, 69%; Bursztyn 434; Foxcroft 70 trials, 44,958, SMD -0.06 to -0.21).

### 6. collective-fear: fail (W48), clear

- Card, Best counter-evidence, line 71: "The ledger records large maritime datasets, without source notes, in which crew survived more often than passengers."
- Evidence. `library/bench/elinder-2012-maritime-disasters.md` and `library/bench/frey-2010-titanic-lusitania.md` exist, `verified: true`, `verified_on: 2026-12-13`, `status: verified`. `ledger/claims/mass-panic-in-disasters-is-rare.md` lists both as opposing and says at line 30: "The maritime studies have notes". `library/bench/quarantelli-1954-panic.md`, a source of this card, links elinder-2012.
- Opened today: https://api.openalex.org/works/doi:10.1073/pnas.1207156109 (18 disasters, over 15,000 people; crew survive at a higher rate than passengers, women at a lower rate than men) and https://api.openalex.org/works/doi:10.1073/pnas.0911303107 (selfish behaviour dominated on the Lusitania, which sank in 18 min).
- Correction, line 71: "Large maritime datasets limit the cooperation story. [[elinder-2012-maritime-disasters]]: 18 disasters, over 15,000 people; crew survived at a higher rate than passengers and women at a lower rate than men. [[frey-2010-titanic-lusitania]]: selfish behaviour dominated on the Lusitania, which sank in 18 minutes. Both measure who lived, not what people did." Add both slugs to `sources`.
- Everything else matches (Tannenbaum 127 articles, 248 samples, 27,372, d = 0.29; Garcia 62,114; Dezecache 32; the Gigerenzer dispute; the Kok critique).

### 7. moral-outrage: fail (W50, W49), clear

- Card, Evidence, line 52: "The spread result has only a same-lab replication and an unresolved independent critique."
- Card, Evidence, line 48: the per-word ratios 1.17 and 1.13 are given with no limit on a per-word reading.
- Evidence in the repo. `library/frontier-2020s/brady-2025-moral-contagion-replication.md`, a source of this card, Replication and critique: "[[candia-2026-moral-saturation]], from a different team, finds that engagement falls when moral words are too densely packed, which limits a simple per-word reading." The candia note: "partly opposes the per-word reading". `library/frontier-2020s/rebasso-2026-moral-content-selection.md`: three preregistered studies by an independent team; participants did not select moral-emotional content. Both notes verified 2026-12-13. `ledger/claims/moral-outgroup-content-spreads-further.md`, which the card names, lists candia-2026 under supporting and opposing and links rebasso-2026.
- Opened today. PubMed PMID 42686956 (Candia): 1,621,147 observations, Twitter, Reddit and 8chan; moral loading positively associated with engagement; given loading, moral density negatively associated; engagement peaked at density 0.30. https://api.openalex.org/works/doi:10.1080/10584609.2026.2715701 (Rebasso): three preregistered studies, United States, 2022 and 2023; no active selection of moral-emotional content.
- Correction, line 48, add: "An independent team found a ceiling: across 1,621,147 observations on three platforms, engagement rose with a post's overall moral relevance and fell when moral words were packed densely, with a peak at a density of 0.30. The per-word ratio is not a straight line. [[candia-2026-moral-saturation]]"
- Correction, Best counter-evidence, add: "Demand side: in three preregistered studies by an independent team, participants did not choose moral-emotional content over neutral or emotional content. Sample sizes not verified. [[rebasso-2026-moral-content-selection]]"
- Correction, line 52: "The spread result has a same-lab replication, an unresolved independent critique, and one independent observational study that supports a moral-relevance effect and opposes a per-word reading."
- Second finding in the same unit (judgement). Mechanism step 6 and line 77 ("A false norm forms: people believe their side is angrier than it is and match it") rest on brady-2023. The held registered report `brady-2026-redesigning-algorithms-norms` (typed large-preregistered, 2,000 enrolled) reports that heavier exposure to toxic and outrage content made people rate toxic posting as less acceptable, and did not detectably change their own engagement with it. Add one line under How it fails or Best counter-evidence, with the note's caveat that it is the same first author.
- All other numbers match (849,266; 27 studies, 5 labs, 4,821,006; 1.13, 1.06 to 1.20; 7,331 users, 12.7 million tweets, 240; 3,377 in six experiments).

### 1. freud-leader-identification: fail (W50), judgement

- Card, Best counter-evidence, line 54: the van Knippenberg and Sitkin critique of charisma research is given as the state of the "modern attempt to measure the leader's personal hold". Line 55 and the Real example: the Selb and Munzert null.
- Evidence in the repo. `library/bench/van-knippenberg-2013-charisma-critique.md`, a source of this card: "[[antonakis-2021-charismatic-speech]] answers the measurement objection with experiments that vary the speech itself". `library/bench/selb-2018-hitler-speeches.md`, a source of this card: "A study with a similar design reaches a different result in another setting: Buggle and Vlachos (2022 ...) about one percentage point". The card carries neither. Its Claim says modern leadership evidence "points to shared group identity instead".
- Opened today. https://api.openalex.org/works/doi:10.1287/mnsc.2021.4219: output about 17% higher after a charismatic speech in a field experiment; public good contributions up by as much as 19% in the laboratory; the effect varies with social context. https://api.openalex.org/works/doi:10.1093/ej/ueac056: Bryan's campaign visits raised his vote share by about one percentage point.
- Why judgement. Neither item tests Freud's mechanism, and the grade dead does not move. The fail is for a counter-evidence section that reports the critique and the null and leaves out the two held items that answer them.
- Correction, after line 54: "[[antonakis-2021-charismatic-speech]] answers the measurement objection by varying the speech itself: workers given a charismatic speech produced about 17% more, and laboratory contributions rose by up to 19%. The authors say the effect depends on the social setting, and the note records mixed later tests. It shows that delivery moves short-run effort. It does not test a libidinal tie." Add the slug to `sources`.
- Correction, line 55, add: "The source note records a same-design study of the one-sided 1896 Bryan tour that found about one percentage point per visit; it has no note yet."
- All numbers match (k = 128, N = 32,834; 35 studies, N = 6,678, r = .49, .60, .35; five elections).

### 9. simple-versus-complex-contagion: fail (W50), judgement

- Card, Evidence, line 73: "Reinforcement has support from several teams." Best counter-evidence lists Eckles, Wan, Ugander and Weng. No item reports a failed test of the count of adopting contacts for a costly behaviour.
- Evidence in the repo. `library/bench/aral-2017-exercise-contagion.md` (verified 2026-12-13): "The count of active friends, the complex contagion measure, does not hold up"; "It conflicts with the prediction in [[centola-2010-online-network-experiment]]"; "This is the best causal test of reinforcement for a costly, repeated behaviour, and the simple count of sources fails it." `ledger/claims/complex-contagion.md` line 28 cites it. No file under `map/` cites it.
- Opened today. https://api.openalex.org/works/doi:10.1038/ncomms14753, abstract: about 1.1 million people, over 350 million km, 5 years; the embeddedness and structural diversity theories explain the influence effects, "the Complex Contagion theory does not".
- Why judgement. The omitted item is a contrary empirical study, not a formal reply, and no card sentence is literally false.
- Correction, Best counter-evidence, add: "[[aral-2017-exercise-contagion]]: natural experiment on about 1.1 million runners over 5 years, with weather as the instrument. Running spread between friends. The number of running friends predicted influence alone, and the link vanished and turned negative once structural diversity was held fixed. The abstract says complex contagion theory does not explain the effects; the main text calls its evidence mixed. One fitness tracker; a costly, repeated behaviour." Add the slug to `sources`. Line 73: "Reinforcement has support from several teams for cheap, one-off acts, and one large study of a costly habit against the count of sources."
- All other statements match (Lee about 4 million; Wan 5% and 22%; State about 3 million).

### 11. threshold-models: fail (W50), judgement

- Card, Claim: joining depends on how many others have joined. Evidence, line 36, uses centola-2010 for adoption after several neighbours. Best counter-evidence, lines 42 to 45: two simulation papers and two design limits. No empirical study against a count-based threshold.
- Evidence in the repo. `library/bench/centola-2010-online-network-experiment.md`, a source of this card: "Qualifications: [[ugander-2012-structural-diversity]] finds that the number of separate social contexts matters more than the count of adopting contacts". The ugander note: "The result contradicts the standard assumption that adoption probability rises steadily with the number of affected contacts." The aral-2017 note, as in unit 9.
- Opened today. https://api.openalex.org/works/doi:10.1073/pnas.1116502109: once structural diversity is controlled, the size of the contact neighbourhood is generally a negative predictor of joining. Aral 2017 as above.
- Why judgement. The sibling card carries Ugander and this card links the sibling. Read on its own, as the brief requires, the card has no empirical counter-evidence although the library holds two studies.
- Correction, Best counter-evidence, add: "Two large observational studies cut against a plain count of adopting contacts. [[ugander-2012-structural-diversity]]: in the growth of Facebook, the chance of joining tracked the number of separate clusters among a person's contacts; with that held fixed, more contacts usually went with a lower chance. [[aral-2017-exercise-contagion]]: among about 1.1 million runners, the count of running friends stopped predicting influence once structural diversity was held fixed. A threshold may count social circles, not people." Add both slugs to `sources`.
- Absence lines tried and they hold: no note typed replication, meta-analysis or large-preregistered tests the threshold model (library grep, 4 typed notes mention thresholds, none a test); no ledger claim covers the model.

## Minor units

### 2. ellul-total-propaganda: minor (judgement)

- W54 borderline. Line 55: "People who grew up under the Nazi regime held more anti-Semitic views decades later." The run "who grew up under the Nazi regime" (7 tokens) is in the Voigtlander abstract (https://api.openalex.org/works/doi:10.1073/pnas.1414822112). It is at the exact limit, holds a proper name and reads as a common phrase. Counted minor. If every 7-token single-source run counts, this is a fail. Correction: "People raised under the regime held more anti-Semitic views decades later."
- W50-adjacent. `library/frontier-2020s/shen-2025-forced-selective-propaganda.md` says: "[[huang-2018-hard-propaganda]] found that crude propaganda can lower opinion of the regime; this study finds a gain, concentrated in reluctant readers" (six surveys in China, 5,165 pooled). The card's Huang bullet says "One experiment in one country". Shen's articles were ordinary state-media pieces, not labelled crude, so the contrast is partial. Suggested addition to the Huang bullet: "A later study in China found that ordinary state-media articles raised pro-regime attitudes when reading was forced and not when it was chosen. [[shen-2025-forced-selective-propaganda]]"
- All numbers match the abstracts opened (1996 and 2006; 2 to 3 times; 2004 to 2010; about 51,000 and 10%; 40 plus 9 experiments).

### 5. engaged-followership: minor

- Line 69 gives the Haslam and Reicher reply to Hollander and Turowetz. The hollander note also records that the critics replied again in 2018 (doi 10.1111/bjso.12252, text not opened). Add: "The critics answered again in the same journal in 2018; that text was not opened."
- Wording. Claim, line 40: "to the extent that they identify with the" (8 tokens) matches the full text of haslam-2019-rethinking-cruelty, which the card does not link. Seven of the eight tokens are function words and the phrase is the stock statement of the model. Judged a common phrase. Suggested rewording: "People carry out harmful or unpleasant instructions more readily the more they identify with the authority".
- All numbers match (21 conditions, N = 740, eight factors; 91 interviews; four studies, three preregistered).

### 8. collective-narcissism: minor

- `library/bench/golec-de-zavala-2009-collective-narcissism.md` records a 2022 review led by the founding author with meta-analytic evidence for the conspiracy link (doi 10.1016/j.copsyc.2022.101360, no note, no pooled number in the abstract). The card says at line 49 "No independent meta-analysis is in the library", which is true, and does not mention the in-house one. Add to the grade paragraph: "An in-house 2022 review reports meta-analytic support for the conspiracy link; it has no note and gives no pooled number in its abstract."
- Numbers match (950; 56 countries, 50,757; N = 481). "No ledger claim exists yet": true.

### 10. schelling-tipping: minor (judgement)

- Both Schelling notes the card cites record the Bruch and Mare 2006 test of the model's preference rule and the 2009 comment. The card names none of it. Opened today: the authors' 2009 reply, PMC4214614 (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4214614&retmode=xml). They report an error in their code, state that their 2006 findings for continuous functions were wrong, and accept that realistic preferences can give high segregation. So the omitted challenge no longer stands and the card's line "mild preferences are sufficient for strong sorting" is right. Counted minor for that reason. Under the letter of W50 it is a fail.
- Suggested addition to Boundary conditions, written from the opened reply: "A 2006 simulation study argued that only step-shaped preferences give high segregation. A 2009 comment disputed it, and in their reply the authors reported a code error and accepted that realistic, smooth preferences can also give high segregation ([[bruch-2006-neighborhood-choice]])." The bruch note itself still says "disputed" (part L1, unit 15).
- Numbers match (1970 to 2000; 5% to 20%; the Easterly quote is 4 words, one quote). Absence lines hold: no note for the Swedish study; no ledger claim on neighbourhood tipping.

### 12. mimetic-desire: minor

- Lines 60 and 79 say twice that visible download counts made success "less predictable". `library/bench/van-de-rijt-2019-self-correcting.md` is "the strongest opposing source for the unpredictability claim" and the salganik note names it as the main critique. The card uses the Music Lab only for step 3, so this is a secondary point. Add to the Real example: "A later reanalysis argues that such gaps between popularity and quality usually close when enough choices accumulate ([[van-de-rijt-2019-self-correcting]])."
- Numbers match (48 effects, 4,751; g = 0.30, 0.21 to 0.40; g = 0.15, -0.02 to 0.32; 840; 14,341). Grade hypothesis has its proposed test. Absence lines hold: no library note tests rivalry or the scapegoat thesis; no ledger claim.

### 14. prospect-theory: minor

- Real example, line 82: "A later study from Greater Manchester, described in that note". That study has its own note, `library/frontier-2020s/ivandic-2024-football-alcohol-domestic-abuse.md` (`verified: true`, `status: verified`). Replace "described in that note" with a link, [[ivandic-2024-football-alcohol-domestic-abuse]], and add the slug to `sources`.
- Grade solid confirmed in independent units: kahneman-1979 (primary study) and ruggeri-2020 (typed `replication`, no shared authors, no shared independence group). Abstract opened on PubMed, PMID 32424259: n = 4,098, 19 countries, 13 languages, 94% of items, 12 of 13 contrasts. Crossref shows no update notice. The solid grade is scoped away from the loss-weighting step, and both linked files are contested as the card says.

## Types the grades lean on, confirmed from the notes

| note | `evidence_type` | independence |
|---|---|---|
| ruggeri-2020-prospect-theory-replication | replication | none shared with kahneman-1979 |
| brady-2025-moral-contagion-replication | replication | same lab as the original; the card says so |
| fatfouta-2021-collective-narcissism-replication | replication | independent team; a failed one |
| steffens-2021, barreto-2017 | meta-analysis | both inside the theory's tradition; the card says so |
| postmes-1998, huang-2016, chu-2026 | meta-analysis | Postmes by the model's authors; the card says so |
| brown-2024, walasek-2024 | meta-analysis | separate teams |
| wulff-2018 | meta-analysis | shares Hertwig with hertwig-2004; the card says "one voice" |
| brohmer-2021 | meta-analysis | same team as corcoran-2020; the card says so |
| tannenbaum-2015, foxcroft-2015, kalla-2018, bursztyn-2022 | meta-analysis | bursztyn-2022 shares its first author with bursztyn-2020; the note says so, the card does not lean on it for the grade |

No card in this part is graded solid on sources that share authors.

## Not re-opened

- Ellul card, Mechanism steps 1 to 6: the Wikipedia article on the book. The Wikipedia API answered with a rate-limit notice for automated clients. Not worked around.
- Zimbardo 1969, Johnson and Downing 1979, Diener 1976: no abstract anywhere; the notes mark the designs second-hand, and so does the card.
- Huang and Li 2016 full text (0.16, 0.33, 0.22, 0.10, 23 correlations, 2,042, pp. 405 to 412): taken from the note; PDF not re-opened.
- Fatfouta 2021 and Eckles 2024: no abstract on OpenAlex or Crossref today; card lines compared with the notes only.
- Hechler and Kessler 2018 (Batson bullet): still no abstract on OpenAlex or Crossref, so the card's "result was not read" line stands.
- Candia 2026 publisher page returned 503; the abstract was opened on PubMed instead.
- Freud 1921 (Gutenberg text), Haslam 2020 (book), Girard 1961, Schelling 1978, Tarde 1890, Mercier 2020: records and texts not re-opened; the cards give no numbers from them.
- The later tests of the charismatic-speech effect (Meslec 2020, Ernst 2021) held in the antonakis note.

## Outside finds (W40) and requests

- Le and Caspar 2026 (Cognitive, Affective, and Behavioral Neuroscience, doi 10.3758/s13415-026-01447-9). `library/frontier-2020s/birney-2022-toxic-science.md` says "no abstract available". The abstract is open on PubMed, PMID 42174339. A preregistered study with real mild shocks: identification with the experimenter did not change the rate of disobedience; it changed an implicit agency measure. This is the first independent test of the engaged followership prediction and it is a null. Librarian: write the note and correct the absence line in the birney note (W48 in that note). Theorist: then add it to the engaged-followership card, whose line "No independent replication or meta-analysis of the model is in the library" will need rewording.
- No note yet for: Geiger 2025; Andre et al., Review of Economics and Statistics; Buggle and Vlachos 2022; Kok et al. 2018; Yechiam and Zeif 2025; Bleichrodt and L'Haridon 2023. Each is described inside another note and used by a card in this part.
- Twins of the fixes above to check from the opened page (W49, W55): the `huang-2018-hard-propaganda` note does not mention shen-2025; the `centola-2010` note's list of qualifications does not include aral-2017; `map/7-media-digital-crowds/virality/virality-drivers.md` already carries candia-2026 and can serve as the wording check for the moral-outrage fix.
