# R4 part 3: fails and in-place fixes (skeptic, 2026-12-26)

Scope: 13 draft files in `frontier/`, 4 in `mind/`, 2 in `exams/`, and the re-sign of `library/frontier-2020s/ferguson-2025-social-media-experiments.md`.

`frontier/README.md` matches the grep for `status: draft` only because its template block holds that line. It has no frontmatter and was not touched.

## Verdicts

| file | record | verdict |
|---|---|---|
| `frontier/frontier-collective-intelligence-and-forecasting.md` | `skeptic_recheck_p8` | pass |
| `frontier/frontier-feeds-and-polarization.md` | `skeptic_recheck_p8` | **fail**, stays draft |
| `frontier/frontier-generative-ai-and-synthetic-crowds.md` | `skeptic_recheck_p8` | pass |
| `frontier/frontier-misinformation-and-correction.md` | `skeptic_recheck_p8` | pass |
| `frontier/frontier-pandemic-collective-behaviour.md` | `skeptic_recheck_p8` | pass |
| `frontier/frontier-retail-investors-and-social-finance.md` | `skeptic_recheck_p8` | pass |
| `frontier/hypothesis-hostile-content-dose.md` | `skeptic_recheck_p8` | pass |
| `frontier/hypothesis-hostility-edge-from-ranking.md` | `skeptic_recheck_p8` | pass |
| `frontier/hypothesis-model-ensembles-share-errors.md` | `skeptic_recheck_p8` | pass |
| `frontier/hypothesis-network-level-feed-effects.md` | `skeptic_recheck_p8` | pass |
| `frontier/hypothesis-science-trust-fall-is-partisan.md` | `skeptic_recheck_p8` | pass |
| `frontier/hypothesis-synthetic-majority-perception.md` | `skeptic_recheck_p8` | pass |
| `frontier/review.md` | `skeptic_recheck_p8` | **fail**, stays draft (table rows updated, below) |
| `mind/00-identity.md` | `skeptic_recheck_p8` | minor (three label edits in place, below) |
| `mind/playbooks/detect-capitulation.md` | `skeptic_recheck_p8` | pass |
| `mind/playbooks/explain-a-market-move.md` | `skeptic_recheck_p8` | pass |
| `mind/playbooks/explain-a-viral-event.md` | `skeptic_recheck_p8` | pass |
| `exams/exam-explain-markets-and-digital.md` | `skeptic_recheck_p8` | pass |
| `exams/exam-evidence-and-dead-claims.md` | `skeptic_recheck_p8` | pass |
| `library/frontier-2020s/ferguson-2025-social-media-experiments.md` | `skeptic_resign_r5b_p8` | **fail**, stays draft |

Totals: 16 verified (15 pass, 1 minor), 3 failed of the 19, plus the Ferguson note failed.

## Fail 1: `frontier/frontier-feeds-and-polarization.md` and `frontier/review.md` (owners: librarian first, then theorist)

One defect, two twins. It is the W48 class, reached through W30: a count of studies that a held source contradicts, because the note for that source was written from its abstract.

The lines:
- Theme file, Unknown, Behaviour: "Two studies of platform access, not of ranking, measured votes: one randomized trial and one natural experiment."
- `review.md`, section 2 (Algorithmic feeds), Unknown, Behaviour after a feed change: "One randomized test of votes exists, and it changes access to the platform, not its ranking." The bullet states its scope as platform-level changes in the library, leaving a platform included.

What contradicts them. The library holds `allcott-2020-welfare-effects-social-media`, the 2018 Facebook deactivation trial. Both files cite it. Its note has no vote line. The paper has one. Opened today: `https://web.stanford.edu/~gentzkow/research/facebook.pdf` (200; the authors' copy dated 8 November 2019, 122 PDF pages; not the journal's version of record, so check page numbers against the AER print if that is opened).

- p. 3: no detectable effect on political engagement, measured by voter turnout in the midterm election and by clicks on emailed links to political causes. The outcomes list on the same page includes administrative voting records.
- p. 21: by Appendix Tables A10 and A11, the point estimate for turnout is three percentage points up in the administrative data and three points down in the self-reported data; neither differs from zero statistically.
- Online Appendix, pp. 19 to 21: participants were matched to the L2 voter file, with an overall match rate of 81 percent; the null holds in three samples.
- Online Appendix p. 22, Table A10, row "Voted" (administrative records): 0.03, standard error 0.03, unadjusted p = 0.32. Online Appendix p. 23, Table A11, row "Voted (self-report)": -0.03 (0.02), unadjusted p = 0.18.
- Vote choice, p. 21 and Table A11: on "Voted Republican", a secondary outcome that scores strength of preference for the Republican congressional candidate, the estimate is -0.04 (0.02), unadjusted p = 0.06, adjusted 0.08. The authors call it marginally significant and note that it was labelled secondary in their analysis plan.

So the library's sources hold two randomized deactivation trials with a turnout outcome, not one, and both turnout results are nulls. The 2018 trial also has a vote-choice item that falls short of the usual threshold. The two trials share their lead authors and are one line of evidence.

Corrections, in order.

1. Librarian, `allcott-2020-welfare-effects-social-media`: add the turnout result to Key findings from an opened full text, with page locators, and say which copy was read. State the null as not detected: the note should carry the two point estimates and their standard errors, and no claim of "no effect". Then grep every citer (W30): `cases/digital/meta-election-studies-2020`, `affective-polarization`, `algorithms-drive-polarization`, `social-media-harms-teen-mental-health`, the two Asimovic notes, `allcott-2024-deactivation-2020-election`, `braghieri-2022`, `boxell-2017`, `hypothesis-network-level-feed-effects`, the two files here.
2. Theorist, theme file, Unknown, Behaviour. Replace the count sentence with one that starts from the extended note, for example: "Three studies of platform access, not of ranking, measured votes in the library: two randomized deactivation trials by overlapping authors and one natural experiment." Add the 2018 result after the 2020 one, with its locator. Keep the dated search records as they are and add a new dated line; the 2026-12-19 line ("the deactivation note as the only platform experiment with a turnout result") was true of the notes on that day.
3. Theorist, `review.md`, same bullet. Replace "One randomized test of votes exists" with a sentence that names both trials and says they share authors. In the search record, "9 notes, two with a vote outcome under a change in platform access" needs a dated follow-up line.
4. Theorist, theme file, Shown item 2. Cut the clause "; the claim file is a draft awaiting its countersign". The librarian countersigned `time-ordered-feed-leaves-affective-polarization-unchanged` today and it reads `status: verified`. (`review.md` and `mind/00-identity.md` do not carry the clause.)
5. Start each twin from the note once it is extended, not from this file (W55).

Outside find, no note, not to be cited as support (W40, W52). Fujiwara, Müller and Schwarz, "The Effect of Social Media on Elections: Evidence from the United States", Journal of the European Economic Association, doi 10.1093/jeea/jvad058 (abstract read at `https://api.openalex.org/works?search=` for the title, 200). A natural experiment: county variation in Twitter use, instrumented by early adoption at the 2007 South by Southwest festival. By its abstract, Twitter lowered the Republican vote share in the 2016 and 2020 presidential elections and had limited effects on Congressional and earlier presidential elections. It bears on the same bullet: the theme file's sentence "The natural experiment is outside the United States" is true of the library and not of the literature. Librarian request: a note. Until then the bullet should name it as a find with no note.

Everything else changed in these two files in phase 8 was checked and holds. The records in each file list what was compared.

`review.md`, done in place as instructed: the six hypothesis rows set to `draft` in phase 8 are back to `verified` (all six files passed), and the table's intro sentence now reads "all 24 are verified", with the two reopening dates kept as history. Bins against claims: the time-ordered feed item stays under Shown with its `(contested)` label and the open check stated; the file's legend allows a contested label on a Shown item, and the item names two independent teams, one study large and preregistered. Orchestrator's call if the ledger rule (an unread correction leaves a leg uncounted) should also move the item to Suspected; the legend as written does not require it.

## Fail 2: `library/frontier-2020s/ferguson-2025-social-media-experiments.md` (owner: librarian)

The rewrite did what `work/recheck-r4-part1-fails.md` asked. All six corrections are made and each was checked against a page re-opened today:

- `https://api.openalex.org/works/doi:10.1037/ppm0000541` (200, not retracted): the Thesis scope (users, no age group, doubt about causal designs), the Method design line, the six abstract bullets and the correction notice all match the abstract. The abstract gives no count of studies, no d and no interval.
- `https://api.crossref.org/works/10.1037/ppm0000541` (200): 14(2), 201-206, issued 2025-04, record created 2024-05-02, no abstract, correction 10.1037/ppm0000586 dated 2025-02-03.
- Crossref and OpenAlex for 10.1037/ppm0000586 (200): page 328, type erratum, no abstract.
- Thrul abstract (OpenAlex, 10.1037/ppm0000574): 27 studies, seven excluded, d = -0.175 and d = 0.156.
- Haidt and Rausch chapter page, Exhibit M (200): 27 studies, d = 0.088, interval -0.018 to 0.197, and the citation of p. 205.
- LeMahieu abstract (OpenAlex): preregistered, ten studies, N = 4,674, no significant effect on positive affect, negative affect or life satisfaction, no effect of duration.
- `wording_check --offline --notes` and `--cross`: 0 prose hits, 0 quote-rule hits.

It fails on the one later item the note still calls unread (W50).

Opened today: `https://api.openalex.org/works/doi:10.2139/ssrn.5224958` (200). OpenAlex resolves the SSRN DOI to work W4409639536, which now has a published version and an abstract: Rausch and Haidt, "Why Ferguson's meta-analysis should not be used to inform debates on social media's impact on depression and anxiety: Commentary on Ferguson (2024)", Psychology of Popular Media 16(1), 85-89, doi 10.1037/ppm0000662. Crossref for that DOI (200): record created 2026-12-17, issued 2027-01, no abstract. The OpenAlex record was last updated 2026-12-19.

Corrections needed, each from the OpenAlex abstract:

1. **Replication and critique, the commentary sentence.** "An SSRN commentary ... its text was not opened" is stale. Describe the item as what it now is: a commentary in the same journal (16(1), 85-89, doi 10.1037/ppm0000662), with the SSRN preprint as its earlier version. Say the abstract was read and the full text was not.
2. **What the abstract argues.** In own words: the review mixes methods, durations and outcomes so that its pooled result cannot be interpreted; it reports no result for experiments that only reduce time on social media; it folds depression and anxiety into composite outcomes; it mixes short abstention studies with longer reduction studies and misreads one-day experiments. The abstract also lists flaws of method: errors in data extraction, errors in study selection, lack of transparency, and corrections it calls inadequate. Keep "same critics as the chapter": it is not an independent voice.
3. **The erratum line.** The note says no opened page tells which numbers changed. That still holds. Add that the commentary's abstract calls the corrections inadequate, without saying how.
4. **Key findings, the adolescent bullet.** "This is the only opened page that ties the word adolescent to the paper" is no longer true. The commentary's abstract also quotes p. 205 for the adolescent conclusion. Both pages come from the same two authors, so the line should say two opened pages, one pair of authors, and page 205 itself still unopened. The single allowed quote is not needed; paraphrase.
5. **Dates.** Crossref gives the commentary's issue as January 2027 and its record as created on 2026-12-17. Record what the pages say and do not call it published in a year that has not begun; "in press, issue dated January 2027" matches the records.
6. Run `python3 tools/wording_check.py --offline --notes ferguson-2025-social-media-experiments` after the edit. The commentary's abstract is not yet in the wording cache, so compare the new sentences with it by hand.

Twins to re-read after the note changes (W49): `haidt-2026-social-media-harm`, `thrul-2025-reanalysis-abstinence-length`, `lemahieu-2025-social-media-abstinence`, and the ledger claim `social-media-harms-teen-mental-health`. Any line there that calls the commentary an SSRN preprint with unread text goes stale with this fix. A grep for `ssrn.5224958` finds the DOI only in the Ferguson note today.

## Minor, fixed in place: `mind/00-identity.md` (owner: theorist; second key wanted under W34)

"What is solid" against the ledger. The claim files and `ledger/LEDGER.md` grade 7 claims solid today: `asch-minority-yields-to-wrong-majority`, `dense-crowds-move-collectively-without-intent`, `forecasting-accuracy-differences-persist`, `identification-predicts-collective-action-participation`, `lab-cascades-form-but-subjects-under-follow`, `minimal-group-favouritism`, `untrustworthy-source-volume-is-concentrated`. The list links all 7 and no other ledger claim. `loss-aversion` is out, and the time-ordered feed claim sits under Working positions as contested. On ledger claims the list matches exactly.

The slip. The list also links 5 model cards graded solid (`ingroup-and-outgroup`, `prospect-theory`, `debunking`, `framing-effects`, `small-world-networks`), and the lead sentence called every entry a claim the ledger grades solid. The ledger has no claim for four of them. Before today `prospect-theory` sat inside the loss-aversion bullet; with that claim gone it stood alone as if it were a ledger claim.

- Old: `These are the narrow claims the ledger grades `solid`. Each is narrower than its popular version.`
- New: `These are the narrow claims the ledger grades `solid`, with the model cards graded `solid`. Each is narrower than its popular version.`
- Old: `- Choice under stated odds follows [[prospect-theory]] (`solid`).`
- New: `- A card, not a ledger claim: choice under stated odds follows [[prospect-theory]] (`solid`).`
- Old: `- Corrections move belief toward the facts and seldom backfire: [[debunking]] (`solid`).`
- New: `- Three more cards, not ledger claims. Corrections move belief toward the facts and seldom backfire: [[debunking]] (`solid`).`

No grade, link, number or claim changed. If the orchestrator reads "match the ledger exactly" as "ledger claims only", the stricter fix is the theorist's: move the card-only bullets to a list of their own.

## Notes for the orchestrator

- `frontier/hypothesis-hostile-content-dose.md`, What is already tested, item 6, says the time-ordered feed "left affective polarization unchanged". The line is older than phase 8 and was not part of this recheck. The ledger claim now words the same result as "no statistically significant change". A twin to align at the next theorist pass; it carries no grade label.
- `ledger/claims/loss-aversion.md` still says "the largest pooled dataset" (reported in part 1). The exam and the mind files say "larger" or give no superlative.
- Cited notes that are `verified: true` and still `status: draft` for an owed signature: `holliday-2025-depolarization-hard`, `howard-2018-ira-polarization-report`, `karger-2025-forecastbench`, `kim-2025-correlated-llm-errors`, `guess-2023-feed-algorithms`. The passes here were made against the notes as they stand and, for every new outside figure, against a page re-fetched today. `validate.py` will warn on those links until the signatures are written.
- Crossref answered 429 three times today before serving a record. A pause of a few seconds and a plain client name was enough.
