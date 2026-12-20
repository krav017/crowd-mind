# Theorist fix batch 2, phase 8 step 2: handoffs to other owners

Written by the theorist, 2026-12-20. Record key in every changed file: `theorist_fix_p8` (second-pass lines are appended to the first-pass record where one existed, marked "Second pass:"). Not a repo note.

## For the orchestrator

- 15 files changed, all in `map/`, all now `status: draft` with `reviewer_agent` empty. List at the end.
- No grade changed. No changelog row is owed.
- `frontier/`: no file touched. `frontier/review.md` was read again for leftovers from the first pass. None found: T2-1, T2-4, T2-6 (twin), T2-7 and both Dutta lines are in place, the body names no Dutta DOI, and the hypotheses table and its intro sentence still say 3 draft, which is right while hypothesis-hostile-content-dose, hypothesis-model-ensembles-share-errors and hypothesis-synthetic-majority-perception are draft. Those rows and the sentence go back to "all 24 verified" only when the skeptic re-signs the three files. The tool still lists two dated frontmatter records in review.md that call Dutta an outside find (X0037, X0038); they are history and were left, as `work/dutta-twins.md` proposes.
- T3 lists no failing line in `mind/`, `exams/` or `frontier/`.
- Validator after the batch: 0 errors (warnings are verified files that link draft files).

## Fixes applied, by triage id

| id | card | what changed |
|---|---|---|
| T3-1 | wisdom-of-crowds | New Evidence bullet for becker-2019; grade paragraph names it as the one large preregistered study, same lab as becker-2017, no independent leg; remaining absence scoped with a search record. Source added. |
| T3-2 | group-polarization | No edit in this pass. The first pass already replaced both failing sentences (three free-discussion experiments from three teams, one large and preregistered, none a direct replication; persistence not tested is in the Hobolt bullet). Current text read and agrees with T3-2. |
| T3-3 | engagement-ranking | Boundary line, new Evidence bullet (gauthier-2026) and the counter-evidence bullet (stray-2026) rewritten. Two sources added. |
| T3-4 | retail-herding | Grade paragraph: absence scoped to the clustering; ardia-2025 named as a rerun of the return-prediction measure. |
| T3-5 | social-media-induced-illness | Counter-evidence: absence scoped to exposure, with a search record; arbuckle-2022 clinical comparison described. Source added. |
| T3-6 | deindividuation-and-side | Counter-evidence: huang-2016 named as the independent pooling; narrow absence kept. |
| T3-7 | voter-model | Grade paragraph and Flache bullet scoped to the voter rule itself; efferson-2008 named. Source added. |
| T3-8 | clustering-and-weak-ties | Absence scoped to the job result; dodds-2003 named. Source added. |
| T3-9 | committed-minorities | Markets bullet scoped to a threshold test; lucchini-2022 named with limits. Source added. |
| T3-10 | elaborated-social-identity-model, crowd-crush, pilgrimage-crowds, narrative-economics, networked-protest, emotional-contagion-mimicry | Universal wording scoped to the library; a library grep is recorded in each file. |
| twin of T3-17 | institutional-herding | Not listed in T3. The card's grade paragraph carried the same sentence as the ledger line. Scoped to fund holdings and trading data; cipriani-2009 named. Source added. |

## Where I departed from the T3 replacement text, and why

- T3-3, boundary line. T3 proposes "established in one trial only ... switching the feed off did not move them back". In the paper the on-switch and the off-switch are two different groups (people used to the time-ordered feed, people used to the ranked feed), and there is no survey after the treatment phase (Nature full text opened today; no follow-up found). So the card says the attitude effect of a deployed ranker is shown once, for issue views only, measured at the end of the trial. It does not say "lasting".
- T3-3, counter-evidence line. The Stray trial tests five prosocial rankers, not hostile-post demotion alone; its toxic-downranking arm also upranks bridging posts and it has no time-ordered arm (note, Replication and critique). The card says so, and gives the run dates from the note in place of "six-month".
- T3-6. T3 proposes "ran no test for publication bias either". The note says only that the abstract reports none, and the abstract (opened today) is silent. The card says "its abstract reports no test". Figures in the ledger twin that the note does not hold were not copied (see below).
- T3-1. The 35%, 31% and 4% figures are as the verified note records them. The abstract was opened and gives no figures; the full text was not reachable today (PMC served a challenge page, PNAS returned 403, Europe PMC 500).

## For the skeptic (recheck, and the solid rule)

I changed no grade. Three cards now cite a preregistered study they said did not exist. My reading of the rule for each:

- `wisdom-of-crowds` (contested). The card's claim is the wide one (pooling beats the typical member, and influence helps or harms by structure). becker-2019 is large and preregistered but shares a lab with becker-2017, so it adds no independent leg. The ledger claim [[crowd-wisdom-needs-independence]] already says the benefit side for averaged peer information meets the rule while the claim as worded stays contested. I see no case for a change to the card.
- `group-polarization` (contested). For the narrow free-talk statement the letter of the rule may be met: schkade-2010 and hobolt-2023 are independent, and hobolt-2023 is large and preregistered. Against that: neither replicates the other, the Hobolt gap is measured against mixed groups and part of it is mixed groups moving together, and the second key already kept [[unstructured-like-minded-talk-polarizes]] at contested. The card states the wider claim, which deliberative-norm results limit. Your call; the card follows the ledger.
- `engagement-ranking` (contested). One narrow statement inside the card now has two independent field experiments on different platforms: switching between a ranked and a time-ordered feed did not move affective polarization (guess-2023, typed primary-study; gauthier-2026, typed large-preregistered). That may meet the rule for the null alone. The card's claim is wider (what ranking amplifies, plus small or undetected attitude effects), issue views did move on X, and the ledger caps the card at contested through [[algorithms-drive-polarization]]. If you want the narrow null graded, it needs its own ledger claim.
- The other cards changed only in scope or by naming a near study; none gains or loses a leg under the rule.

Please check in particular:

- `engagement-ranking`, new Evidence bullet: 4,965 in the main sample, about 7 weeks, combined index 0.12 standard deviations (95% interval 0.04 to 0.21), read on the Nature page today.
- `social-media-induced-illness`: the search record "11 library notes that mention tics or Tourette syndrome" (grep for tic-like, functional tic, Tourette). jack-2023-tic-incidence-covid was read and holds no exposure data.
- `voter-model`: the sentence that neither group in efferson-2008 copied in simple proportion is my inference from the note's two findings (conformists copy the majority more than its share; the rest ignore frequency).

## For the skeptic as ledger owner (copies outside my folders)

Corrected sentences as written in the cards, for the ledger twins T3 already lists:

- `ledger/claims/institutional-herding-is-modest.md:33` (T3-17): "No replication, meta-analysis or preregistered study of herding in fund holdings or trading data is in the library. The one replication held is a laboratory market: financial professionals seldom herded when the price adjusted to orders, and herded more, though less than theory predicts, when they could not tell whether anyone held news ([[cipriani-2009-herding-professionals]], Method and Key findings; abstract only, and the same lab as the student experiment it repeats)."
- `ledger/claims/mass-social-media-induced-illness.md:27` (T3-13): "No note in the library compares viewing among affected and unaffected teenagers ... The one comparison group held is clinical and says nothing about viewing. It sets published functional cases beside 89 children with ordinary early tics, seen a median of 3.6 months after their first tic: obscene words or gestures had occurred in 1 of the 89, against over half of the functional cases ([[arbuckle-2022-functional-tic-vs-provisional]], Method and Key findings)."
- `ledger/claims/weak-ties-carry-novel-opportunities.md` lines 14, 28, 31 (T3-8, optional pointer): "The one replication held is of the small-world search, not of job moves: in an e-mail experiment with more than 60,000 participants and 18 targets in 13 countries, successful chains ran mainly through ties of intermediate to weak strength ([[dodds-2003-global-social-search]], Method and Key findings; abstract only)."
- `ledger/claims/crowds-follow-shared-identity-and-norms.md:28` gives "23 effects" and "2,042" people for huang-2016 and cites the journal's full-text download for them. The note holds neither figure (it was written from the abstract, which gives 13 articles and the effect sizes). The claim line is located, so it may stand; the note is the gap. If that full-text reading also found no publication-bias test, the card's "its abstract reports no test" can be tightened at recheck.
- `ledger/claims/algorithms-drive-polarization.md` already cites gauthier-2026 and stray-2026; not opened by me beyond the twins list.

## For the modeler

- `methods/computational-social-science.md:67`, "How the reranking study fits": it ends "That reading is untested" (hostile content matters, the presence of an algorithm does not). Two library notes now bear on it. On X, switching the ranked feed on moved issue views by 0.12 standard deviations and left affective polarization unchanged ([[gauthier-2026-x-feed-algorithm]], Key findings), so the presence of a ranker did something, though not to out-party feeling. A months-long trial of five rankers found a pooled fall of 0.03 s.d. in affective polarization, with toxic demotion bundled with bridging upranking ([[stray-2026-prosocial-ranking-challenge]], Key findings; Replication and critique). Suggested wording: "That reading is only partly tested", with those two sentences.

## For the analyst

- No case or application file repeats the statements fixed here. `cases/digital/meta-election-studies-2020.md:87` describes piccardi-2025 alone (about 2 points, 10 days) and holds. `cases/digital/tiktok-tics-2021.md` already scopes its absence lines to unaffected viewers and lists arbuckle-2022 in its searched records.

## For the librarian (no new notes asked for; owner rule)

- "Cards that depend on it" lines now stale. gauthier-2026 and stray-2026 say "None yet"; `engagement-ranking` now cites both. Also newly cited by cards in this batch: becker-2019 (wisdom-of-crowds), arbuckle-2022 (social-media-induced-illness), efferson-2008 (voter-model), dodds-2003 (clustering-and-weak-ties), lucchini-2022 (committed-minorities), cipriani-2009 (institutional-herding).
- becker-2019-wisdom-partisan-crowds: the PMC full text in `verified_via` could not be re-opened by script today. The note's figures were used as recorded.
- huang-2016-anonymity-conformity-meta: the note is abstract-only; a ledger claim cites full-text figures (23 effects, 2,042 people) from the journal's download link. An extension of the existing note, not a new note, would close the gap.

## Files changed

map/: wisdom-of-crowds, engagement-ranking, retail-herding, institutional-herding, social-media-induced-illness, deindividuation-and-side, voter-model, clustering-and-weak-ties, committed-minorities, elaborated-social-identity-model, crowd-crush, pilgrimage-crowds, narrative-economics, networked-protest, emotional-contagion-mimicry.

Not changed: group-polarization (T3-2 already met in the first pass).
