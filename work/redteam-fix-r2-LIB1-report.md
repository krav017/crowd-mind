# Red-team round 2, fix part LIB1: owner's report (librarian, 2026-12-30)

All 15 listed files changed, all under `library/bench/`. 10 fails and 5 minors repaired. No grade, `evidence_type` or `independence_group` touched. "OpenAlex" below means the abstract rebuilt from the API record.

## Per unit

| note | what changed | source opened today |
|---|---|---|
| `bakshy-2015-ideologically-diverse-news` (minor) | the two 2023 studies described separately: one observational, one experiment with no measurable attitude effect | OpenAlex 10.1126/science.ade7138, 10.1038/s41586-023-06297-w |
| `barbera-2019-who-leads-who-follows` (fail) | samples and media accounts, media lead every group, very little response to the general public, descriptive only; map line and thesis limited to politicians | full text PMC7672368 by NCBI efetch: Data, Table 1, "The Role of the Media", Figure 6, Discussion |
| `carpenter-2014-elm-argument-quality-meta` (minor) | Kitchen credited with its abstract only; circularity marked as our reading | OpenAlex 10.1108/EJM-12-2011-0776 |
| `christakis-2013-social-contagion-theory` (fail) | three comments and the rejoinder added | PubMed 22711416, 23341079, 23341080, 23341081; OpenAlex 10.1002/sim.5698 |
| `cuddy-2018-postural-feedback-p-curve` (minor) | outdated line on a planned claim deleted | `ledger/claims/power-posing.md` exists |
| `diener-1976-halloween-deindividuation` (minor) | "most cited" removed | OpenAlex counts: 331 here |
| `douglas-2017-psychology-conspiracy-theories` (fail) | `costello-2024-ai-conspiracy-dialogues` added, with its limit and correction history | OpenAlex and Crossref 10.1126/science.adq1814 (reference list holds 10.1177/0963721417718261) |
| `elliott-1993-football-stadia-disasters` (minor) | pointer for an event list now `feliciani-2023-crowd-accident-trends` | held notes; OpenAlex 10.1016/j.ssci.2023.106174 |
| `eyster-2010-naive-herding` (fail) | mixed laboratory record; `ziegelmeyer-2010-fragility-cascades` linked; results of the authors' own experiment | OpenAlex 10.1007/s10683-009-9232-x, 10.1257/aer.100.5.2340, W4301508684 |
| `frye-2017-putin-popularity` (fail) | "main contrary case" corrected; `tannenberg-2021-autocratic-bias`, `shen-2021-self-censorship` and the China list experiments added; map line limited to this country | OpenAlex 10.1080/13510347.2021.1981867, 10.1177/2053168019856449, 10.1017/s0007123419000735 |
| `garber-1989-tulipmania` (fail) | `french-2006-dutch-monetary-tulipmania` added; one bulb, figures second-hand | OpenAlex 10.1007/s12113-006-1000-6 (opening text) |
| `girard-1961-deceit-desire-novel` (fail) | `lebreton-2012-mimetic-desires-brain`, `brohmer-2021-goal-contagion-meta`, `corcoran-2020-goal-contagion-null` added with limits | OpenAlex abstracts of all three |
| `haslam-2014-meta-milgram` (fail) | direction and B of all eight predictors, unstable legitimacy result, 323 of 740, authors' own belief limit | full text PMC3976349 by NCBI efetch: Results, Tables 4 and 5, Discussion |
| `henrich-1998-conformist-transmission` (fail) | the Wakano and Aoki verdict stated | PubMed 17561216 |
| `jussim-2015-stereotype-accuracy` (fail) | shared run removed; the rational-use line states a dispute without an answer | Crossref 10.1017/s0140525x15002307; OpenAlex 10.1177/0963721415605257 |

Europe PMC answered 500 (server error) for the Haslam full text on three tries. The same article was read through the NCBI efetch API, so the note gives that address.

## Declined or narrowed

- `garber-1989`: the auditor's "common bulbs" rose 26-fold. French gives the figures for one bulb, Witte Croonen, only.
- `girard-1961`: the auditor's "three held notes report direct tests". Only `lebreton-2012` tests the idea; the `brohmer-2021` note calls goal contagion a cousin.
- `eyster-2010`: the auditor's 35% and 16% are one treatment (35% where most transparent, 16% overall). Slug is `weizsacker-2010-follow-others`.
- `barbera-2019`: "supports the media effect" is too strong for a model the authors call descriptive. Written as "consistent with".
- `christakis-2013`: "invited" comments is on no opened page. Left out.
- `henrich-1998`: longer "Empirical tests" list not added. It was outside the finding and the second look dropped it.
- `diener-1976`, minor: the sentence on no direct replication is true as dated and scoped. Left alone.

## Twins for other owners

1. `map/7-media-digital-crowds/propaganda-agenda-framing/agenda-setting.md:56`: says the study tests politicians, not newsrooms. **Wrong.** It also analysed 36 news outlets, and shifts in media attention predicted every group's later attention more than the reverse (descriptive model).
2. `map/5-judgment-uncertainty/cultural-learning/conformist-transmission.md:65`: says the Wakano and Aoki verdict is not known. **Wrong now.** It agrees on reliance on social learning and contradicts the 1998 result on the strength of conformist bias (PubMed 17561216).
3. `map/2-social-influence/persuasion/elaboration-likelihood-model.md:69`: credits the pretest and circularity point to `kitchen-2014-elm-review-critique`. **Not in its abstract**, which only asks for a clearer conception of argument quality.
4. `map/2-social-influence/obedience/engaged-followership.md:69`: lists experimenter legitimacy as indirect support. **Runs the other way**: obedience was higher under the peer authority (B = 1.37, p = .004), no simple difference, authors call it possibly unreliable.
5. `map/2-social-influence/obedience/obedience-to-authority.md:57` and `ledger/claims/automatic-obedience.md:57`: say the abstract gives no direction. True of the abstract, but the note now has every direction from the full text.
6. `map/1-foundations-history/modern-turn/deindividuation-and-side.md:91`: "No replication was found" has no scope. The note says no direct replication in OpenAlex searches on 2026-12-13; two close 1979 studies exist (below).

Not wrong, but the media result is missing: `map/1-foundations-history/mass-society-propaganda/lippmann-pseudo-environment.md:55`, `library/bench/luo-2018-agenda-setting-meta.md:52`, `library/bench/king-2017-news-media-public-expression.md:55`.

## Outside finds (no note; for HANDOFF.md)

- Miller and Rowold 1979 (10.2466/pr0.1979.44.2.422): 24 of 39 masked and 7 of 19 unmasked children broke the rule, p < .10. Beaman, Klentz, Diener and Svanum 1979 (10.1037/0022-3514.37.10.1835). Both OpenAlex.
- Eyster, Rabin and Weizsäcker 2018 (OpenAlex W4301508684); Angrisani and colleagues 2021 (10.1257/mic.20180394).
- Wakano and Aoki 2007 (10.1016/j.tpb.2007.04.003).
- Robinson and Tannenberg 2019 (10.1177/2053168019856449).
- Wasserman, Thomas and VanderWeele 2013 and the rejoinder (10.1002/sim.5483, .5551, .5653, .5698).
- Credé 2019 (10.15626/mp.2019.1723) and Elkjær 2020 (10.1177/1745691620919358), named by the auditor, not opened here.

## Grade doubts

None that I can show. For the skeptic to weigh: the re-analysis in twin 2 contradicts the founding model of card `conformist-transmission`; it has no note, so it cannot carry weight in the grade.

## Checks

`tools/validate.py`: 0 errors. `wording_check.py --offline`, own and cross: 0 prose hits on these files. A separate 7-token comparison with every page opened today: only addresses, DOIs and the figure string "24.5 to 26.5 percentage points".

## Second key (skeptic, 2026-12-30)

15 files checked against the records, abstracts and two full texts re-opened today, and against the held notes the changes cite: 13 pass, 1 minor, 1 fail. The owner's declined corrections are upheld.

| note | verdict | finding |
|---|---|---|
| `bakshy-2015`, `barbera-2019`, `carpenter-2014`, `cuddy-2018`, `diener-1976`, `douglas-2017`, `elliott-1993`, `eyster-2010`, `frye-2017`, `garber-1989`, `haslam-2014-meta-milgram`, `henrich-1998`, `jussim-2015` | pass | every new sentence matches its source |
| `christakis-2013-social-contagion-theory` | minor, fixed in place | the bracket "record only" on the rejoinder was not right: OpenAlex serves its opening text (10.1002/sim.5698). It now says so |
| `girard-1961-deceit-desire-novel` | **fail**, left `draft` | the new line on `corcoran-2020-goal-contagion-null` says it "found no effect in three experiments". Only one of the three (Study 2) tested whether people take up the goal. Studies 1a and 1b measured goal inference, and explicit and spontaneous inference did occur. The rest of the change matches the notes |

**Correction for `girard-1961`** (Replication and critique, goal-contagion bullet, last sentence): "[corcoran-2020 link], from an overlapping team, ran three experiments (840 students). Participants inferred the other person's goal, but in the one study that measured pursuit (Study 2) they did not take it up." Source: OpenAlex abstract of 10.1080/23743603.2020.1767502; full text PMC7909217, Study 2 and Discussion; the held note, Method.

**Twins.** The owner's twins 1 to 6 are confirmed at their lines. One more: `map/1-foundations-history/classical-crowd-theory/tarde-imitation.md:54` says three experiments with 840 students found no goal contagion. Same correction: one of the three tested it.

**Grades.** No grade is touched by these changes.

**Checks.** `wording_check.py --offline --cross` on the 15 files: 0 prose hits.

**Second check of `girard-1961` (2026-12-30).** The owner rewrote the `corcoran-2020` sentence. It now gives three experiments and 840 students, inference on explicit and spontaneous measures, and no uptake in Study 2, the one study that measured pursuit. This matches the abstract and the full text. Verdict: pass, signed. Final count for LIB1: 14 pass, 1 minor, 0 fail.
