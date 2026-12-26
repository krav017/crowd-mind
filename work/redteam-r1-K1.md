# Red-team round 1, part K1: 17 ledger claims

Skeptic, 2026-12-26. Each claim re-audited from scratch. No repo file edited except this one. No git.

## Counts

- Units: 17
- Pass: 5
- Minor: 3 (all three are judgement calls)
- Fail: 9 (3 clear, 6 judgement calls)
- Fail rate: 9 of 17 = 53%. Counting clear fails only: 3 of 17 = 18%. The 10% gate is exceeded either way.
- No grade is wrong. Every correction below keeps the grade the claim has now.
- Fails by class: W50 later or held item omitted: 5 (group-polarization, lasting-isolation, echo-chambers, false-news, spiral-of-silence). W48/W52 absence or count line that a held note answers: 4 (conformist, limits-to-arbitrage, teen mental health, bystander).

"Clear" means the defect is a sentence that a repo file or an opened record shows false or incomplete on its face. "Judgement" means the claim's sentences can be defended on a narrow reading, and the fail rests on my reading of how wide the sentence is or how material the omitted held item is.

## Table

| path | verdict | class | finding |
|---|---|---|---|
| ledger/claims/ai-dialogue-reduces-conspiracy-belief.md | pass | | All numbers match notes and abstracts re-opened; expression of concern (rescinded) and erratum on Costello 2024 are stated; one lab counted as one line. |
| ledger/claims/anomaly-returns-persist-where-arbitrage-is-costly.md | pass | | Numbers match notes; McLean, Muravyev, Chu and Hou abstracts re-opened; history matches changelog (2 rows). |
| ledger/claims/bystander-apathy.md | fail (judgement) | W48/W52 | "The field evidence against it comes from one team, covers only public conflicts on urban cameras": the library holds field evidence of help among strangers from three other teams, and two cases cite it for this mechanism. |
| ledger/claims/conformist-and-prestige-biased-learning.md | fail (clear) | W48, W49 | "Two direct tests are in the library" for prestige copying: a third is held (brand-2021, n = 397). Held majority-copying experiments that the twin card uses are also missing. |
| ledger/claims/echo-chambers-enclose-most-users.md | fail (judgement) | W50 | Cites the two Meta 2020 papers as support with no word of the held critiques (freiling-2025, bagchi-2024) that the gonzalez-bailon-2023 note says bear on it directly. |
| ledger/claims/false-news-spreads-faster-than-true.md | fail (judgement) | W50, W49 | Held mosleh-2025 (about 11 million posts, seven platforms, sample not picked by fact-checkers) bears on the claim's sampling limit and its up-to-solid test; two frontier twins use it; the claim does not. |
| ledger/claims/group-polarization-in-deliberation.md | fail (clear) | W50 | Says of luskin-2002 that its abstract "reports no polarization test" and stops there; the same team's direct test, luskin-2022 (2,601 group-issue pairs, no routine polarization), is held and is the twin card's lead counter-evidence. |
| ledger/claims/influencers-start-cascades.md | minor (judgement) | W44 | Calls kim-2015 "registered" twice; true, but the timing of registration against the intervention is not stated. The grade does not lean on it. |
| ledger/claims/lasting-isolation-residue.md | fail (clear) | W50 | Uses sun-2023 as counter-evidence with no mention of the BMJ correction of 19 November 2025 that Crossref flags and the note records as unread. Held youth meta-analysis madigan-2023 is also outside the six-note search. |
| ledger/claims/limits-to-arbitrage-let-mispricing-persist.md | fail (judgement) | W48 | "That half of the claim rests on the model" and "Nothing found shows that noise traders open the gaps": the library holds data tests of the noise-trader model (lee-1991, baker-2006, replication leong-2025) and a claim on them. |
| ledger/claims/nonviolent-campaigns-succeed-more-often.md | pass | | Numbers match; Anisin and Dworschak abstracts re-opened and say what the claim says. |
| ledger/claims/social-media-harms-teen-mental-health.md | fail (judgement) | W48 | "no meta-analysis ... in the library supports harm": two held meta-analyses tagged with this topic point in the harm direction (nguyen-2025, tang-2026). They are correlational; the claim should say so, not say none exists. |
| ledger/claims/spiral-of-silence.md | fail (judgement) | W50, W49 | Held critique scheufele-2000, which its own note calls the critique source for the card, is absent from the claim; the twin card cites it twice. |
| ledger/claims/the-8-second-attention-span.md | pass | | Statements match notes; Andrzejewski abstract re-opened (287 samples, 21,291, 32 countries, 1990 to 2021). |
| ledger/claims/the-group-mind.md | minor (judgement) | W50 | Reopening test names "a meta-analysis that reversed postmes-1998"; held chu-2026 (80 studies, r = .463, read by its authors as support for deindividuation theory) is not mentioned. It does not meet the test, so one sentence is enough. |
| ledger/claims/two-systems-fast-and-slow.md | minor (judgement) | W48 | Statement 3 is said to be tested by one design in the lists; held finucane-2000 Study 1 is a second time-pressure test, in the predicted direction, and is not mentioned. |
| ledger/claims/unstructured-like-minded-talk-polarizes.md | pass | | All Hobolt figures, including the footnoted paired test (1.97 and -3.2), confirmed in the open full text; history matches changelog. |

Checks that every unit passed: all `supporting` and `opposing` slugs exist and are `verified: true`; every "What would change the grade" names a checkable test; `grade_history` agrees with `ledger/changelog.md` (rows exist for every grade change; claims with a seed grade only have no row, which is consistent). No claim in this part is `solid`, so no solid count was needed. `python3 tools/wording_check.py --offline --cross` over the 17 files: 3 hits, all in lasting-isolation-residue, all number phrases ("about one tenth of a standard deviation", a date range); not W54.

## Failed units

### 1. conformist-and-prestige-biased-learning (fail, clear, W48 and W49)

Evidence.
- Claim, line 34: "Two direct tests are in the library", then atkisson-2012 and brand-2020.
- `library/*/brand-2021-domain-specific-prestige.md` is held, `verified: true`, `status: verified`. Record re-opened: https://api.openalex.org/works/doi:10.1371/journal.pone.0255346 (Brand, Mesoudi, Morgan; PLoS ONE 2021; online experiment, n = 397; participants preferred same-topic prestige cues, and preferred cross-topic prestige cues to random player IDs).
- Twin: `map/5-judgment-uncertainty/cultural-learning/prestige-bias.md` speaks of three experiments.
- Majority copying: the claim lists three experiments. The library also holds `deffner-2020-dynamic-social-learning` (preregistered, 237 participants, conformist learning; abstract re-opened at https://api.openalex.org/works/doi:10.1098/rsos.200734; shares McElreath's group with Efferson), `toyokawa-2019-wisdom-madness-crowds` (shares Laland with Morgan), `mcelreath-2008-payoff-frequency-strategies` and `molleman-2014-learning-strategy-differences`. The twin card `conformist-transmission.md` uses deffner-2020 and toyokawa-2019.

Correction.
- Line 34: "Three direct tests are in the library", add brand-2021 with n = 397 and its result, and state that Mesoudi co-wrote all three and Morgan two, so they are one group.
- Add brand-2021 to `supporting`. Add one sentence each for deffner-2020 and toyokawa-2019 with their author overlaps (not independent of the listed experiments), and add them to `supporting`.
- Line 43 ("the group that ran the first two tests") becomes "the first three tests".
- Grade stays `contested`: still no replication by another team, no meta-analysis, no large preregistered study, and the critiques stand.

### 2. group-polarization-in-deliberation (fail, clear, W50)

Evidence.
- Claim, line 45: "[[luskin-2002-considered-opinions]] shows opinion change through learning in mixed groups. Its abstract reports no polarization test."
- `library/frontier-2020s/luskin-2022-deliberative-distortions.md` is held and verified. Abstract re-opened: https://api.openalex.org/works/doi:10.1017/s0007123421000168 (Luskin, Sood, Fishkin, Hahn; 2,601 group-issue pairs in 21 Deliberative Polls; no routine or strong polarization; faint moderation). The note says it is "The strongest counter-evidence for the group polarization card".
- Twin: `map/2-social-influence/group-decisions/group-polarization.md`, line 84, uses it.
- Also held and uncited: `sieber-2019-processing-effort`, `moscovici-1969-group-polarizer` (both in the card's `sources`).

Correction.
- After the luskin-2002 sentence add: the same team later ran the test on 2,601 group-issue pairs from 21 Deliberative Polls and found no routine polarization and slight moderation ([[luskin-2022-deliberative-distortions]], abstract only). The groups are mixed and moderated, so this limits the claim and does not contradict it. The authors created the method; with fishkin-2021 and luskin-2002 it is one unit (`independence_group: deliberative-polling`).
- Add luskin-2022 to `opposing`.
- Grade stays `contested`.
- Absence lines tried today and still true: the Isenberg abstract is cut off after "21 pu" on OpenAlex (https://api.openalex.org/works/doi:10.1037/0022-3514.50.6.1141) and absent on Crossref; Myers and Lamm 1976 has no abstract on OpenAlex.

### 3. lasting-isolation-residue (fail, clear, W50; second point judgement, W52)

Evidence.
- Claim, line 69: sun-2023 "pooled 134 cohorts and found little or no average change", plus the three-study line. No mention of a correction.
- Crossref, opened today: https://api.crossref.org/works/10.1136/bmj-2022-074224 lists `updated-by` 10.1136/bmj.r2427, type correction, dated 2025-11-19. https://api.crossref.org/works/10.1136/bmj.r2427 is that notice (no abstract).
- `library/*/sun-2023-mental-health-134-cohorts.md`, line 63: the notice text could not be read, "What the correction changes is therefore not verified", and the note's numbers are those of the 2023 version.
- Second point (judgement). The claim scopes its absence lines to "the six notes cited". The library holds `madigan-2023-youth-depression-anxiety-meta` (53 cohorts, 12 countries, youth depression up by 0.26, girls 0.32; abstract re-opened at https://api.openalex.org/works/doi:10.1001/jamapediatrics.2023.0846), which bears on "concentration in some cohorts". The twin `frontier/frontier-pandemic-collective-behaviour.md`, lines 288 and 309, uses it, with prati-2021 and salanti-2024.

Correction.
- Line 69: add "A BMJ correction to this paper was published on 19 November 2025 (doi 10.1136/bmj.r2427). Its text is unread, so the figures here are those of the 2023 version (note, Replication and critique)."
- Cohort hints: add madigan-2023 with its figures and its limit (pre-post cohorts cannot separate the pandemic from the normal rise with age; data end in 2022), add it to `supporting`, and widen the searched lists to name it.
- Grade stays `hypothesis`; the proposed test is still untested.

### 4. bystander-apathy (fail, judgement, W48/W52)

Evidence.
- Claim, "Not dead" paragraph: "the field evidence against it comes from one team, covers only public conflicts on urban cameras, and has no independent replication."
- Held, verified, from other teams: `drury-2009-london-bombings` (more than 90 survivors and 56 witnesses; mutual help common, selfish acts rare; Drury, Cocking, Reicher), `drury-2009-everyone-for-themselves` (11 emergencies), `dezecache-2021-mass-shooting` (32 Bataclan survivors, French team, supportive acts frequent), `choi-2025-itaewon-bystander-cpr` (19 of 22 pre-ambulance resuscitations by bystanders; 228 bystander attempts on video).
- The repo itself uses them for this point: `cases/physical/london-bombings-2005.md`, line 73 (mechanism bystander-intervention) and line 115 (links this claim); `cases/physical/itaewon-crush-2022.md`, line 82.
- Twin drift: the card `map/2-social-influence/group-decisions/bystander-intervention.md` cites `kassin-2017-killing-kitty-genovese` (bystanders caught the killer); the claim does not.
- Why judgement: the sentence may have meant the camera evidence only, and none of the held studies counts events with no help, so the claim's down-to-dead test is still unmet.
- Everything else checked and right: Fischer (105 effect sizes, more than 7,700, g = -0.35), Liebst (764, 81), Philpot (219, 9 of 10) re-opened on OpenAlex; Levine is an author of all three opposing sources (author fields read).

Correction.
- Rewrite to: "the camera evidence against it comes from one team and has no independent replication. Other teams report help among strangers in dangerous emergencies ([[drury-2009-london-bombings]], [[dezecache-2021-mass-shooting]], [[choi-2025-itaewon-bystander-cpr]]), but from survivor accounts or one event's videos, with no count of events in which nobody helped."
- Add those three to `opposing`; add the kassin-2017 line to the Genovese sentence. Note that liebst-2019 (supporting) and philpot-2020 (opposing) are one team.
- Grade stays `contested`.

### 5. echo-chambers-enclose-most-users (fail, judgement, W50)

Evidence.
- Claim, line 55: gonzalez-bailon-2023 "found high ideological segregation in news on Facebook"; nyhan-2023 "found like-minded sources supply the majority of what Facebook users see"; "The two Meta papers count as one source." No caveat on measurement.
- `library/core-50/gonzalez-bailon-2023-ideological-segregation.md`, line 62: three criticisms; "Two points bear on this paper directly", the misinformation label and the user ideology scores both come from Meta and "cannot be rechecked from outside".
- Held notes: `freiling-2025-industry-control-reply` (names both papers), `bagchi-2024-algorithms-curb-misinformation`, `thorp-2024-context-matters`.
- Why judgement: the critiques weaken the supporting side of a claim that already leans toward dead, so the claim's conclusion is not at risk.
- Numbers re-opened and right: Guess (nearly 65%, roughly 50%), Eady (51%), Flaxman (50,000), Dubois (2,000), Terren (55 studies).

Correction.
- After "count as one source" add: "Both rest on Meta's own classifiers for user ideology, which outsiders cannot audit ([[freiling-2025-industry-control-reply]]; gonzalez-bailon note, Replication and critique)."
- Grade stays `contested`.

### 6. false-news-spreads-faster-than-true (fail, judgement, W50 and W49)

Evidence.
- Claim: "No independent replication of it is in the library. Three later studies limit it." Up-to-solid test, line 34: a replication "using stories sampled without regard to whether a fact-checker picked them".
- Held, verified: `mosleh-2025-news-quality-seven-platforms`. Abstract re-opened: https://api.openalex.org/works/doi:10.1073/pnas.2425739122 (all posts with news links on seven platforms in January 2024, over 10 million; within user, lower-quality news posts drew more engagement on every platform; higher-quality news far more prevalent). It rates domains, not items, and measures engagement, not cascades.
- Twins that use it on this question: `frontier/hypothesis-fact-check-selection-spread-gap.md`, lines 95 and 110; `frontier/frontier-misinformation-and-correction.md`.
- Also held: `prollochs-2021-emotions-rumors`, same cascade set as Vosoughi (`independence_group: twitter-factchecked-cascades-2006-2017`), so not independent.
- Why judgement: mosleh-2025 is not a replication or critique of the 2018 study, and the claim's own sentences stay true. It is the closest held evidence to the claim's named test.
- Right as written: Vosoughi, Juul, Drolsbach (36.62%) and Zhao abstracts re-opened; the claim already cites drolsbach-2023 and cinelli-2020, the known twin of the vosoughi note.

Correction.
- Add a fourth paragraph: unselected data. State the mosleh-2025 result, that it is a small within-user edge for low-quality sources, and its two limits (sources not stories; engagement not reach). Say it does not meet the up-to-solid test. Add one clause that prollochs-2021 reuses the 2018 data.
- List mosleh-2025 in `supporting` with that limit stated.
- Grade stays `contested`.

### 7. limits-to-arbitrage-let-mispricing-persist (fail, judgement, W48)

Evidence.
- Claim, line 55: "They do not show that noise traders opened the gaps. That half of the claim rests on the model." Line 59: "Nothing found shows that noise traders open the gaps".
- Held, verified: `lee-1991-closed-end-fund-puzzle`, line 49: "the first data test of the noise-trader model" (abstract re-opened: https://api.openalex.org/works/doi:10.1111/j.1540-6261.1991.tb03746.x; discounts move together and with small stocks held by individuals). `baker-2006-investor-sentiment`, line 54: "Empirical test of [[delong-1990-noise-trader-risk]]". `leong-2025-sentiment-replication`, typed `replication` (abstract re-opened: https://api.openalex.org/works/doi:10.1111/ecin.13290; confirms the 1963 to 2002 result and a 2002 to 2023 sample, with sign shifts over time and no effect in China under some conditions). `stambaugh-2012-short-of-it`. Rival reading: `sibley-2016-information-content-sentiment`.
- A ledger claim on this evidence exists and is not linked: `ledger/claims/investor-sentiment-predicts-returns.md`.
- Why judgement: "shows" can be read as "proves", and the sentiment evidence is itself contested. lee-1991 shares Shleifer with the theory papers.
- Right as written: Mitchell (82 cases, 30 percent), De Jong (12 companies, 1980 to 2002, almost 10%), Hou (452, 65%, 82%) re-opened.

Correction.
- Replace both absence lines with: "Data tests of the noise-trader half exist and are disputed: closed-end fund discounts ([[lee-1991-closed-end-fund-puzzle]], same group as the theory), the sentiment index ([[baker-2006-investor-sentiment]], repeated by [[leong-2025-sentiment-replication]] with unstable signs), and a rival reading that the index carries macro information ([[sibley-2016-information-content-sentiment]]). See [[investor-sentiment-predicts-returns]]."
- Grade stays `contested`.

### 8. social-media-harms-teen-mental-health (fail, judgement, W48)

Evidence.
- Claim, line 58: "no meta-analysis, replication or large preregistered study in the library supports harm".
- Held, verified, typed `meta-analysis`, both tagged "Social media and adolescent mental health": `nguyen-2025-short-form-video` (71 studies, 98,299 participants, mental health r = -0.21, pattern in youth and adult samples) and `tang-2026-short-form-video` (58 studies, 96,676; depression r = 0.24, anxiety r = 0.26; the links come mostly from problematic-use scales; routine use and anxiety r = -0.02). haidt-2026, a supporting source, cites the first as harm evidence (nguyen note, Replication and critique).
- Why judgement, and the weakest fail in this part: both are correlational, pool all ages and cover short-form video only. The nguyen note itself says it supports an association, not a causal reading. On a causal reading of "supports harm" the line is true.
- Right as written: every Ferguson, Thrul and LeMahieu line against abstracts re-opened today; the Ferguson correction (10.1037/ppm0000586, Crossref `updated-by`) is stated; "five notes" remain on the opposing side without Ferguson.
- Not stated, no grade effect: braghieri-2022 and allcott-2020 share Braghieri; Haidt co-wrote capraro-2025 (opposing); Orben is on one note each side.

Correction.
- Line 58: "Two meta-analyses in the library point toward harm, [[nguyen-2025-short-form-video]] and [[tang-2026-short-form-video]]. Both pool correlations across ages for short-form video only, and the second traces the links to problematic-use scales, not time spent. They do not carry a causal, population-scale claim about adolescents. No replication or large preregistered study supports harm."
- Grade stays `contested`: real evidence on both sides.

### 9. spiral-of-silence (fail, judgement, W50 and W49)

Evidence.
- Claim lists and body: no mention of `scheufele-2000-spiral-of-silence-review`.
- That note (held, verified): "This paper is itself the main conceptual critique of the research built on [[noelle-neumann-1984-spiral-of-silence]]" and "It is the critique source for the spiral of silence card." Abstract re-opened: https://api.openalex.org/works/doi:10.1093/ijpor/12.1.3 (different conceptualizations, inconsistent operationalizations, neglect of cultural variables).
- Twin: `map/2-social-influence/norms/spiral-of-silence-model.md`, lines 50 and 64, cites it.
- Why judgement: the critique is conceptual, dates from 2000, and the claim already grades step one as weak.
- Right as written: Matthes (66 studies, more than 27,000, r = .10, r = .34, not weaker online) re-opened. Absence line on Glynn 1997 tried today and true (no abstract on OpenAlex or Crossref).

Correction.
- Add to the limits paragraph: "A conceptual review found that studies define and measure the theory inconsistently and leave out culture ([[scheufele-2000-spiral-of-silence-review]])." Add it to `opposing`.
- Grade stays `contested`.

## Minor units

### influencers-start-cascades (minor, judgement)

- Claim, line 51: kim-2015 "is a registered cluster randomised trial". The note types it `large-preregistered`. The round's library audit reports that the registry entry was first submitted after the intervention.
- Registry record opened today: https://clinicaltrials.gov/api/v2/studies/NCT01672580 gives start date 2012-08 and first submitted 2012-08-20, primary completion 2013-10, enrolment 5,773. The registry page alone does not settle the order inside August 2012.
- The claim does not lean on the type: kim-2015 is opposing and the grade is `contested`.
- Correction: after "registered" add "(first submitted 20 August 2012, the month the trial started; not shown to be registered before the intervention)". If the note's type is changed, drop "large preregistered" from the frontmatter review lines.
- Observation, not a defect: held seeding trial `alexander-2022-seeding-urban-india` (same Christakis group) is uncited. Hinz abstract re-opened and matches the claim.

### the-group-mind (minor, judgement; fail on the strictest reading of W50)

- Claim, line 38: "A meta-analysis that reversed [[postmes-1998-deindividuation]] and showed general loss of control in groups would also reopen the claim."
- Held `chu-2026-anonymity-cyber-aggression` (80 studies, 57,725 participants, r = .463; abstract re-opened at https://api.openalex.org/works/doi:10.1177/15248380261476605, "quantitatively support the deindividuation theory"). Its note, line 41, says it conflicts in emphasis with postmes-1998. The sibling claim `anonymity-makes-crowds-antisocial` lists it as supporting.
- It does not meet the reopening test: correlations, online only, no loss-of-control measure, group norms not coded.
- Correction: add one sentence after line 38 saying so, with the link. Grade stays `dead`.
- Observations: `mcdougall-1920-group-mind`, the book that names the claim, is held and absent from `supporting`; `waddington-2008-madness-mob` and `couch-1968-collective-behavior-stereotypes` are held and uncited.

### two-systems-fast-and-slow (minor, judgement)

- Claim, line 42: bouwmeester-2017 "is the one strong design in the lists, and it tests statement 3 for one behaviour"; line 46: "The failed prediction is one prediction."
- Held `finucane-2000-affect-heuristic`: Study 1 put judgements under time pressure and found the predicted strengthening; its note says the design "inherits the compliance problems" shown in bouwmeester-2017. Study 2 was replicated (efendic-2022).
- Correction: one sentence in the "Against" or "Why not dead" paragraph naming finucane-2000 Study 1 as a held time-pressure result in the predicted direction with the same compliance weakness. Grade stays `contested`.

## Not re-opened

Figures taken from the library note only, because the record served no abstract or the page was not tried:
- jacobs-2020: 241 anomalies, 39 markets (OpenAlex serves no abstract).
- orben-2019: at most 0.4%, 355,358 adolescents (OpenAlex record opened; it serves no abstract).
- goel-2016, stambaugh-2012, toyokawa-2019: no abstract on OpenAlex.
- heath-2023 ("about one in ten"), chu-2020 beyond its abstract, rebechi-2024 (ten waves, Figure A4), buecker-2021, hampton-2014 (1,801; 86%; 42%), the Microsoft 2015 report figures in the 8-second claim (2,000; 112), schweingruber-2005 (20 textbooks, seven myths), postmes-1998 (60 studies), Rand 2016 (67 studies, 17.3%), ross-arguedas-2022 (6 to 8%), cinelli-2021, aral-2012, watts-2007, cha-2010, lamont-2003, brunnermeier-2004, battalio-2006, du-2018, froot-1999, lehoucq-2016, pinckney-2016, chenoweth notes, haidt-2026 Exhibit M (d = 0.088), the Ferguson erratum text, the BMJ correction text (known 403; not tried again).
- Books not opened: kahneman-2011, lebon-1895, freud-1921, allport-1924, mcphail-1991, sunstein-2009, haidt-2024, noelle-neumann-1984, richerson-2004, henrich-2016.

Re-opened today and matching the claim: Costello 2024 (OpenAlex and Crossref, with both update notices), Costello 2025 preprint version 4 at Crossref (N = 2,193; the OpenAlex record still holds the earlier abstract with N = 1,297, as the note says), Costello 2026, Ballot 2026, Meyer 2024, Boissin 2025, McLean 2016, Muravyev 2025, Chu 2020, Hou 2020, Fischer 2011, Philpot 2020, Liebst 2019, Brand 2021, Watson 2021, Deffner 2020, Guess 2021, Eady 2019, Terren 2021, Flaxman 2016, Dubois 2018, Vosoughi 2018, Juul 2021, Drolsbach 2023, Zhao 2020, Mosleh 2025, Hobolt 2023 (abstract and open full text), Luskin 2022, Schkade, Strandberg and Gronlund (earlier in this audit), Hinz 2011, Bakshy 2011, Banerjee 2013, Beaman 2021, Sun 2023, Ernst 2022, Sutin 2022, Rudolph and Zacher 2023, Madigan 2023, Mitchell 2002, De Jong 2009, Lee 1991, Leong 2025, Anisin 2020, Dworschak 2023, Kadivar 2018, Thrul 2025, LeMahieu 2025, Valkenburg 2022, Bouwmeester 2017 (21 replications; -0.37 against 8.6; 65.9%; 10.37), Matthes 2018, Scheufele 2000, Andrzejewski 2023, Chu 2026, NCT01672580.

## Outside finds (W40: no library note; not fails)

All were already named in the claims as lacking a note. Listed so the librarian can add them:
- Watson and colleagues 2021, Games, doi 10.3390/g12040089 (conformist claim).
- Zhao and colleagues 2020, EPJ Data Science, doi 10.1140/epjds/s13688-020-00224-z (false-news claim).
- Hinz and colleagues 2011, Journal of Marketing, doi 10.1509/jm.10.0088 (influencers claim).
- Dworschak 2023, Comparative Politics, doi 10.5129/001041523x16745900727169 (nonviolence claim).
- Rudolph and Zacher 2023, doi 10.1111/spc3.12742 (isolation claim).
- Rand 2016 meta-analysis and De Neys 2023 (two-systems claim).
- Rausch and Haidt commentary, doi 10.1037/ppm0000662 (teen claim).
- New in this audit: the ClinicalTrials.gov dates for NCT01672580 (start 2012-08, first submitted 2012-08-20), which belong in the kim-2015 note.

## Notes for the gate

- Library notes cited by these claims that read `status: draft` with `verified: true` (the known open item, not counted): heath-2023, henrich-2001, gonzalez-bailon-2023, gronlund-2015, goel-2016, kadivar-2018, haidt-2024, haidt-2026, hampton-2014, glynn-1997, kassin-2017.
- Pattern: every fail is a claim that fell behind the library. In six of the nine a twin card, case or frontier file already uses the missing note. A mechanical check would catch most: for each claim, list library notes that link one of its sources, or share its topic tag, and are not in its lists.
- A note defect seen in passing, outside this part: `postmes-1998-deindividuation` says no updated meta-analysis was found, while chu-2026 is held.
