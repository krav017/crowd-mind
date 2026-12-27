# R6, methods/simulation.md (modeler, owner part)

Date: 2026-12-27. BASE for linked files: 81371a7. Skeptic's diff base for this file: e38ced7 (the file had no change between the two).

Result: **changed**. `status: draft`, `reviewer_agent:` cleared, `last_checked: 2026-12-27`, one record `r6_p8`. The earlier `review:` block is kept.

## 1. Audit findings (work/redteam-r1-M1.md)

The guide was not in the M1 sample, so M1 holds no failed unit for it. Two M1 points were tried on it all the same.

| M1 point | result |
|---|---|
| Methods guides link source notes still in `draft` | Does not apply. All 21 linked source notes are `verified: true` and `status: verified`. The one draft link is `[[evidence-literacy]]`, a guide another agent is editing in this round. |
| A copied run in a frontmatter record (forecasting guide, F2) | Does not apply. `python3 tools/wording_check.py --offline --cross --paths methods/simulation.md`: 0 prose hits, 0 long quotes, before and after the edit. The `review:` block and the new `r6_p8` record hold no source wording. |

## 2. Leads

### work/r6-leads.md, section `methods/simulation.md` (5)

| lead | result | written from |
|---|---|---|
| redteam-fix-r1-LA:150, lines 32 and 88: "later disputed" should say the authors corrected it; line 80 holds | **Applied**, both lines, and line 62 with them. Section 2 now says the vignette finding stands and the 2006 simulation claim was withdrawn by its authors in 2009 after a code error. The section 4 bullet gives the comment, the reply and the one point still open. The level 3 table row now names the survey vignettes only. | `library/bench/bruch-2006-neighborhood-choice.md`, Key findings and Replication and critique; card `agent-based-models`, Evidence and Best counter-evidence |
| r2-close:38, line 87: "No study has measured individual thresholds" is wider than the card | **Applied.** Now "No held study measured individual thresholds in a real crowd beforehand". | card `threshold-models`, grade paragraph (line 41) |
| r2-sign-5to8:237, line 86: "no micro test" for the voter model still holds | **Already true, and scoped.** The sentence was unscoped ("No study shows"). It now says no held study tests the copying rule on individuals, with a search line, and names the nearest held laboratory study. | card `voter-model`, grade paragraph and Best counter-evidence; notes `fernandez-gracia-2014-voter-model-voters`, `efferson-2008-conformists-mavericks` |
| r2-sign-5to8:283, line 34: "The one human experiment in the library" is stale | **Applied.** Two held laboratory tests are named: no effect of distance in one, more use of social information with a wider gap in the other; both on estimates of quantities. | notes `chacoma-2015-opinion-experiments` and `jayles-2017-social-information`, Key findings; card `bounded-confidence-models`, Claim and Best counter-evidence |
| r2-sign-5to8:681: same line 34 | **Applied**, same change. | same |

### work/r6-o3-leads.md

No line names `methods/simulation.md`. The 14 new notes and today's grade changes touch none of the cards, claims or notes this guide links. Checked: `ledger/changelog.md` rows dated 2026-12-27 hold no linked slug; `python3 tools/validate.py | grep -i labelled` prints nothing.

## 3. The file against the repo today

### Grade labels (all equal today's grade)

`agent-based-models` contested; `threshold-models` contested; `bounded-confidence-models` contested; `voter-model` contested (label added); `schelling-tipping` contested (label added); `critical-mass`, `informational-cascades`, `simple-versus-complex-contagion` contested (covered by "All linked cards are graded contested"); `small-world-networks` solid, short paths only (card line 74 says the same); claim `the-3-5-percent-rule` dead; claim `influencers-start-cascades` contested (label added).

### Linked files that changed since 81371a7, diffs read

Cards: `agent-based-models`, `bounded-confidence-models`, `critical-mass`, `schelling-tipping`, `threshold-models`, `voter-model`, `informational-cascades`, `simple-versus-complex-contagion`, `small-world-networks`.
Claims: `influencers-start-cascades`, `the-3-5-percent-rule`.
Notes: `bruch-2006-neighborhood-choice`, `chacoma-2015-opinion-experiments`, `flache-2017-models-social-influence`, `granovetter-1978-threshold` (frontmatter only), `haghani-2019-push-shove`, `helbing-2000-escape-panic`, `schelling-1971-dynamic-models-segregation`.
Guide: `evidence-literacy` (linked as a pointer only; no sentence here depends on it).

Unchanged since 81371a7: `andreoni-2021-social-tipping`, `eckles-2024-long-ties`, `fernandez-gracia-2014-voter-model-voters`, `garcimartin-2014-faster-is-slower`, `macy-2020-predictability-paradox`, `watts-2007-influentials`, `windrum-2007-empirical-validation-abm`, `networks`. Their Thesis to Replication and critique sections were read again all the same.

### Sentences changed because a linked file changed

| place | change | source as it stands today |
|---|---|---|
| section 2, "That people follow the rule" | vignette finding stands; simulation claim withdrawn in 2009 | bruch note; `agent-based-models` Evidence |
| section 2, "Truth by repetition" | two held laboratory tests, neither supports the cut-off | `bounded-confidence-models` Claim; chacoma and jayles notes |
| section 2, last paragraph | earlier critique of physics-style opinion models linked | `agent-based-models` Best counter-evidence; sobkowicz note, Key findings |
| section 3, step 5, "Functional form" | corrected runs: step rule segregates more with mild preferences, both segregate with strong ones | bruch note, Replication and critique; `agent-based-models` Boundary conditions |
| section 4, table, level 3 | example limited to the survey vignettes | bruch note (bullet 3 not withdrawn) |
| section 4, level 2 note | scoped absence line, nearest held study | `voter-model` grade paragraph |
| section 4, level 4 note | scoped absence lines; nearest field result is indirect | `threshold-models` Evidence and grade paragraph; beaman-2021 note (200 villages; exposures not randomized) |
| section 4, rebuilt-model bullet | comment, reply, code error, open point | bruch note, Replication and critique |
| section 4, new bullet | census-tract field tests disagree | `agent-based-models` Real example; `schelling-tipping` Evidence and Best counter-evidence; card-2008 and easterly-2009 notes |
| section 4, exit paragraph | pushing condition; same-lab repeat with 95 volunteers; 2024 re-examination "the note records" | `agent-based-models` Evidence and Best counter-evidence; haghani, pastor-2015 and helbing-2000 notes |
| section 6, first bullet | field studies point both ways; claim contested | claim `influencers-start-cascades`, Why this grade |

### Four places (work/brief-carryback.md, "where the misses were")

1. `python3 tools/carryback.py --unit simulation --min-score 3`: 13 candidates, 10 inline items, 1 thin line (L86). Carried: `easterly-2009-racial-tipping-point` (7), `sobkowicz-2009-opinion-physics-reality` (5), `card-2008-tipping-segregation` (4), `pastor-2015-faster-is-slower` (3); inline: the 2009 comment and reply (through the bruch note), the 2024 re-examination of the escape paper. Not carried, see section 5.
2. Replication and critique of all 14 notes cited at base, read.
3. Sibling files: the nine cards and two claims above, read.
4. Absence and thinness lines: next section.

## 4. Absence and thinness lines tried

| line | search | result |
|---|---|---|
| "The one human experiment in the library" (old line 34) | library grep for bounded confidence, confidence bound, opinion distance, advice taking, gap or distance with opinion or estimate | **Rewritten.** Two held tests: chacoma-2015 and jayles-2017. `bailey-2022-weight-of-advice-meta` and `almaatouq-2020-adaptive-networks` do not report on distance. |
| "No study shows that individuals change votes by copying" and "no micro test" (old line 86) | library grep for voter model, voter rule, random, unbiased or proportional copying: 6 notes (fernandez-gracia-2014, holley-1975, henrich-1998, richerson-2004, sobkowicz-2009, windrum-2007), none a test on individuals | **Rewritten**, scoped to the library, search line in the text, nearest held study named. |
| "No study has measured individual thresholds in a real crowd beforehand" (old line 87) | grep of library, map branch 4, claims, frontier and cases for measured, elicited, estimated or individual thresholds | **Rewritten** to "No held study". No held note measures them; the founding paper names the measurement problem. |
| "Level 4 so far holds in built settings" (old line 87) | library grep for agent-based, agent model, simulation, fitted model, social force with forecast, out of sample, in advance; notes read in full: fernandez-gracia-2014, weng-2012, bonnasse-gahot-2018 ("no out-of-sample forecast is reported"), kim-2026 (one event, calibrated to it), zhao-2020, henein-2008 | **Rewritten**, scoped to the library with its search; beaman-2021 named as the nearest field result, indirect. |
| "Modellers have no agreed way to validate these models" (line 36) | windrum note, Key findings; flache and sobkowicz notes | **Kept.** It is the 2007 paper's own finding and the card says the same today. |
| "A review ... many theory papers and little empirical work" (line 36) | flache note, Key findings | **Kept.** |
| "One controlled experiment with 114 people never saw that. Another did." (old line 90) | library grep for faster-is-slower | **Rewritten**: the 114-person result holds for non-aggressive pushing; pastor-2015 is a same-lab repeat. 114 and 95 re-read in the haghani and pastor notes. |
| "If no data exist, the result is a hypothesis with a proposed test." (step 6) | procedure, not a claim about the literature | **Kept.** |
| "A fourth folder ... holds only a README and tests" (section 5) | `ls simulations/*/` | **Kept.** True today. |

## 5. Numbers and commands

- 96% (andreoni note, Key findings), 114 (haghani note, Method), 95 (pastor note, Method, from the preprint), 200 villages (beaman note, Method), 1970 to 2000 (card-2008 and easterly-2009 notes, Method): each re-read in its `verified: true` note.
- Section 5 against the folders today: three model folders, each with a README, one entry point and one test file; `forecast_scoring` holds a README and one test file. The six README headings in the reading order exist in all three model READMEs. The cards in the table are the cards each README lists.
- `python3 -m pytest simulations -q`: 85 passed.

## 6. Declined or not carried, with reasons

- **wan-2025-reach-reinforcement** (carryback 4): a second model on the same point as eckles-2024. The sentence in step 5 is already stated as a model result. Nice-to-have.
- **ehret-2022-group-identities-tipping**, **efferson-2019-harmful-traditions** (carryback 3): they bear on when tipping happens, not on what validation level the Andreoni model reached.
- **kim-2015-network-targeting-trial**, **aral-2012**, **bakshy-2011**, **goel-2016** (carryback 3 to 4, through watts-2007): the guide now says the field studies in the claim point both ways and gives the grade. The detail belongs to the claim.
- **helbing-2007-crowd-disasters**, **schelling-1978-micromotives** (carryback 3): no sentence of the guide depends on them.
- **The two Love Parade simulations** (zhao-2020 and the court expert's, gerlach-2021): a good example of two models giving different answers for one event. Not added; the guide already makes the point with the segregation model. Advisory only.
- Inline items without notes (Braha and de Aguiar 2017 on county votes; Carpentras 2022 on opinion change; Hinz 2011 on seeding; ant and rodent exit tests): not cited. No note exists, and no sentence of the guide needs them.

## 7. Twins for other owners

- `map/4-collective-dynamics/simulation/voter-model.md:40` (theorist): the Claim says "no study shows that individuals actually change votes this way". The card's own grade paragraph (line 57) scopes the same fact to the library with a search line. The Claim line is unscoped.

No stale copy of the Bruch, Chacoma, threshold or exit-experiment facts was found in `mind/`, `synthesis/`, `exams/`, `applications/`, `frontier/`, `cases/`, `ledger/` or `simulations/` (grep for the slugs and for the old wording).

## 8. Could not settle

- The level 4 search covers notes that describe an agent model or a simulation. A statistical forecast model with no agent rules (for example the Bass curve in `van-den-bulte-1997-bass-estimation-bias`) is outside the guide's levels and was not counted.
- Outside finds: none made. No page outside the repo was opened; every sentence rests on a held note or card.

## 9. Final checks

```
python3 tools/wording_check.py --offline --cross --paths methods/simulation.md   -> prose hits 0, long quotes 0
python3 -m pytest simulations -q                                                 -> 85 passed
python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"                   -> validate: 0 error(s), 0 warning(s)
```
