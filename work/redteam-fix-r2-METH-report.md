# Red-team round 2, fix part METH: owner's report (modeler, 2026-12-30)

All three listed files changed: 2 fails, 1 twin. No grade touched. Each file is `draft`, `reviewer_agent` empty, with one `redteam_fix_r2` record.

## Per unit

| file | what changed | source it was written from |
|---|---|---|
| `methods/computational-social-science.md` (fail) | Section 4, bots bullet: rewritten in own words | OpenAlex abstract 10.1073/pnas.2013443118, opened today |
| same | Section 3: "three kinds of field test of a ranker", then two further kinds of trial: one-sitting recommender tests (Liu 2025, Ludwig 2023) and trials that change what reaches the feed without reranking (Levy 2021, Rathje 2025, Jaidka 2026). The reading below them now says "one line of field evidence" and how the two kinds fit it | The five notes; Liu full text (PMC11874454, NCBI efetch) and Levy abstract (OpenAlex) opened today; Crossref records of the two preprints opened today, both still preprints |
| same | Section 3, emotional contagion: the toxicity trial is listed as forthcoming in the American Economic Review; its figures stay tied to the working paper | AEA page for 10.1257/aer.20250068, opened today |
| `methods/forecasting.md` (fail) | Section 7, extremizing: three near records, the third from the 2019 Hybrid Forecasting Competition; the absence line is limited to a controlled test of an extremized against a plain mean; the grep was repeated today | arXiv 2412.10981v1 PDF, section 3.5 (p. 7) and section 5.1 (pp. 10-11), opened today; one shared author from the `benjamin-2023-hybrid-forecasting` note |
| `methods/fieldwork.md` (twin) | Section 3: the metro drills are no longer called unannounced; the paper's silence on warning and the two staff who knew are stated. Same fact followed in the opening paragraph and the section 7 table row | `proulx-1991-underground-evacuation-messages`, Method |

## Corrections not applied as worded

- Bots bullet: the auditor's "seen far more" is stronger than the abstract, which gives significance and no size. Written as more visibility, with a statistically significant gap.
- Liu 2025: the auditor's line puts "slanted or more extreme" and the affective result on all four experiments. The text reports the near-zero affective results for Studies 1 to 3 (sections 3.1 and 3.2). Section 3.4 reports Study 4 on policy attitudes only. The guide says so.
- Rathje 2025: "warmed out-party feeling" stands, but the gap between the parties did not move significantly (p = 0.089, note). Added.
- Levy 2021 is in the finding but not in the correction. Added, since it is a held field trial of the same kind.

## For other owners

- `library/frontier-2020s/benjamin-2023-hybrid-forecasting.md`:49 (librarian): "recalibration for overconfidence" is wrong by half. The paper corrects two errors in opposite directions: single forecasts made less extreme (too sure), pooled forecasts made more extreme (too cautious), section 3.5, p. 7. Also missing: the best slot de-extremized the pool at the start of the season and extremized it lightly by the end, and the authors say in retrospect that extremizing less marked the best human pooling rule (section 5.1, pp. 10-11). Until the note carries this, the guide cites the arXiv pages directly.
- "Working paper" label of `beknazar-yuzbashev-2025-toxic-content-engagement` elsewhere: already listed in the CLAIMS report. Nothing new.
- No other file calls the Newcastle drills unannounced (grep of `map/`, `mind/`, `cases/`, `exams/`, `synthesis/`, `applications/`, `frontier/`, `ledger/claims/`, `library/`).

## Seen, not changed (outside the list)

- `methods/computational-social-science.md`, section 3, emotional contagion: the toxicity trial stands without the two larger Nextdoor trials (`gruning-2026-nextdoor-filtering`, 100,000 users each), which found no change in the offensive posts or comments users wrote. Incomplete, not wrong.
- Advisory in the audit on `methods/forecasting.md` section 2 (2026 preprint exchange, `onken-2021-criticisms-civil-resistance`): not in the fix list, left alone.

## Checks

`python3 tools/validate.py`: 0 errors. `wording_check.py --offline --cross`: forecasting 0 hits; computational-social-science 2 hits and fieldwork 1 hit, all of 7 tokens and all in text this fix did not touch (the audit cleared the first two).

## Second key (skeptic, 2026-12-30)

No fails. All four files signed `verified`.

| file | verdict | findings |
|---|---|---|
| `methods/computational-social-science.md` | minor | Bots bullet, five added trials and the AEA status match their sources. Fixed in place: the closing contrast set `jaidka-2026-elite-effect` against Levy and Rathje as if all three scored the same thing. Its thermometer score is in-party minus out-party warmth (Research Square PDF, Methods, "Affective polarization"), so the sentence now says so. On that kind of gap Rathje was not significant either, as the guide states |
| `methods/forecasting.md` | minor | Third extremizing record matches arXiv 2412.10981v1, pp. 7, 10 and 11. Absence line is now the right width. Hypothesis grade still fits. Fixed in place: "the backcast" appeared without introduction and is now explained |
| `methods/fieldwork.md` | pass | Matches the `proulx-1991-underground-evacuation-messages` and `forssberg-2019-pre-movement-time` notes. No stale "unannounced" line left in `methods/` |
| `library/frontier-2020s/benjamin-2023-hybrid-forecasting.md` | pass | The one changed sentence matches section 3.5, p. 7 |

The owner's four departures from the auditor's wording are right against the sources: no size for the bots gap, Study 4 of Liu kept to policy views, Rathje's non-significant party gap added, Levy added.

Not blocking: the `benjamin-2023-hybrid-forecasting` note does not carry the season pattern of its best slot (section 5.1, pp. 10-11). The guide cites those pages directly, so nothing rests on the gap.
