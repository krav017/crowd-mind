# Red-team round 2, fix part SYNFRONT: owner's report (theorist, 2026-12-30)

13 files changed: `synthesis/unified-model.md` and 12 files in `frontier/`. Each is `draft`, `reviewer_agent` empty, with one `redteam_fix_r2` record. No grade, claim sentence or proposed test changed.

## Per unit

| file | what changed | source it was written from |
|---|---|---|
| `frontier/review.md` (fail, plus twins) | Section 9, force item: five held studies of later protest (four modelled, one descriptive), seven counted studies in all. Section 10, first Shown item: the "influence is spread evenly" condition, the centralised-network result, the pooled reanalysis, the replication limit. Section 4, who bought: the brokerage study is summarised through the held note. Section 6: lay parity rests on the two experiments with a human arm. Section 7 and What changed, item 4: posting separated from whom users follow. Records: short-video grep, hypothesis-table status line, group-mind grep | `siddiqui-2025-bangladesh-repression-backfire`, `demirel-pegg-2018-gezi-escalation`, `castro-2022-deterrence-or-defiance`, `steinert-threlkeld-2021-state-protester-violence`, `onursal-2026-arrests-delay-protest`; `becker-2017-network-dynamics-wisdom`, `becker-2019-wisdom-partisan-crowds`, `almaatouq-2022-initial-estimates`, `jayles-2017-social-information`; `lucchini-2022-reddit-committed-minorities`; `bai-2025-llm-messages-policy`; `dutta-2021-ira-contact-behavior` and `bail-2020-ira-twitter-attitudes`; greps run today |
| `frontier/frontier-feeds-and-polarization.md` (fail) | Shown 1: the 2.5 points put on political posts, the 15.5 points on all captured posts; five platform teams counted, the sixth and seventh renumbered | `gauthier-2026-x-feed-algorithm`, Key findings; full text PMC13061628 opened today by NCBI efetch (Europe PMC answered 500, a server error): the caption is Fig. 3, not Fig. 1 as the list says; n = 268,532 posts per feed setting, 129,790 for conservative among political |
| `frontier/hypothesis-superspreader-supply-substitution.md` (fail) | The Gab rise is outside interest after a wider wave of bans, not activity on Gab, in both places. The Parler shutdown study added as a seventh near-test, with its limits; carried into Why it is plausible and Current grade. The 19 to 31 October window stated, with the authors' statement on the whole period | `mccabe-2024-deplatforming-january-6`, Replication and critique; `horta-ribeiro-2023-parler-deplatforming`, Method, Key findings, Replication and critique; `bergeron-boutin-2026-untrustworthy-sources-meta`, Time window |
| `synthesis/unified-model.md` (fail) | Section 4, depletion row: the 12-laboratory project. Section 3, movements first mover: all ten cases accounted for. Section 7, policing row: divisions and countries. Section 9, residual defects: round 2 rates, main class, repair, no round 3, gate 8 | `dang-2021-ego-depletion-multilab`; Who moved first in all ten files of `cases/movements/`; `siddiqui-2025-bangladesh-repression-backfire` and `onursal-2026-arrests-delay-protest`; `DECISIONS.md`, 2026-12-28 and 2026-12-30 |
| `frontier/hypothesis-science-trust-fall-is-partisan.md` (minor) | Pew reports: shared panel, question and one common author; the 2026 chapter marked as now noted | author fields of the three Pew notes; `kennedy-2026-confidence-scientists-2025-wave` |
| `frontier/hypothesis-synthetic-majority-perception.md` (minor) | Step 5 of the card's chain, in two places. The advisory extras were left | card `synthetic-consensus`, Mechanism |
| `frontier/frontier-generative-ai-and-synthetic-crowds.md` (twins) | Lay parity; naming-game topology by memory and model; posting against following | `bai-2025-llm-messages-policy`; `mehdizadeh-2026-llm-naming-topology`, Key findings; `dutta-2021-ira-contact-behavior` |
| `frontier/frontier-collective-intelligence-and-forecasting.md` (twin) | Naming-game topology by memory and model | `mehdizadeh-2026-llm-naming-topology`, Key findings |
| `frontier/frontier-retail-investors-and-social-finance.md` (twin) | The brokerage study is no longer called unread | `lucchini-2022-reddit-committed-minorities`, Replication and critique |
| `frontier/frontier-crowd-safety-and-dynamics.md` (twin; extra entry inside the review unit) | The metro exercises: the paper is silent on warning. Force item: Bangladesh and Gezi added | `proulx-1991-underground-evacuation-messages`, Method; the two protest notes above |
| `frontier/hypothesis-staff-guidance-cuts-delay.md` (twin) | The metro drills: silent on warning; two staff knew | same Proulx note |
| `frontier/frontier-pandemic-collective-behaviour.md` (twin) | Pew reports, as above | three Pew notes |
| `frontier/hypothesis-protest-news-not-calls.md` (late entry) | The coordination channel is suggested, not separately estimated. Current grade in the same file repeated "finds coordination"; corrected too | `enikolopov-2020-social-media-protest`, Key findings |

## Corrections declined or changed

- `review`, group-mind record: the auditor says the three post-2020 notes named are right. The third is not. The note `drury-2026-psychology-crowd-behavior` no longer holds the words "group mind", and neither it nor its abstract (OpenAlex, opened today) lists the group mind as a fallacy. The line now says what the note says: it reads the review as a statement against group-mind models. The grep gives 10 notes, two of them dated after 2020.
- `review`, force item: the auditor's "four newer studies" and "none of the six" miscount. The second look's five and seven were used.
- `unified-model`, movements cell: the auditor's "without steering the crowd in four" was not used, as the second look rules. The closing sentence reads "did not steer the crowd or did not supply its incentives", because Leipzig supports only the second half.
- `feeds`: figure number corrected, see above.

## Twins of a wrong fact in other files

- `library/frontier-2020s/enikolopov-2020-social-media-protest.md`, line 45 (Thesis): states the coordination channel as a finding. Its own Key findings call it a suggestion from additional results, not a separately identified estimate.
- `ledger/claims/llms-persuade-as-well-as-humans.md`, line 232: gives three experiments and N = 4,829 as the base for parity with lay humans. Only Studies 1 and 2 (N = 1,203 and 2,016, all arms) had a human arm.
- `exams/exam-intervene-ethically.md`, line 155, and `ledger/claims/mass-panic-in-disasters-is-rare.md`, line 22: call the Newcastle metro drills unannounced. The 1991 paper does not say whether users were warned; the two staff in drill 2 knew (`proulx-1991-underground-evacuation-messages`, Method).

## Grade doubts

None. The Parler study leans toward the substitution hypothesis and the Facebook study against it, both by analogy; the grade stays `hypothesis`.

## Notes for the second key

- `python3 tools/wording_check.py --offline --cross` shows two body hits in `unified-model` (sections on link 7 and the frontier). Both lines are older than this change and were not touched.
- `review`, section 2 keeps "Four teams": it does not cite the Levy experiment, so its count fits the studies it names.
- The status cells of the hypothesis table in `review` still read `verified`; the line above the table says which five files were corrected today.
- Section 9 of `unified-model` says to expect about one unit in six outside the sample to carry a defect. That is this file's inference from a random sample at 17.6%, not a figure in `DECISIONS.md`.

## Second key (skeptic, 2026-12-30)

13 of 13 files signed: 9 pass, 4 minor (fixed in place), 0 fail. No grade moves.

| file | verdict | note |
|---|---|---|
| `synthesis/unified-model.md` | minor | Section 9 agrees with `DECISIONS.md` (347 units, 61 fails, 17.6%, 29 firm, 32 judgement calls; three units raised by a second look stay outside the rate). The one-in-six line stated the sample rate as a forecast; it now gives the sample rate first and the inference after it. "Most often a missing study" was too strong for 32 of 61 and now reads "more often". Two older copied runs (link 7, section 8) reworded. All 103 linked source notes are `verified: true` |
| `frontier/review.md` | pass | Both greps re-run: 16 note bodies on short video, 10 notes on group mind, two dated after 2020 |
| `frontier/frontier-feeds-and-polarization.md` | pass | The owner is right on the figure number: the caption with 268,532 and 129,790 is Fig. 3 (PMC13061628, NCBI efetch) |
| `frontier/frontier-collective-intelligence-and-forecasting.md` | minor | "Only at long memory" tied to memory 10. The arXiv PDF v2 shows the reversal already at memory 5 (284 against 482 rounds), so it now reads "with longer memory" |
| `frontier/frontier-generative-ai-and-synthetic-crowds.md` | minor | Same fix |
| `frontier/hypothesis-protest-news-not-calls.md` | minor | Current grade said the parent claim records the Russian coordination channel. The claim's body does not. The statement now cites the note `enikolopov-2020-social-media-protest` |
| `frontier/frontier-crowd-safety-and-dynamics.md`, `frontier/frontier-retail-investors-and-social-finance.md`, `frontier/frontier-pandemic-collective-behaviour.md`, `frontier/hypothesis-superspreader-supply-substitution.md`, `frontier/hypothesis-science-trust-fall-is-partisan.md`, `frontier/hypothesis-synthetic-majority-perception.md`, `frontier/hypothesis-staff-guidance-cuts-delay.md` | pass | Every changed sentence matches its note |

Declined corrections: all four are rightly declined (the group-mind record, the force counts, the movements wording, the figure number).

Twins: none beyond the owner's list. `methods/fieldwork.md:127` (metro drills) and `library/bench/ruck-2019-ira-twitter-polls.md:102` (posting behaviour) were met and are already on the METH and LIB5 lists.
