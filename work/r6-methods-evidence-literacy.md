# R6 owner report: `methods/evidence-literacy.md`

Modeler, 2026-12-27. Base for "has the linked file changed": 81371a7. One file edited. No git, no `build_index.py`.

Result: **changed**. `status: draft`, `reviewer_agent` cleared, `last_checked: 2026-12-27`, one record `r6_p8`. No grade label changed. 29 lines added, 16 removed against e38ced7.

## 1. Audit findings (`work/redteam-r1-M1.md`)

The guide was not in the round 1 sample, so M1 holds no failed unit for it. Three items in M1 bear on it.

| M1 item | result |
|---|---|
| Observation: methods guides link source notes whose status is `draft` | Not present here. All 39 files linked at the start were `status: verified`; the 13 notes and 2 claims linked today are `status: verified`, the notes `verified: true` (checked by script). The file now holds 54 distinct links. |
| Forecasting guide F2: a copied run inside a frontmatter record | Checked for this file. `wording_check.py --offline --cross --paths methods/evidence-literacy.md`: 0 prose hits, 0 long quotes, before and after the edit. The new `r6_p8` record quotes no source. |
| CSS guide F3: a third rival pinned on Shalizi 2011 | Not repeated here. Section 5 lists three explanations without a source and says Shalizi cannot separate "the first two", which is what the note says. No change. |
| CSS guide F5: "the only randomized test" without scope | The same class sat in section 6 ("its only causal test"). Scoped to jobs; see section 4 below. |

## 2. Leads

### `work/r6-leads.md` (9 lines, 3 distinct points)

| lead | result | written from |
|---|---|---|
| L60: Mertens average still d = 0.45; it is 0.43 after the publisher correction (6 lines) | **Applied.** "reports d = 0.43 (0.45 before a publisher correction in 2022)". | mertens-2021 note, Key findings and Replication and critique (0.43, 0.38 to 0.48; notice PMC9171817); claim nudges-reliably-change-behaviour, For. |
| L68 and L81: the Dang 2025 result is missing | **Applied** in both places. | dang-2025 note, Method, Key findings, Replication and critique; claims ego-depletion and mental-effort-lowers-later-self-control. |
| L68 and L102: the two multi-lab projects share ten authors; "short tasks in sequence" needs the 2025 study | **Applied.** | vohs-2021 note (36 labs, d = 0.06); hagger-2016 note, Replication and critique (ten shared authors, one unit); claim ego-depletion. |

### `work/r6-o3-leads.md` (17 lines, 6 distinct points)

| lead | result | written from |
|---|---|---|
| L68: one-unit caveat and the later result | **Applied.** Section 3 now gives both projects with sizes, the ten shared authors, and the later paper's account that most first tasks ran under ten minutes. It points to section 4 for the 0.35. | as above |
| L81: add the 2025 result and the point that a multi-lab null bounds the manipulation tested; link the new claim | **Applied** as a new paragraph: d = 0.35 (0.25 to 0.45), 14 samples, five preregistered, one team, no outside repeat on record, no supply measured; [[ego-depletion]] dead, [[mental-effort-lowers-later-self-control]] contested. | dang-2025 note; both claims |
| L102: "short tasks in sequence" false as worded; "long real-world strain was not tested" stays | **Applied.** Rewritten from the note; the absence half kept with a dated search. | dang-2025 note, Replication and critique (p. 2); claim ego-depletion, Boundary |
| L93: assignment of peers has been run on the worked case; two cautions | **Applied** as a new passage: four held roommate studies (weight: one positive, two negative; happiness: none), the matched assignment (P = 0.048) and selection inside an assigned tie. | the four roommate notes; claim network-contagion-of-obesity-and-happiness |
| L65: held example of two re-analyses of one dataset; same-data re-run typed `replication` | **Applied, conditional as the claim states it.** The Mertens letters are named as the first held case. The nonviolence case is added with the claim's own "if": Dworschak ran the book's files; the preprint's abstract names no dataset. Section 7 adds that a same-file re-run is not a second source under the stricter reading (different lab, different data; DECISIONS.md, 2026-12-13 row on independence). | claim nonviolent-campaigns-succeed-more-often, lines on Dworschak, Crabtree and the down-to-dead test; dworschak-2023 and crabtree-2026 notes (both typed `replication`) |
| L40-42: optional, pair the Framingham example with a roommate note as the natural experiment | **Declined.** See section 5. |

## 3. The file against the repo today

Grade labels. `python3 tools/validate.py | grep -i labelled` returns nothing. Read by eye as well: ego-depletion dead; stanford-prison-experiment-roles-create-cruelty dead; the-group-mind dead; nudges-reliably-change-behaviour contested; loss-aversion contested; forecasting-accuracy-differences-persist solid; forecasting-skill-is-real-and-trainable contested; complex-contagion contested; network-contagion-of-obesity-and-happiness contested; mental-effort-lowers-later-self-control contested (new today, `ledger/changelog.md` row 45); nonviolent-campaigns-succeed-more-often contested. All equal the files' `grade` fields. The one changelog row dated 2026-12-27 is the new narrow claim; it is now linked.

Linked files that changed since 81371a7, diffs read (26 of 39: 13 claims, 2 cards, 11 notes):

- Claims: behavioural-priming, complex-contagion, ego-depletion, emotional-contagion-through-feeds, forecasting-accuracy-differences-persist, forecasting-skill-is-real-and-trainable, loss-aversion, network-contagion-of-obesity-and-happiness, nudges-reliably-change-behaviour, power-posing, stanford-prison-experiment-roles-create-cruelty, the-group-mind, weak-ties-carry-novel-opportunities.
- Cards: homophily, informational-cascades.
- Notes: carter-2015, christakis-2007, cohen-cole-2008-implausible, dang-2021, granovetter-1973 (frontmatter only), hagger-2010, hagger-2016, maier-2022, mertens-2021, shalizi-2011, szaszi-2022.

Unchanged since the base (no diff): anderson-1997, aral-2009, brown-2024, carney-2016, coviello-2014, dellavigna-2022, haney-1973, kahneman-2017, klein-2014, osc-2015, walasek-2024, zeif-2022, and the guide `networks`. Their Replication and critique sections were read all the same (the four places).

Sentences changed because a linked line changed or a held item bears on them:

| place | change | rests on |
|---|---|---|
| Section 3, nudge paragraph | 0.43 with the earlier 0.45; Maier interval 0.00 to 0.14; the original authors' own 0.31 and 0.08 and their reply | mertens-2021, maier-2022 (Key findings), szaszi-2022 (Key findings, line 34) |
| Section 3, caution 2 | two held cases named | claims nudges-reliably-change-behaviour and nonviolent-campaigns-succeed-more-often |
| Section 3, depletion paragraph | both projects, sizes, one unit, task length | hagger-2016, vohs-2021, dang-2025 notes |
| Section 4, reproducibility paragraph | the 36% is a measured outcome, disputed and defended | osc-2015 note, Replication and critique (Gilbert 2016 and the reply, no notes; worded "the note records") |
| Section 4, admission bullet | the second author's 2018 defence, title only | carney-2016 note, Replication and critique; cuddy-2018 note (title only, said so) |
| Section 4, new paragraph | the 2025 long-task result and the bound point | dang-2025 note; both claims |
| Section 5, placebo test | the sensitivity analysis that answers it | vanderweele-2011 note, Key findings; cohen-cole-2008-implausible note, Replication and critique |
| Section 5, new passage | four assigned-roommate studies, two cautions | van-woerden-2020 (104 students, P = 0.048), yakusheva-2011 (abstract only), frijters-2019 (214 men, weak negative link, abstract says no significant effect), eisenberg-2013 (1,641 students, about seven months, closeness) |
| Section 6, Behaviour | the costly-act test | aral-2017 note, Key findings; claim complex-contagion |
| Section 6, Measure | scoped to the four supporting studies; the held test of the measure; the one feed trial that asked about feeling | claim emotional-contagion-through-feeds; kross-2019 and piccardi-2025 notes |
| Section 6, Duration | rewritten | dang-2025 note; claim ego-depletion, Boundary |
| Section 6, Population and platform | "only causal test" scoped to jobs | claim weak-ties-carry-novel-opportunities ("The only causal test of jobs"); the bakshy-2012 note is a second randomized experiment, on link sharing |
| Section 7, point 1 | shared authors; same-file re-runs | claim ego-depletion; DECISIONS.md rows of 2026-12-13 and 2026-12-27 on independence |
| Section 7, point 3 | "separate teams" with the claim's caveat on overlapping pools; the published reply to the small-stakes result | claim loss-aversion (changed line); zeif-2022 note, Replication and critique (Bleichrodt and L'Haridon 2023, no note) |
| Section 7, point 4 | the claim's own reasons in place of a bare absence | claim complex-contagion ("Solid needs ... None exists for this claim"); lee-2025 as the claim describes it |

Lines read against changed files and left as they were: section 1 items 1 to 8 (23 labs, 2,141, d = 0.04; 126 trials; 12,067 people, 32 years; grades dead for the prison and group-mind claims); section 2 (57%, 6 to 123; .05 against .052; 8.7 and 1.4 points); section 4 Many Labs bullet (10 of 13, two priming effects) and the "who ran the successes" bullet (claim behavioural-priming, line 27: successes all came from teams with an original author); section 5 (300% to 700%, shrinkage not null); section 6 Stakes (card informational-cascades, line 48); section 7 point 2 (loss-aversion grades direction only; solid to contested on 2026-12-20; the forecasting split).

Methods-only check. The guide holds no command and no tool output. Every figure was re-read in its note or claim as listed above.

## 4. Absence and thinness lines tried

| line | tried | result |
|---|---|---|
| "Only one is a planning number" (section 2) | Rhetorical, not an absence claim. | kept |
| "For nudges that set exists" (section 3) | dellavigna-2022 note: all 126 trials of two units. | kept |
| "Long real-world strain was not tested" (section 6) | grep of `library/` for depletion, self-control, willpower, decision fatigue, parole: the seven depletion notes plus four unrelated notes; none is a field test. Claim ego-depletion, Boundary, says the same. | kept, rewritten with `(searched: ...)` |
| "Studies ... None measures felt emotion" (section 6) | The claim file now holds trials that asked about feeling (piccardi-2025, alsharawy-2025) in neither list. | rewritten: scoped to the four supporting studies; the Piccardi trial carried |
| "its only causal test" (section 6) | grep of `library/` for weak tie: rajkumar-2022 is the only randomized test of jobs; bakshy-2012 is a randomized test of link sharing. | rewritten: "only causal test of jobs" |
| "untested" / "no direct test yet" (section 7 table) | Definition of the `hypothesis` grade, as in CLAUDE.md. | kept |
| "The 2025 paper has no note of its own" (section 7) | grep of `library/` for 102801: named in four notes' text, no note carries it as `doi_or_url`. | kept |
| "because no replication or preregistration exists" (section 7) | Too wide as a universal. The claim says the Lee paper states no preregistration and is not a replication of the 2010 design, and that none exists for the claim; all eight supporting notes are typed `primary-study`. | rewritten to the claim's own wording of the limit |
| New: "its note records no repeat by an outside team" (section 4) | dang-2025 note, Replication and critique, search dated 2026-12-27; grep of `library/`, `map/`, `ledger/claims/`, `cases/`, `frontier/` for antisaccade, Go/No-Go and the slug: only the depletion notes and the two claims. | written with the note's search |
| New: "The reply has no note of its own either" (section 7) | grep of `library/` for Bleichrodt and jdm.2023.2: only the zeif-2022 note. | written |

## 5. Declined

- **Lead, lines 40 to 42 (optional): pair the Framingham example with a roommate note as the natural experiment.** Declined. The held roommate studies are not clean natural experiments: the van Woerden assignment was matched on a habits survey (note, Method and limits), and the Yakusheva note rests on an abstract. The ladder keeps one clean example per rung. The roommate studies are carried in section 5, where their caveats fit.
- **Carry-back candidates not carried** (`carryback.py --paths methods/evidence-literacy.md --unit evidence-literacy --min-score 3`, 44 candidates, 12 inline). Each of these answers a study the guide uses only as a design example, and no sentence of the guide is contradicted: the prison-study critics and the 2006 rerun (the line already states the grade dead); hung-2001 and the later cascade experiments (the line says "strong on cause, weak on realism"); Many Labs 2; the priming replications; jachimowicz-2019 on defaults; the power-pose p-curves; lyons-2011 and christakis-2013 on the Framingham method (Shalizi and the placebo test already carry the point); gal-2018, yechiam-2019 and ruggeri-2020 on loss aversion (the bullet gives the claim's two balanced tests and now the reply). Advisory only.
- **dellavigna-2022, "about 70% of the gap is selective publication".** Considered for section 2. Not added: the note has not changed since the base and the sentence is not wrong without it.

## 6. Could not settle

- **Section 7, point 1, last two sentences.** "A re-run of the original team's files ... is not a second source, even where its note is typed `replication`" follows the logged stricter test (different lab, different data) and the impact skeptic's lead. No DECISIONS row states it for `evidence_type: replication` in these words. I did not check every `solid` card and claim for a same-data note typed `replication` that the count leans on. If one exists, the sentence and that grade disagree, and the skeptic should rule.
- **Validator gap (my tool, outside this task's file list).** `tools/validate.py` counts a note typed `replication` toward `solid` whatever data it uses. dworschak-2023 and crabtree-2026 are same-data re-runs typed `replication`; no claim lists them as supporting, so no grade is affected today (`work/o3-impact-nonviolence.md`, line 43). A check would need a new field or a group link, which is an owner decision.
- **cuddy-2018 note is title only.** The guide says so. What the 2018 defence covers is not verified.
- **Wording check coverage.** The offline index held 21 source texts. For the 13 newly linked notes with no cached text, the new sentences were compared with the notes by eye only; the abstracts were not re-fetched.

## 7. Twins for other owners

Facts corrected here, grepped across `map`, `mind`, `synthesis`, `exams`, `methods`, `applications`, `frontier`, `cases`:

- Mertens 0.45: no other copy outside the library and the claim, which already give 0.43.
- "Two preregistered multi-lab projects" without the one-unit caveat: `synthesis/unified-model.md:180` and the Q95 answer in `exams/exam-evidence-and-dead-claims.md` (both already in the leads files).
- "None measures felt emotion": the exam copy is already corrected in the working tree; `methods/computational-social-science.md:77` is M1 F5.

Librarian (citing-file lists that now omit this guide):

- `library/frontier-2020s/vohs-2021-ego-depletion-multisite.md:54`: "two files cite the note" is now three; add methods guide evidence-literacy.
- `library/frontier-2020s/dang-2025-revisiting-ego-depletion.md:95`: add methods guide evidence-literacy.
- `library/bench/cuddy-2018-postural-feedback-p-curve.md:45`: topic line only; evidence-literacy now cites the note.
- `library/bench/vanderweele-2011-sensitivity-contagion.md:44`: topic line only; evidence-literacy now cites the note.
- `library/bench/aral-2017-exercise-contagion.md:47`: topic line only; evidence-literacy now cites the note.
- `library/frontier-2020s/van-woerden-2020-roommate-bmi.md:64`, `library/bench/yakusheva-2011-freshman-15-peer-effects.md:61`, `library/bench/frijters-2019-roommate-health-outcomes.md:67`, `library/bench/eisenberg-2013-roommate-mental-health-contagion.md:67`: add methods guide evidence-literacy.
- `library/bench/kross-2019-counting-emotion-words.md:43`, `library/frontier-2020s/piccardi-2025-feed-reranking.md:66`: add evidence-literacy.
- `library/frontier-2020s/dworschak-2023-civil-resistance-streetlight.md:82`, `library/frontier-2020s/crabtree-2026-peaceful-resistance-evidence.md:78`: add evidence-literacy.

## 8. Outside finds

None. No page outside the repository was opened for this file. Studies without notes are named only as "the note records": the critique of the reproducibility project and its reply (osc-2015 note), the 2023 reply on small stakes (zeif-2022 note), the 2025 re-analysis (walasek-2024 note). None carries weight.

## 9. Final checks

```
python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"
validate: 0 error(s), 0 warning(s)

python3 tools/wording_check.py --offline --cross --paths methods/evidence-literacy.md
cross-source mode: files scanned 1; source texts in the index 21; files with prose hits 0; prose hits 0; long quotes 0

python3 -m pytest simulations -q
85 passed
```
