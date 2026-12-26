# Red-team round 1, part M1 (mind files, playbooks, methods guides)

Skeptic, 2026-12-26. From scratch; earlier review records were not used as evidence. No repo file edited.

Counts: units 7, pass 4, minor 0, fail 3. Fail rate 3 of 7 (42.9%).
Of the 3 fails, 1 is a hard fail and 2 are judgement calls (marked JC). Fail rate without judgement calls: 1 of 7 (14.3%).

Fails by class: W48 2 (one hard, one JC), W50 with W54 1 (JC).

## Table

| unit | verdict | class | finding |
|---|---|---|---|
| `mind/01-reasoning-protocol.md` | pass | - | Every grade label, card sentence and procedure 2 line matches its target. |
| `mind/06-intervention-design.md` | pass | - | 14 lever rows match the cards' failure sections; three solid cards confirmed; pointer to unified-model section 7 right. |
| `mind/playbooks/audit-a-pop-science-claim.md` | pass | - | Grades, ledger prior (56 contested, 14 dead, 7 solid, 6 hypothesis), tool commands and worked example match. One observation below. |
| `mind/playbooks/detect-synthetic-consensus.md` | fail (JC) | W48, W49 | "The nearest tests are two experiments ... neither varied the number of fake accounts": the hypothesis file counts five, and two held experiments used planted bots, varied their number, one of them in the field. |
| `mind/playbooks/explain-a-market-move.md` | pass | - | Worked example matches `cases/markets/gamestop-2021.md` line by line, with the 19 January limit (SEC p. 28, note 78). SEC PDF not re-opened (403). |
| `methods/computational-social-science.md` | fail | W48 | Section 3: "That reading is untested" and "the presence of an algorithm does not" are answered by two held notes, gauthier-2026-x-feed-algorithm and stray-2026-prosocial-ranking-challenge. Three smaller defects with it. |
| `methods/forecasting.md` | fail (JC) | W50, W54 | Training bullet omits the one outside randomized test the library holds (katsagounos-2021, headline null). A 10-token run from the Grossmann abstract sits in a frontmatter record. |

## Failed units

### 1. `methods/computational-social-science.md`: fail (hard), W48

**F1, section 3, line 75.** The file says: "One Meta study switched the ranking algorithm off, and the others removed reshares or cut like-minded content. None found attitude change. The two sets fit if hostile content matters and the presence of an algorithm does not. That reading is untested."

Evidence that this is false today:

- `library/frontier-2020s/gauthier-2026-x-feed-algorithm.md` (verified: true), Key findings: an independent team switched X's ranked feed on and off for about 7 weeks, 4,965 users. Switching it on raised a combined index of policy and current-event views by 0.12 s.d. (95% CI 0.04 to 0.21), toward conservative positions. Switching it off had no comparable effect. Affective polarization did not move either way. Abstract re-fetched today at https://api.openalex.org/works/doi:10.1038/s41586-026-10098-2 (200, not retracted): it says the same.
- `library/frontier-2020s/stray-2026-prosocial-ranking-challenge.md` (verified: true), Key findings: a months-long reranking test on three platforms, 9,386 analysed, affective polarization down 0.03 s.d. Same line of evidence as Piccardi.
- The piccardi-2025-feed-reranking note, Replication and critique, already names the X experiment. The card `engagement-ranking` and the claim `algorithms-drive-polarization`, both linked from this paragraph, hold both studies. `grep gauthier methods/ mind/` returns nothing.

So the presence of a ranker has been tested by a second team. It left the gap in feeling unchanged and did move opinions. "Does not matter" is half right and "untested" is wrong.

Exact correction (replace the two sentences after "None found attitude change."):

> A second, independent team tested the presence of a ranker on X. 4,965 active US users were paid to stay on the ranked or the time-ordered feed for about 7 weeks in 2023. Neither switch significantly changed affective polarization. Switching the ranked feed on moved policy and current-event views toward conservative positions by 0.12 s.d. (95% CI 0.04 to 0.21); switching it off had no comparable effect ([[gauthier-2026-x-feed-algorithm]], Key findings). A months-long reranking test on three platforms lowered an affective polarization index by 0.03 s.d.; it shares authors and method with the Piccardi study and counts with it as one line ([[stray-2026-prosocial-ranking-challenge]], preprint). So on feeling toward the other side, the content reranked moved the outcome a little and the presence of a ranker did not, in two teams' data. On issue opinions, the presence of a ranker did matter in one experiment. No held study varies both in one design.

Also add the X experiment to section 2, design 3 (independent audit), beside Piccardi.

**F2, section 3, same paragraph (W50, JC).** The paragraph leans on guess-2023-feed-algorithms for "None found attitude change". Its note records two Science errata (2024-12-05, doi 10.1126/science.adu8261; 2026-03-19, doi 10.1126/science.aeh2575), texts not opened. Both records confirmed today at api.crossref.org as corrections to 10.1126/science.abp9364; neither serves an abstract. The ledger lowered `time-ordered-feed-leaves-affective-polarization-unchanged` to contested today for that reason. Correction: add one sentence, "Science published two errata for the feed paper; their texts were not opened, so what they change is not verified (note, Replication and critique)."

**F3, section 1, line 44 (source does not support, JC).** "Connected people act alike for three reasons: influence, similar people linking up, and shared outside events. [[shalizi-2011-homophily-contagion]] shows that observation alone cannot in general separate them." The Shalizi abstract (re-fetched at https://api.openalex.org/works/doi:10.1177/0049124111404820) names homophily, contagion and the causal effect of a person's own covariates. Shared outside events are not in it; they come from goldenberg-2020-digital-emotion-contagion (Key findings). Correction: "... and shared outside events ([[goldenberg-2020-digital-emotion-contagion]]). [[shalizi-2011-homophily-contagion]] shows that observation alone cannot in general separate influence from homophily or from the effect of each person's own traits."

**F4, section 4, line 86 (W44, minor).** "found verified accounts far more visible than bots". Note and abstract (re-fetched at https://api.openalex.org/works/doi:10.1073/pnas.2013443118) say "significantly more visible", and add that bots drew more attention than ordinary human accounts. Correction: "significantly more visible than bots ...; bots still drew more attention than ordinary human accounts."

**F5, section 3, line 77 (W52, minor).** "[[kramer-2014-facebook-emotional-contagion]] is the only randomized test." The card says "in the library". Add "in the library". Library grep for emotional contagion found no second randomized feed test, so the scoped line holds.

Checked and right: 208 million users; 300% to 700%; nearly 2 million accounts; 1,256 participants, 10 days, about 2 points; 23,377 users, one third, eight outcomes; 3 months and 6 weeks; the PNAS letter; 1% and 80%; about 20% and 1.13; the Kross, Verma, Panger, Allcott 2015, Juul, Drolsbach and Bollen lines; "No third party has settled it" (candia-2026 and rebasso-2026 are held, and their notes say neither reruns the benchmark test). The API-access absence line holds (library grep: no note).

### 2. `mind/playbooks/detect-synthetic-consensus.md`: fail (JC), W48 with W49

Line 36: "The nearest tests are two experiments, each run in one sitting. ... Neither was an attack in the field, and neither varied the number of fake accounts."

Both statements are true of the two studies named (go-2026, lewandowsky-2019). The count and the two limits mislead against what the repository holds:

- `frontier/hypothesis-synthetic-majority-perception.md`, What is already tested: "Five experiments come near this claim", ye-2021 among them.
- `library/frontier-2020s/ye-2021-inertia-trend-seeking.md`, Method and Key findings: 2, 3 or 4 committed bots in groups of 12 people (17%, 25%, 33%). Regular players all switched at some round in 16 of 20 groups: 6 of 7, 4 of 6, 6 of 7, so no rise with the number of bots. This did vary the number of planted accounts.
- `library/bench/monsted-2017-twitter-bots.md`, Method: coordinated bots on real Twitter users, a field experiment in which sharing rose with the number of sources. Abstract re-fetched at https://api.openalex.org/works/doi:10.1371/journal.pone.0184148. `frontier/review.md` section 6, Suspected, lists both.

Why a judgement call: "nearest" is a judgement word, and neither held experiment measures opinion or perceived majority. A reader of the playbook still learns that no held experiment with planted accounts varied their number or ran in the field, and both are held.

Exact correction (replace the sentence "Neither was an attack in the field, and neither varied the number of fake accounts."):

> Neither was an attack in the field, and neither varied the number of fake accounts. Two other held experiments did plant bots and vary their number, with outcomes other than opinion. In a paid coordination game, 2, 3 or 4 committed bots in groups of 12 led the regular players to switch in 16 of 20 groups, with no rise as bots were added ([[ye-2021-inertia-trend-seeking]], Key findings). In a Twitter field experiment, sharing rose with the number of bot sources ([[monsted-2017-twitter-bots]], Method). Neither measured what people believed or what they thought the majority believed.

Change "The nearest tests are two experiments" to "The nearest tests of the belief steps are two experiments".

All else checked and right: hypothesis grade; no measured swarm attack in the card's sources; troll-farms claim contested and near the bottom; untrustworthy-source claim solid with its United States scope; mass-persuasion-is-easy dead; fandoms, pile-ons, homophily, social-proof, ai-persuasion contested. Detection only; no account holder named.

### 3. `methods/forecasting.md`: fail (JC), W50 and W54

**F1, section 1, line 79 (W50, JC).** "Contested: that short training causes the skill. chang-2016 reports a gain of 6 to 11% in Brier scores. hauenstein-2024 reanalysed the same project ..." The bullet gives the in-project estimate and the reanalysis. It leaves out the only outside randomized test, which the library holds and which the chang-2016 note names under Replication and critique:

- `library/frontier-2020s/katsagounos-2021-superforecasting-reality-check.md`, Key findings (full text, section 4.3, Figs. 3 and 5): random split into two arms, one with about 20 minutes of extra training. Each arm produced 1 superforecaster. The gaps in the 10% and 25% bands were not significant on four scores. Only a whole-distribution test favoured the trained arm. The card `forecasting-and-calibration` and the claim `forecasting-skill-is-real-and-trainable` both carry it.

Why a judgement call: no sentence in the bullet is false and the grade word is right. The defect is the round's dominant one, a held null test missing from the file that summarises the evidence.

Exact correction (add to the bullet): "The one outside randomized test gave one arm about 20 minutes of extra training. Each arm produced 1 superforecaster, the gaps in the top 10% and 25% bands were not significant, and only a test on the whole score distribution favoured the trained arm ([[katsagounos-2021-superforecasting-reality-check]], Key findings, section 4.3)."

**F2, frontmatter line 68, record `skeptic_recheck_p8` (W54, JC on location).** `python3 tools/wording_check.py --offline --cross --paths methods/forecasting.md` reports 1 prose hit: 10 tokens, "social scientists forecasts were on average no more accurate than", shared with the grossmann-2023 abstract. The abstract, re-fetched at Europe PMC (query DOI:10.1038/s41562-022-01517-1), reads the same and the record follows it closely for about 20 words, with no quotation marks. It is a real copied run, in a review record and not in the body. The body sentence (line 80) is in own words. Exact correction: reword the record to "on average the scientists' teams did not beat simple statistical models or the pooled forecasts of a general-public sample".

**F3, section 1, line 80 (observation, not counted).** The Grossmann bullet omits the held reproduction report, martinovici-2026-forecasting-collaborative-reproduction: the reproducers could not run the public code in about 20 hours, the authors say it runs, outcome disputed. That note says it neither confirms nor refutes the finding, so this is not a fail. A half sentence would close it.

**F4, section 8, line 184 (observation, not counted).** "One experiment, 144 people, no replication." The lorenz-2011 note says no direct replication was located, and names a reply on the same data (farrell-2011-social-influence-letter) and a later experiment with the opposite result on accuracy (becker-2017-network-dynamics-wisdom). The ledger uses the same "no replication" words, and section 7 carries the dispute. Better: "no direct replication located; the accuracy reading is disputed (section 7)".

Checked and right: 0.29 to 0.41 and 0.49 to 0.66; 6 to 11%; 1,514 forecasts; 246 + 47 = 293; Brier arithmetic 0.94 / 3 = 0.3133; seven columns, ten bins and 0.25 against `tools/score_forecasts.py`; every grade label. Absence lines tried by library grep: no note on extremizing, none on decomposition. Section 9 claims no track record; `forecasts/log.csv` holds 12 rows, outcome and brier empty, and `forecasts/calibration.md` shows 0 resolved. Steps agree with `mind/05-forecasting-protocol.md`.

## Observations on passed units (no verdict change)

- `audit-a-pop-science-claim.md`, step 13: "would rise with a systematic, preregistered coding of emergency footage". The ledger claim records one such coding, van-der-wal-2021-incident-videos (126 videos, 107 incidents), with no panic or helping category. The line is not an absence claim. A clause naming it would help.
- `explain-a-market-move.md`, step 4: "thinly measured" names fund outflows and the margin-call gap. It does not say "one measured case", so the fault found in `05-forecasting-protocol` today is not repeated. Absence line tried: library, cases and map grep for margin call, fire sale, deleveraging and liquidation found no data study of margin calls forcing sales by leveraged holders.
- `01-reasoning-protocol.md`: `cases/README.md` ends "Current count: 41"; `tools/stats.py` counts 40 cases and `05-forecasting-protocol` says 40. Not in this unit. For the orchestrator.
- Both methods guides link source notes whose status is still `draft` (all `verified: true`): 7 in the CSS guide, 1 in the forecasting guide (validator warnings).

## Not re-opened

- SEC staff report PDF (sec.gov): HTTP 403 to the script, not pursued. The worked example's page facts (pp. 18, 20 note 60, 21, 26, 28 note 78, 29, 32-33) were checked against the case and the SEC note only.
- Texts of the two Science errata to the Meta feed paper: records only.
- Full texts behind figures in the CSS guide that the notes take from abstracts: 300% to 700% (Aral 2009), about 20% (Brady 2017), 1% and 80% (Grinberg 2019), 23,377 (Nyhan 2023). Notes opened; abstracts re-fetched only for Piccardi, Shalizi, Gauthier, Gonzalez-Bailon 2021 and Monsted.
- Himmelstein, Chang, Mandel, Mellers, Frey and Martin abstracts: notes opened, abstracts not re-fetched.

## Outside finds (W40, not fails)

- Extremizing has a published description and test: Baron, Mellers, Tetlock, Stone and Ungar 2014, Decision Analysis, doi 10.1287/deca.2014.0293 (abstract opened at OpenAlex: transformed aggregates match outcomes more closely). `methods/forecasting.md` section 7 grades extremizing a hypothesis because no note is held. The absence line is true as scoped to the library. Request to the librarian: a source note, then the modeler regrades the paragraph.

## Requests

- Modeler: fix the CSS guide (F1 to F5) and the forecasting guide (F1, F2; F3 and F4 optional).
- Theorist: fix `detect-synthetic-consensus.md` line 36.
- Librarian: note for Baron 2014; open the two Science errata if a route exists.
