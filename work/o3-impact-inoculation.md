# O3 impact: inoculation

Skeptic, read-only, 2026-12-27. Two new notes, both verified and skeptic-signed today:

- `library/frontier-2020s/sun-2025-prebunking-ipd-network-meta.md` (`evidence_type: meta-analysis`, preprint, no independence group)
- `library/frontier-2020s/den-elzen-2026-bad-news-youth.md` (`evidence_type: large-preregistered`, no independence group)

## Notes

**What I opened today, myself.**

- Sun 2025: the Crossref record and abstract (posted-content, preprint, 26 May 2025, five authors, relation empty); the Research Square page (200); the supplement docx, converted to text. Read: Table S3 (sample sizes), Table S6 (model formulas and data points), Table S7 (post-test results), Table S9 (multi-phase results). The main PDF was downloaded and not re-read; the note's signer read it in full today.
- den Elzen 2026: the Crossref record (journal article, volume 24, December 2026, no relation, no update) and the OpenAlex record and abstract (online 18 November 2026, not retracted, 0 citing works). The full text was not re-opened; the note's signer read it in full today.

**Numbers re-derived from the Sun supplement.**

- Table S3: post-test comparison 19,260 people; inoculation arm 729; control 9,228; media literacy 5,015; accuracy prompts 1,150; financial incentives 1,246. Multi-phase analysis 30,530; inoculation 2,711; inoculation plus feedback 1,466. All as the note has them.
- Table S7, against control: inoculation ability 0.002 (-0.127 to 0.144), criterion 0.104 (0.008 to 0.212); media literacy ability 0.078 (-0.002 to 0.161), criterion 0.106 (0.049 to 0.157); financial incentives ability 0.199 (0.089 to 0.314), criterion -0.017 (-0.091 to 0.053). All as the note has them.
- Table S6: the multi-phase model is `~ .trt * phase`, with 30,530 listed as data points.
- Table S9, footnote "VS posttest and Control": phase rows 3 weeks 0.154 (0.114 to 0.193) and 4 weeks 0.181 (0.126 to 0.238) on ability, 0.109 and 0.168 on criterion. Interaction row, inoculation at 4 weeks: ability -0.221 (-0.329 to -0.112). Every other inoculation interaction row crosses zero.

**The librarian's leads: all confirmed.**

1. "30 experiments and 30,530 people" is the base of the multi-phase analysis and of the abstract's opening sentence. The post-test null for inoculation rests on 14 papers, 25 experiments, 19,260 people, with 729 in the inoculation arm. Every repo line that gives 30,530 as the base of the null copies the abstract and is wrong against the full text.
2. The "gain after three to four weeks" is a phase row, shared with control. It is not a treatment effect. The only clear treatment-by-phase row for inoculation is negative. The abstract does read the rows as a late gain, so the repo may say that the authors read it so. It may not report it as an exception to the null for inoculation. I am the third reader of Tables S6 and S9 to reach this reading (librarian, signing skeptic, this pass).
3. Media literacy ability, 0.078 (-0.002 to 0.161), is close to a gain. "Did not improve discrimination" is the authors' wording; the interval should be given.
4. den Elzen: the three figures the repo carries (2,010; d = 0.18; AUC 0.75 against 0.76, p = .071) hold. "Abstract only" and "no source note and no weight" are stale. The abstract itself already states the lower ratings of true posts and the stricter bias, as exploratory.

**Units (author rule, DECISIONS 2026-12-27).** Neither new note shares a first author, a senior author, two authors or a dataset with a held note on this question. Each is its own unit. Caution on Sun: its data are other teams' experiments, the supplement does not name the 15 papers, and overlap with the experiments in `modirrousta-galian-2023` and `simchon-2026` is likely and not confirmed. It is an outside analysis, not a fresh sample. den Elzen is a fresh sample.

- Card `prebunking`: 11 sources, 6 units, becomes 13 sources, 8 units.
- Card `inoculation-theory`: 11 sources, 6 units, becomes 13 sources, 8 units. Five of 13 from the Cambridge group.
- Claim `prebunking-durability`: supporting 5 sources, 3 units (banas-2010; lu-2023; Cambridge). Opposing 4 sources, 3 units, becomes 6 sources, 5 units (Cambridge: maertens-2021 and capewell-2024; Southampton: modirrousta-galian-2023; tay-2026; den-elzen-2026; sun-2025). Cambridge sits on both sides. Of the five opposing units, one is an argument without data (tay) and one is a preprint (sun).

**For the orchestrator (wrong kind for the affected list).** No grade moves, so `ledger/changelog.md` gets no row. `ledger/LEDGER.md` and `library/BIBLIOGRAPHY.md` follow from a rebuild (the claim's counts become 5 and 6).

## Affected files

### map/7-media-digital-crowds/misinformation/prebunking.md  (owner: theorist)

- L7 `sources`: add `den-elzen-2026-bad-news-youth` and `sun-2025-prebunking-ipd-network-meta`.
- L62 (Grade bullet): now says the immediate effect rests on the developers' trials, the developers' signal detection meta-analysis, and "one outside meta-analysis" with a disputed study set. / Thinner than the library. / Must add two outside results. (a) A registered randomised trial of the Bad News game in Dutch, 2,010 people aged 16 to 25, Utrecht team: manipulative posts rated lower, adjusted means 2.72 against 2.86 on a 7-point scale, d = 0.18 (0.09 to 0.27), which the authors call very small; no discernment gain, AUC 0.75 against 0.76, p = .071; link [[den-elzen-2026-bad-news-youth]]. (b) A preprint that pools individual data: inoculation arm of 729 against 9,228 controls, ability 0.002 (-0.127 to 0.144); link [[sun-2025-prebunking-ipd-network-meta]]. So the outside support for the immediate effect is a small drop in ratings of false items, not a gain in telling true from false. Card stays contested.
- L66 (Blanket doubt): now says "(den Elzen and colleagues, abstract only; no source note and no weight; see [[prebunking-durability]])". / Stale. / Must link [[den-elzen-2026-bad-news-youth]] and drop the three hedges. Facts to carry from the note: registered, randomised, 996 Bad News against 1,014 Tetris; test straight after play, no follow-up; true posts also rated lower, 4.22 against 4.46, d = 0.22 (exploratory); bias slightly stricter, d = -0.12, p = .012 (exploratory); 213 dropouts, 149 of them (70.0%) in the Bad News arm; in complete cases (1,797) discernment was slightly worse after Bad News, p = .018, d = 0.11. Hedges to carry: one game, one play, one language, one age group; two true posts per set; the registered discernment measure was a difference in mean ratings and AUC was analysed instead (the authors say the conclusion is the same, in a supplement nobody here opened); the registry page returned 403; the acknowledgements thank one developer for early advice and the Dutch game sits on the developers' site, neither being authorship.
- L67 (The reply): now says "from the individual data of 30 experiments and 30,530 people, Sun and colleagues (2025) conclude that inoculation and media literacy training made people stricter but no better at telling true from false, although one further analysis shows a gain after three to four weeks, alongside the stricter threshold (recorded in the [[higham-2024-difference-scores-discernment]] note; no source note of its own)". / Two errors and one stale clause. / Must say: post-test comparison of 14 papers, 25 experiments and 19,260 people, 729 of them in inoculation arms; inoculation ability 0.002 (-0.127 to 0.144), criterion 0.104 (0.008 to 0.212), an interval that only just clears zero; media literacy ability 0.078 (-0.002 to 0.161), criterion 0.106 (0.049 to 0.157). The 30 experiments and 30,530 belong to the multi-phase analysis. The three-to-four-week clause must go as an exception. If the theorist keeps the point: the abstract reads the 3 and 4 week rows as a late gain; in the supplement they are shifts over time shared with control (ability 0.154 and 0.181 against the immediate post-test), and the inoculation row at 4 weeks is -0.221 (-0.329 to -0.112) (Tables S6 and S9; the reading is the librarian's and two skeptics', not the authors'). Link [[sun-2025-prebunking-ipd-network-meta]]; drop "no source note of its own". Hedges to carry: preprint, version 1, not peer reviewed; 29 of 44 eligible papers gave no usable data; 27.68% of participants lost in data preparation; included papers not named.
- L67, last sentence "No neutral party has settled the dispute": may stay in substance. Two teams outside both camps now lean toward the critics, one with a fresh registered sample. It is still not settled: the 33-experiment analysis stands against them, no adversarial collaboration exists, and no outside team has tested the videos.
- Optional, no statement is false: L72 (rival "Response bias, not skill") and L87 ("general cynicism") can cite [[den-elzen-2026-bad-news-youth]] for lower ratings of true posts.
- Frontmatter records L12, L34, L35 are history; do not rewrite them. The new sign-off should say that the 30,530 base and the three-to-four-week gain, both passed on 2026-12-27 from the abstract, were corrected from the full text.

### map/2-social-influence/persuasion/inoculation-theory.md  (owner: theorist)

- L7 `sources`: add both slugs.
- L68 (Grade paragraph): now says "Outside support is thinner: the one outside meta-analysis has a disputed study set and a disputed discernment measure" and "Five of the eleven sources come from one research group". / Thinner than the library; count stale. / Must say: outside evidence is now three items: lu-2023 (as now), the registered Dutch trial (d = 0.18 on manipulative posts, no discernment gain) and the preprint pool (no ability gain in 729 inoculated people). Five of the thirteen sources come from one group.
- L76: now says "An outside preprint, recorded in the note on difference scores with no note of its own, points the other way: across 30 experiments and 30,530 people, inoculation made people readier to call items false and did not improve discrimination, apart from a gain after three to four weeks in one further analysis (Sun and colleagues 2025). [[higham-2024-difference-scores-discernment]] A 2026 trial of a Dutch Bad News game with 2,010 young people leans the same way (no source note and no weight; see [[prebunking-durability]])." / Same two errors as the prebunking card, plus stale no-note wording for both papers. / Must say the same facts as prebunking L66 and L67, with links [[sun-2025-prebunking-ipd-network-meta]] and [[den-elzen-2026-bad-news-youth]]. The higham link no longer stands in for the preprint.
- L87 (Real example, absence line): "no outside team's retest of that decay result is in the library (searched 2026-12-27: Replication and critique of the capewell, roozenbeek and both Maertens notes)". / The claim holds. Neither new note retests the 48-hour design: den Elzen tested straight after play with no follow-up, and Sun's follow-up phases mix time with study. / The search list now misses two held notes on the topic: add both to it.
- Optional: L96 ("Blanket distrust") can cite [[den-elzen-2026-bad-news-youth]].
- Frontmatter records L12, L38, L39 are history; same remark as for the prebunking card.

### ledger/claims/prebunking-durability.md  (owner: skeptic; librarian countersigns)

- L7 `opposing`: add `den-elzen-2026-bad-news-youth` and `sun-2025-prebunking-ipd-network-meta`. Both bear on what is protected, the ground on which `modirrousta-galian-2023` already sits there. Neither bears on durability.
- L12 `grade_history`: add `{date: 2026-12-27, grade: contested, reason: ...}`: two outside sources added to opposing; neither measures durability; both find no gain in telling true from false; neither "down to dead" trigger is met.
- L60: now says "Prebunking works right after exposure." / Too wide against the library. / Must say what works right after exposure: people recognise the taught techniques better and rate false or manipulative items lower. Whether they tell true from false better is disputed, and the two outside tests now held found no gain.
- L64, last sentence: now says "The Sun preprint described below reports better discrimination after three to four weeks, but with a stricter criterion alongside it." / Not a treatment effect (Tables S6, S9). / Must say: the preprint's abstract reads its 3 and 4 week rows as a late gain; those rows compare phases, control included; the inoculation row at 4 weeks is -0.221 (-0.329 to -0.112) on ability. Follow-up phases come from a subset of studies, so the rows mix time with study. The preprint gives no support for durability and no clean estimate of decay.
- L68: now says "Sun and colleagues (2025) pooled individual data from 30 experiments and 30,530 people. Inoculation and media literacy training did not improve discrimination and made people stricter; financial incentives did improve it (recorded in the [[higham-2024-difference-scores-discernment]] note, no note of its own, no weight on the grade). No journal version was found, so the dispute stays open." / Base wrong; no-note wording stale. / Must say: 14 papers, 25 experiments, 19,260 people after treatment; 729 in inoculation arms; inoculation ability 0.002 (-0.127 to 0.144), criterion 0.104 (0.008 to 0.212); media literacy ability 0.078 (-0.002 to 0.161), close to a gain, criterion 0.106 (0.049 to 0.157); financial incentives ability 0.199 (0.089 to 0.314), criterion -0.017 (-0.091 to 0.053). Link [[sun-2025-prebunking-ipd-network-meta]]. Weight: a preprint by an outside team on other teams' data, papers not named, overlap with the two held re-analyses likely and not confirmed. "No journal version was found" stays (checked 2026-12-27 in the note).
- L68, den Elzen sentence: now says "An outside find without a note points the same way ... (den Elzen and colleagues 2026, doi ..., abstract opened at OpenAlex on 2026-12-27)". / Stale. / Must link [[den-elzen-2026-bad-news-youth]] and add from the full text: registered and randomised; d = 0.18 (0.09 to 0.27) on manipulative posts; AUC 0.75 against 0.76, p = .071; true posts lower, d = 0.22, and bias stricter, d = -0.12, both exploratory; 70.0% of the 213 dropouts in the Bad News arm; complete cases slightly worse on discernment, p = .018, d = 0.11; no measurement after the day of play.
- L70: "Five of the nine listed sources come from one research group." / Must say five of the eleven.
- L77 (Up to solid, first trigger): no change needed. A remark may be added: the first registered test by a team with no author tie to the developers found no discernment gain even on the day of play.
- L81 to L82 (Down to dead): no change. See the ruling.
- Frontmatter L55 and L56 ("Units: 3 for, 3 against") are history. The new sign-off records 3 for, 5 against.

### frontier/frontier-misinformation-and-correction.md  (owner: theorist)

- L251 (Shown, prebunking): now says "The item carries the contested label because its only outside support is now disputed." / "Only" is stale. / Must say: outside evidence is the disputed lu-2023 pool, one registered trial of one game that found a very small drop in ratings of manipulative posts (d = 0.18) and no discernment gain ([[den-elzen-2026-bad-news-youth]]), and one preprint pool with no ability gain for inoculation ([[sun-2025-prebunking-ipd-network-meta]]). The contested label stays.
- L262 (Suspected, "Inoculation games raise doubt of everything"): now says two later works are "recorded in the [[higham-2024-difference-scores-discernment]] note and without notes of their own"; gives "30 experiments and 30,530 people"; adds "though one further analysis shows better discrimination after three to four weeks"; ends "No neutral party has settled it." / Stale, wrong base, wrong reading. / Must say: Seabrooke 2025 stays as recorded, without a note. The preprint is now [[sun-2025-prebunking-ipd-network-meta]], with the 19,260 base, the 729 arm and the two inoculation figures; the three-to-four-week clause goes, or is given as the authors' reading with the supplement's rows. Add [[den-elzen-2026-bad-news-youth]]: firm result, no discernment gain in 2,010 people; exploratory results, lower ratings of true posts (d = 0.22) and a slightly stricter bias (d = -0.12). Closing line: two teams outside both camps lean toward the critics; the developers' 33-experiment analysis stands against; not settled. Bin: stays Suspected (ruling below).
- L270 (Unknown, accuracy prompts): now says "The library holds no note on them; they appear only inside [[roozenbeek-2022-inoculation-videos]]" and its search list ends "1 hit, roozenbeek-2022 only". / The same grep gives 2 hits today. / Must say: still no note on an accuracy-prompt study; the preprint pool [[sun-2025-prebunking-ipd-network-meta]] holds an accuracy-prompt arm of 1,150 people with no clear effect on ability or criterion, in survey ratings; add the note to the search list. The field-trial gap stays as written.
- Optional: L286 ("moved from promise to dosage") may add a fourth open question, whether the gain is discrimination or stricter answers.

### frontier/review.md  (owner: theorist)

- L897 (section 12, Suspected): now says "inoculation games raise doubt of everything, by one critic team ..., against a meta-analysis co-written by the developers ...; two 2025 works recorded in the [[higham-2024-difference-scores-discernment]] note, with no weight here, lean toward the critics: people became stricter or did not change, and were not better at telling true from false, except in one further analysis that found a gain after three to four weeks." / "One critic team" is thinner than the library; "no weight here" is stale for the preprint; the last clause is the wrong reading. / Must follow the theme file's new L262: critic team plus two outside teams, with links to both new notes; Seabrooke 2025 still without a note; drop the three-to-four-week exception.
- Optional: L895 (Shown twin of the theme's L251) may add one clause on the Dutch trial once the theme file carries it.

### library/frontier-2020s/higham-2024-difference-scores-discernment.md  (owner: librarian)

- L54: "Neither has a note here." / Stale for one of the two. / Must say Seabrooke 2025 has no note; the preprint has [[sun-2025-prebunking-ipd-network-meta]].
- L56: "pooled individual data from 30 experiments and 30,530 people"; "One extended analysis in the same abstract does report better discrimination after 3 to 4 weeks, together with a stricter criterion, so the null is not uniform." / Wrong base; wrong reading. / Must give the 19,260 base and the 729 arm, link the note, and replace the last sentence: the abstract reads the rows so; the supplement shows phase shifts shared with control. "So the null is not uniform" must go.
- Add one sentence: an outside team applied the ROC measure this paper recommends to a registered trial of 2,010 people and found no discernment gain ([[den-elzen-2026-bad-news-youth]]).

### library/frontier-2020s/simchon-2026-inoculation-sdt-meta.md  (owner: librarian)

- L42: "pooled the individual data of 30 experiments, N = 30,530"; "A further analysis found better discrimination after three to four weeks, again with a stricter standard"; "It is a preprint and an outside find with no note here ..., so it carries no weight in any grade." / Wrong base, wrong reading, stale. / Must give the 19,260 base and the 729 arm, drop or restate the three-to-four-week sentence, and link [[sun-2025-prebunking-ipd-network-meta]].
- L42, add: a registered trial of the Bad News game by an outside team does not match this paper; its authors suggest the different method or the wider set of interventions here may explain the gap ([[den-elzen-2026-bad-news-youth]], Replication and critique).

### library/frontier-2020s/modirrousta-galian-2023-gamified-inoculation.md  (owner: librarian)

- L42: same three faults as the simchon note, same fix, same link.
- L42, add: the first large outside test of one of the two games, [[den-elzen-2026-bad-news-youth]], uses this paper's AUC and bias measures and finds the same pattern: no discernment gain, and (exploratory) lower ratings of true posts.
- L45: "The strongest opposing source for prebunking." / Now open to doubt: the registered trial is a fresh sample by a team outside the dispute. / Librarian's call; "the first" is safe.

### library/frontier-2020s/lu-2023-inoculation-meta.md  (owner: librarian)

- L128: "That dispute is unresolved by a neutral team." / Thinner than the library. / Must say two outside teams have since leaned toward the critics, with links to both new notes, and that neither re-estimates Lu's pool. The next sentence ("None of the three re-estimates Lu's pool") holds; the preprint does not name its papers, so it cannot be counted as a re-estimate.

### library/frontier-2020s/maertens-2021-long-term-inoculation.md  (owner: librarian)

- L40 (Replication and critique): names only the Southampton re-analysis as critique of the Bad News game. / A larger outside test of the same game, with post items built on this paper's and the same Tetris control, is now held. / Add: [[den-elzen-2026-bad-news-youth]] found a very small drop in ratings of manipulative posts and no discernment gain, measured on the day of play only, so it does not test this paper's long-term result.

### library/frontier-2020s/sun-2025-prebunking-ipd-network-meta.md  (owner: librarian)

- L58 (Relation to held notes): does not link [[den-elzen-2026-bad-news-youth]], which links back to it. Add one sentence.
- L72 (Cards that depend on it): "None yet" and the list of files that name the study without a link go stale as soon as the owners link it. Refresh by grep after the cards, claim and frontier files are updated.
- Lead, not a defect: the note gives no figures for the accuracy-prompt arm. Table S7, opened by me today, has ability 0.044 (-0.101 to 0.203) and criterion 0.002 (-0.091 to 0.086). Add them only if the frontier file is to carry numbers.

### library/frontier-2020s/den-elzen-2026-bad-news-youth.md  (owner: librarian)

- L69 (Cards that depend on it): same stale-after-update line. Refresh by grep last.

## Grade rulings

All three grades examined. None moves.

**Claim `prebunking-durability`: contested stays.** The two notes add nothing on durability: one tested on the day of play, and the other's follow-up rows compare phases, not arms. They add two opposing units on what is protected, but neither of the claim's own "down to dead" triggers is met: there is no outside repeat of the 48-hour null, and no adversarial collaboration that confirms the response-bias reading for videos as well as games. The "up to solid" triggers are further away than before.

**Card `prebunking`: contested stays.** The Claim sentence (better spotting at once, fading within days to months) keeps real support for technique recognition and gains one outside confirmation of a very small drop in ratings of manipulative posts. It also gains two outside results against better discernment. Evidence on both sides is the definition of contested, and the card may not out-grade the ledger.

**Card `inoculation-theory`: contested stays.** The classic attitude result rests on banas-2010 alone among outside sources, and the new notes do not test attitudes. On the modern outcome they cut against the card, not for it.

**Card and claim against each other.** After the edits listed above they agree: both say ratings of false items fall at once, both leave discernment disputed, both say the effect fades. They would contradict each other only if the card's Grade bullet kept "one outside meta-analysis" while the claim counted three outside items. Update both in one batch.

**Frontier bin, "Inoculation games raise doubt of everything": Suspected stays.** The firm outside result is the null on discernment. The doubt-of-everything half rests on exploratory results of d = 0.22 and d = -0.12 in one trial, a criterion interval that only just clears zero in 729 people in a preprint, and a critic-team retest that saw no change in bias over its whole sample. A peer-reviewed analysis of 33 experiments says the opposite. The lower bin stands.

## New claims (splits)

None. Two candidates were examined and declined.

1. **"Right after an inoculation game or video, people rate false or manipulative items as less credible."** This is the core both camps accept. On paper it meets the solid rule: lu-2023 (outside meta-analysis, d = -0.36) and den-elzen-2026 (outside, registered, 2,010 people, d = 0.18) are independent, and the Cambridge trials are a third unit. Declined on doubt. A published letter says at least 11 studies carrying 35.7% of the weight should have left exactly that pooled outcome in lu-2023, with no author reply. That leaves one outside trial of one game, with a very small effect in which the treated group's raw mean fell by 0.04 points and the control's rose by 0.09, and whose registry page nobody here could open. The critic team's own retest (150 people, no note) saw no shift in bias over its whole sample. It becomes a solid split when a corrected lu-2023 pool, or a second outside registered trial, confirms the drop.
2. **"Inoculation games make people better at telling true from false."** Now opposed by three units (Southampton re-analysis, Utrecht trial, the preprint pool) and supported by one (the developers' 33-experiment analysis), plus a disputed difference score. That is contested, the same grade as the parent, so the split rule does not apply. The dispute stays inside `prebunking-durability`, paragraph "A second dispute concerns what is protected". If the owner later wants it as its own ledger line, the slug `inoculation-games-improve-discernment` is free (checked today).

## R6 leads

No line in `synthesis/`, `mind/`, `methods/` or `exams/` is made false by the two notes, and no grade label changes. Two optional strengthenings and one side find:

- `exams/exam-intervene-ethically.md:205`: the model answer's test measures "recognition of the technique and trust in true reports". The Dutch trial shows why a third measure is needed: a criterion-free discernment score (AUC). Optional.
- `synthesis/unified-model.md:230`: "a warning can teach blanket doubt" has no source. It can now cite [[den-elzen-2026-bad-news-youth]] (true posts rated lower, d = 0.22, exploratory). Optional.
- Side find, not caused by the notes: `exams/exam-intervene-ethically.md:205` says "The gain fades within days to weeks". Both cards' Claim lines say "days to months". Twin mismatch.

## Checked and not affected

- `mind/03-mechanism-selector.md:113`, `mind/06-intervention-design.md:55`, `mind/08-ethics-line.md:35`: grade labels and the fading and blanket-distrust hedges hold.
- `applications/marketing/crowd-patterns-in-marketing.md:124` and `applications/sales/crowd-patterns-in-sales.md:144`: both link `inoculation-theory` (contested), which stays. No statement is false. The sales row already warns that warned buyers may doubt true claims; the marketing row does not, which the analyst may align, but the notes do not force it. No trading row links either card.
- Cases: no case names prebunking or inoculation (grep of `cases/`).
- Hypothesis files: none on this topic. The "Research Square", "Sun" and "Dutch" hits in `hypothesis-hostile-content-dose`, `hypothesis-superspreader-supply-substitution`, `hypothesis-model-ensembles-share-errors`, `hypothesis-warning-to-stop-interval`, `frontier-pandemic-collective-behaviour`, `ledger/claims/mass-formation-psychosis` and the minsky card are other papers.
- `frontier/review.md:899` (accuracy prompts as a library gap with outside field tests): still true; the preprint's accuracy-prompt arm is survey ratings, not a field test. `frontier/review.md:944`: unchanged.
- Cards that only point to the two cards under `related` or "see": `collective-narcissism`, `demagoguery`, `epistemic-vigilance`, `ai-persuasion`, `debunking`, `conspiracy-belief`, `misinformation-spread`, `cialdini-principles`, `elaboration-likelihood-model`, `collective-fear`, `framing-effects`. No statement about the evidence. The Dutch trial's exploratory split by conspiracy belief (no drop among high believers, p = .253) is a possible later lead for `conspiracy-belief`; nothing in that card is false today.
- Cards on accuracy incentives: `normative-conformity:67` and `informational-conformity:52` concern yielding to confederates, not news judgement. The preprint's incentive result (ability 0.199) does not touch them. No card in the map treats payment for accuracy as a lever on misinformation, so the result has no home yet.
- Library notes: `roozenbeek-2022` (its line that the response-bias critique targets games, not videos, holds; neither new note tests the videos), `capewell-2024` ("not independently replicated" holds), `maertens-2025` (holds; a den Elzen pointer on the game arm is optional), `banas-2010`, `mcguire-1961`, `tay-2026`, `pfander-2025` (the preprint follows its coding of ratings; no statement in the note changes).
- `methods/`: no line on discernment measures or signal detection (grep). Nothing to change.
- Not re-opened by me: the den Elzen full text, the Sun main PDF, both OSF registrations (403 for the note's signer today).
