# R4 part 1: fails and in-place fixes (skeptic, 2026-12-26)

Scope: draft guides in `methods/`, the draft manual in `applications/`, and three library notes reworded today.

## Verdicts

| file | record | verdict |
|---|---|---|
| `methods/computational-social-science.md` | `skeptic_recheck_p8` | pass |
| `methods/evidence-literacy.md` | `skeptic_recheck_p8` | minor (one fix in place, below) |
| `methods/forecasting.md` | `skeptic_recheck_p8` | pass |
| `applications/sales/crowd-patterns-in-sales.md` | `skeptic_recheck_p8` | pass |
| `library/bench/festinger-1952-deindividuation.md` | `skeptic_resign_p8` | pass |
| `library/bench/kruglanski-2014-significance-quest.md` | `skeptic_resign_p8` | pass |
| `library/frontier-2020s/ferguson-2025-social-media-experiments.md` | `skeptic_resign_r5_p8` | **fail**, stays draft |

`methods/README.md` and `applications/README.md` match the grep only because their template block contains the line `status: draft`. They have no frontmatter and were not touched.

## Fail: `library/frontier-2020s/ferguson-2025-social-media-experiments.md` (owner: librarian)

Today's rewording of the Thesis sentence changed no meaning. The note fails on what the abstract shows once it is opened.

Opened today:
- `https://api.openalex.org/works/doi:10.1037/ppm0000541` (200): `is_retracted` false; an abstract is served, with a correction notice at its head.
- `https://api.crossref.org/works/10.1037/ppm0000541` (200): no abstract; `updated-by` lists the correction `10.1037/ppm0000586`, dated 2025-02-03; issued 2025-04.

Corrections needed, each from the OpenAlex abstract:

1. **Method, absence line.** "Crossref and OpenAlex hold no abstract" is no longer true. Write: Crossref holds no abstract; OpenAlex serves one (opened 2026-12-26). Keep the dated line about the 2026-12-13 attempt as history. Add the OpenAlex URL to what was opened.
2. **Method, design.** The abstract says the experiments reviewed are ones in which an experimental group refrains from social media for some time and is compared with a control group using it as normal. State that from the abstract, not from the critics.
3. **Thesis, second sentence (the one reworded today).** The abstract does not name adolescents. It speaks of the mental well-being of users, and says it is unclear whether these study designs can answer causal questions. Rewrite the sentence to that scope, or keep "adolescents" only with a source that says it and a locator.
4. **Key findings.** Add what the abstract states: every study, whatever its outcome, has a demand-characteristics weakness; the pooled evidence for a causal effect was statistically no different from zero; heterogeneity between studies was large; studies with citation bias gave larger effect sizes, which the author reads as a research expectancy effect. The abstract gives no number of studies, no d and no interval, so 27 studies and d = 0.088 (-0.018 to 0.197) stay attributed to the Thrul abstract and the Haidt and Rausch chapter. "The direction of the sign of d in the original paper was not confirmed" still holds.
5. **Replication and critique, correction.** "its content was not read" is stale for the notice. The abstract carries it: an erratum was reported online on 3 February 2025; several reported sample and effect sizes were wrong in the original data set; the notice calls the errors minor and says they do not change the direction or conclusion. The erratum's own text (10.1037/ppm0000586) is still unread; say so.
6. Own words only. The abstract is now in the wording cache, so run `python3 tools/wording_check.py --offline --notes ferguson-2025-social-media-experiments` after the rewrite.

Twins to re-read after the note changes (W30, W49), found by grep of the slug: `thrul-2025-reanalysis-abstinence-length`, `haidt-2026-social-media-harm`, `lemahieu-2025-social-media-abstinence`, `valkenburg-2022-umbrella-review`, `allcott-2020-welfare-effects-social-media`, `braghieri-2022-social-media-mental-health`, and the ledger claim `social-media-harms-teen-mental-health`. Any line there that says the Ferguson abstract or the correction could not be read goes stale with this fix.

## Minor, fixed in place: `methods/evidence-literacy.md` (owner: modeler; second key wanted under W34)

Section 7, count-rule bullet. "A 2025 re-analysis of the largest pooled dataset" carried a superlative with no opened page behind it. The Brown abstract (OpenAlex, 10.1257/jel.20221698) says large-scale: 607 estimates from 150 articles. The walasek-2024 note calls Brown the larger meta-analysis. The RePEc abstract of the 2025 paper says it re-analysed the Brown dataset.

- Old: `A 2025 re-analysis of the largest pooled dataset put the coefficient near 1.07`
- New: `A 2025 re-analysis of the larger pooled dataset, the one in [[brown-2024-loss-aversion-meta-analysis]], put the coefficient near 1.07`

No number, grade or direction changed. One wikilink was added, to a note with `status: verified`.

Twin not fixed (outside this list): `ledger/claims/loss-aversion.md`, Why this grade, paragraph "Why contested and not solid", says "A re-analysis of the largest pooled dataset". Same slip; the skeptic owns that file and the librarian countersign is owed on it.

## Notes for the orchestrator

- Cited notes that are `verified: true` but still `status: draft`: `guess-2023-feed-algorithms`, `grossmann-2023-societal-change-forecasts` (g-k signatures owed), `haidt-2026-social-media-harm`. The two guides were checked against abstracts re-fetched today, so the passes do not rest on those signatures. `validate.py` will warn on the links until they are signed.
- Ledger files linked from the passed guides and still draft: `loss-aversion`, `forecasting-skill-is-real-and-trainable`; card `loss-aversion-model`.
- `brief-resign-library.md` gives the date 2026-12-20; today's date, 2026-12-26, was used in every record.
