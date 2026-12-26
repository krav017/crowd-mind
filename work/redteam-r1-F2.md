# Red-team round 1, part F2: seven frontier files

Date: 2026-12-26. Auditor: skeptic. All seven files audited from scratch. No repo file was edited except this one. No git command was run.

## Counts

- Units: 7. Pass: 5. Minor: 1. Fail: 1. Fail rate: 1 of 7 (14%).
- Fails by class: W46/W53 with W48/W52, 1 (the tic hypothesis: a yearly clinic series sits in the open full text of a paper the file read as an abstract, so two absence lines are false).
- Judgement calls: 2. J1 is the minor verdict on the theme file. J2 is the second reason on the tic file. Neither changes the fail count: without judgement calls the result is 6 pass, 0 minor, 1 fail, and the fail rate stays 1 of 7.
- Firm defects, no judgement call: 1 (T1 on the tic file, with its three twin lines).
- Hypothesis files, W51: none of the six is already tested by a held study, and each proposed test has a refute rule that is the complement of its confirm rule. One (the tic file) has an untested claim but unstated counter-evidence.
- Known wrong lines from the task message: no twin found in these seven files for dahlke-2026, fang-2025, castro-2022, holbling-2025, piccardi-2025, schroeder-2026 or koont-2024 (none of those lines is restated here). The mueller-vahl-2022 defect has a relative in the tic file (J2).
- Wording (W54): `tools/wording_check.py --offline --cross --paths` over the seven files: 3 prose hits of 7 tokens, 0 long quotes. All three are event labels (see "Wording" below). No fail.

| # | unit | verdict | class | one-line finding |
|---|---|---|---|---|
| 1 | `frontier/frontier-retail-investors-and-social-finance.md` | minor (judgement) | W30 | The echo-chamber Suspected bullet says harm is not shown and omits the return gap the cited note now holds. Every other Shown, Suspected and Unknown line matches the library. |
| 2 | `frontier/hypothesis-fact-check-selection-spread-gap.md` | pass | | Still open. One lead on the Vosoughi paper's own robustness sample could not be opened (science.org 403). |
| 3 | `frontier/hypothesis-fresh-falsehood-discernment-gap.md` | pass | | Still open. All figures match the notes. The data-repository absence line still holds. |
| 4 | `frontier/hypothesis-model-ensembles-share-errors.md` | pass | | Still open. Preprint states right today. One later outside item: a second addendum to the Khiani preregistration, 15 December 2026, no results. |
| 5 | `frontier/hypothesis-run-chatter-follows-large-exits.md` | pass | | Still open. Clock times, counts and power figures all reproduce. |
| 6 | `frontier/hypothesis-stockpiling-follows-announcements.md` | pass | | Still open. The unread-paper absence line still holds. |
| 7 | `frontier/hypothesis-tic-wave-recedes-with-restrictions.md` | **fail** | W46/W53, W48/W52 | "Neither gives a time series" is wrong: the 2023 Birmingham paper's open full text gives yearly counts (6, 22, 65, 12), and the 2025 paper gives 233 patients to December 2024. They lean against a fall. |

## How rules were applied

- Every wikilink in the seven files was resolved by script. All cited source notes are `verified: true`. Grade labels in the files equal the linked files' grades today. Notes with `status: draft` are all in the g to k range (known open item).
- For files 4 to 7 a script compared every number in every paragraph with the notes linked in that paragraph. Numbers not found were all design assumptions, dates or arithmetic of the file itself. Files 1 to 3 were compared by hand, note by note.
- Arithmetic re-run: the binomial figures of file 5 (23 clusters: cut-off 16, false confirmation 0.047, power 0.80 at 0.75 and 0.48 at two thirds; 0.73 at 25 clusters, 0.89 at 30; old rule 0.151); the standard error and power of file 7 (0.085; 0.84); the pooling identity of file 4 (G = (k - 1)/k times (1 minus error agreement): correct); the window count of file 6 (17 of 61 days).
- W51 search for each hypothesis: library grep for the topic, key terms, each cited slug and first author, then a fresh OpenAlex search (and arXiv or Europe PMC where it fits) for a direct test.
- A fail needs an opened page or a repo file. A recollection that could not be opened is listed under "not re-opened" and changes no verdict.

## Unit 7: `frontier/hypothesis-tic-wave-recedes-with-restrictions.md`: fail

### T1. A yearly clinic series exists in an open full text the file read as an abstract (W46/W53; firm)

Lines at fault:

- Searched, skeptic search of 2026-12-19 (line 258): one UK clinic reports 105 patients to March 2023 and 177 to December 2024, and "neither gives a time series".
- What is already tested (line 203): the clinic studies "do not follow new cases later", and "No population or clinic series of new cases after 2022 was found".
- Current grade (line 263): the clinic counts "give no series and change nothing".
- The same absence sentence closes four Searched bullets (lines 255 to 258).

Evidence, opened today:

- Cavanna and colleagues 2023, European Journal of Neurology, doi 10.1111/ene.15867. Abstract at https://api.openalex.org/works/doi:10.1111/ene.15867. Full text, open repository copy listed by OpenAlex: https://boa.unimib.it/bitstream/10281/417367/2/Cavanna-2023-Eur%20J%20Neurol-VoR.pdf (HTTP 200). Methods: consecutive patients of the specialist Tourette clinic in Birmingham, UK, who developed functional tics between April 2020 and March 2023. Results, first sentence: 105 patients, split by year as 6 in 2020, 22 in 2021, 65 in 2022 and 12 in 2023. The sum is 105. The paper does not say whether the year is the year of onset or of assessment. The abstract adds that 23% had an earlier primary tic disorder.
- Cavanna and colleagues 2025, Advanced Neurology, doi 10.36922/an.8525. Abstract at OpenAlex. Full text, open repository copy: https://boa.unimib.it/bitstream/10281/548063/1/Cavanna-2025-Advanced%20Neurology-VoR.pdf (HTTP 200). Methods, section 2: the same clinic; 233 consecutive patients who presented with tic-like behaviours and were diagnosed with functional tics from April 2020 to December 2024. 56 patients with Tourette syndrome and a functional overlay were left out, which gives the 177 in the abstract.

What follows from them:

- The first paper is a clinic series by year. It runs into 2023. The clinic's count was highest in 2022, the year after most restrictions in England ended, and 12 patients in the first three months of 2023 is a yearly pace of 48, above the 22 of 2021.
- The file's 177 is not the figure to set beside 105. The 105 include patients with an earlier tic disorder; the 177 exclude them. The like-for-like figure is 233. My subtraction: 233 minus 105 is 128 patients between April 2023 and December 2024, about 6 a month over 21 months, against 65 in all of 2022. This is my arithmetic across two papers, not a number either paper prints.
- Limits that the file should state with it: one national specialist clinic; patients aged 13 to 63, not girls aged 12 to 18; referral and waiting time can push 2021 onsets into later years; the inclusion wording of the two papers differs ("developed" against "presented and were diagnosed"). So it does not test condition (1), which is about primary-care first records. It is still a clinic series of new cases after 2022, and it leans against a fall to under half.

Exact correction (theorist; the librarian writes the two notes first):

1. Line 258: replace "neither gives a time series" with the yearly counts of the 2023 paper and the 233 (177 after exclusions) of the 2025 paper, marked as full texts read, with the limits above.
2. Line 203 and the closing sentence of the Searched bullets: narrow to "No population series of new cases after 2021 was found. One clinic series runs to March 2023, and a cumulative count from the same clinic runs to December 2024."
3. Add the series to "What would count against it": at one UK specialist clinic the count rose after restrictions ended and stayed above its 2021 level into 2023 and, by subtraction, 2024.
4. Current grade: drop "give no series and change nothing". The grade stays `hypothesis`; the claim on primary-care rates in 2024 and 2025 is still untested.
5. The Limits paragraph says part of the needed fall had already happened by late 2021. Add that specialist-clinic counts moved the other way, and that the two may differ because clinic assessment lags onset.

### J2. The German outbreak began before any restriction, and the file does not say so (judgement call)

- The file rests its plausibility on restriction being necessary ("If prolonged restriction ... was necessary, cases should fall once restrictions end", line 218). It cites [[pringsheim-2021-functional-tic-like-behaviors]] for placing the wave in the pandemic.
- A held source says otherwise for Germany. The open full text of [[mueller-vahl-2022-social-media-illness]] (PMC9014744, read today through https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9014744&rettype=xml) dates the launch of the YouTube channel to 21 February 2019 and the first patient at the Hannover clinic to May 2019, about three months later. That is ten months before the first lockdown. The note itself does not carry these dates (it says the full text was not opened), so the file's author could not have taken them from the note.
- The registry the file does cite covers patients seen from the last quarter of 2019 ([[martino-2022-functional-tic-registry]], section Method; abstract re-read at OpenAlex today). The file does not mention that the window opens before the pandemic.
- In England the population rate was flat through 2019 and rose from mid-2020 ([[jack-2023-tic-incidence-covid]]), so the English claim is not refuted. But the strongest evidence against "restriction was necessary" is held and unstated.
- Correction: add to "What would count against it" or "Rival explanations" that the German clinic saw its first cases in May 2019 and the registry window opens in late 2019, both before any restriction; cite the note once the librarian has added the dates. The same article gives a view count for the German channel (315,826,001 views of 336 videos by 2 January 2022), which may help the view condition as a source type; it is one German channel, not UK tic-tagged views.
- This is a judgement call because the restated hypothesis is about English rates in 2024 and 2025, and the missing fact is in the source's full text, not in the note.

### Also checked on this file, and right

- Jack 2023, open full text (PMC9932691, Europe PMC, read today): 3,867,709 people; 2.5, 10.3 and 13.1 with the boys' 13.4, 13.2 and 15.1; monthly 2.0, 4.5, 11.5, about 20, and the March 2021 peak near the end of the third lockdown; restrictions to April 2021. All match. The by-eye figure readings (about 9; 15 to 16; 9 to 11) were not re-read from the figure.
- Martino 2022 abstract: 294 patients, almost 60% exposure, 66% anxiety. Hartung 2025 abstract: 30 patients, social media time no predictor. Bartholomew 2012 abstract page: slow motor type. Step 4 note: 12 July and 19 July 2021. All match.
- "Found 11 notes" on tics: 11 are held today.
- The uncited held tic notes (arbuckle-2022, conelea-2022, olvera-2021, radhakrishnan-2022, mueller-vahl-2022) hold no population rate after 2021 and no series of cases against views.
- Fresh search today (OpenAlex, seven queries from mid-2022, and title-and-abstract screens of 100 "functional tic" and 140 "tic-like" works; Europe PMC, two queries): no population series after 2021 found. So the primary-care claim is still untested.
- Power: standard error 0.085 and power 0.84 reproduce.

## Unit 1: `frontier/frontier-retail-investors-and-social-finance.md`: minor (judgement call J1)

- Line 182, Suspected, "Investors build echo chambers": "Selective following is shown; harm from exposure is not (searched: [[cookson-2023-echo-chambers]], sections Key findings and Replication and critique ...)".
- The note's Key findings, extended on 2026-12-20 from the February 2022 working paper, now hold a return result: a bullish declaration is followed by abnormal returns 1.88 percentage points lower than a bearish one over 5 trading days, and the gap is larger, 2.33 points, where the user's feed was less varied (Table 11, p. 56). The note's critique section says this is a correlate, not a causal effect of exposure.
- So the bullet's causal hedge is right, but a reader takes it to mean the study has nothing on returns, and the searched list names the section that holds the result. W30: the bullet was not updated when the note grew.
- Correction: "Selective following is shown. Users with less varied feeds also earned less after their calls (1.88 points lower over 5 days for a bullish call, 2.33 with no spread in the feed; working-paper version, Table 11). Follow choices were not assigned, so harm caused by exposure is not shown."
- Smaller slip, same file, line 213: the finfluencer hypothesis is summarised as follower growth "over the 3 months after" the window; the hypothesis file says the 3 months that start one month after it.

Checked and right: Shown 1 to 5, every Suspected and Unknown line, against 40 notes. All numbers match. Shown 3 words the Reddit studies fairly: two teams with no shared author, a third paper that shares authors with both, one event, contested. No held study answers an Unknown (library grep for GameStop, Robinhood, WallStreetBets, meme, bank run, stablecoin, Terra, crypto, finfluencer, StockTwits, Seeking Alpha, gamification, neobroker, brokerage, copy trading). The koont-2024 duration line is not restated here. Records today: kalda-2021, benmelech-2023, koont-2024, kelly-2025, kakhbod-2023, hirshleifer-2026, jin-2026 and cipriani-2024 are still working papers with no journal version on OpenAlex or Crossref; cookson-2026 and liu-2026 are in the Journal of Financial Economics; none retracted. Absence lines retried: Wang and Yang 2026 (doi 10.1016/j.finmar.2026.101098) and Hasso 2022 (doi 10.1016/j.frl.2021.102140) still serve no abstract.

## Units that pass

### 2. `hypothesis-fact-check-selection-spread-gap.md`

- Every statement matches its note (vosoughi-2018, juul-2021, drolsbach-2023, cinelli-2020, mosleh-2025, mosleh-2024, allen-2024, prollochs-2021). The Drolsbach arXiv full text (2205.13673v4) was read: the 36.62% comes from a model with follower controls, and its author comparison with the expert-checked set is not a test of this claim.
- Held notes not cited and read for a test (stein-2023, bagchi-2024, tay-2026, bergeron-boutin-2026, thorp-2024, jaidka-2026, gonzalez-bailon-2023): none tests part (a) or (b). Fresh OpenAlex search today, three queries from mid-2025: nothing nearer.
- Records: mosleh-2025, drolsbach-2023, juul-2021, cinelli-2020, allen-2024 not retracted; no update notice on vosoughi-2018 or mosleh-2025.
- Open lead, see "Not re-opened".

### 3. `hypothesis-fresh-falsehood-discernment-gap.md`

- All figures match aslett-2023, godel-2021 and pfander-2025. The costello-2026 and dechene-2010 lines say no more than their notes.
- Library grep and four fresh OpenAlex queries today: no study compares fresh and old items in the same readers.
- The Aslett data repository still returns HTTP 403 from this session, so the file's "did not open" line holds. Not worked around.

### 4. `hypothesis-model-ensembles-share-errors.md`

- Seven works counted, seven listed. Every number is in the cited note. Abstracts re-read today for Abels 2025, Douven 2026 and Barrie 2025: all match.
- Publication states today, arXiv API: Spiro 2026 version 1 only, one author; Kim 2025 version 1, accepted at ICML 2025; ForecastBench version 5; Barrie 2025 version 1, no journal reference; Kontalexi 2026 version 1. The file's wording ("a preprint with one author", "a reply, posted as a preprint") is right.
- Held notes not cited: benjamin-2023-hybrid-forecasting uses time-series models, not language models, and is in the theme file; liu-2025, passaro-2026, mehdizadeh-2026 and go-2026 do not forecast. None tests the claim.
- Fresh search today (OpenAlex, seven queries from mid-October 2026; arXiv, three queries by date): no study compares pooling gain between equal-size human and model panels.
- Khiani 2026: "no results were posted by 13 December 2026" still holds on Zenodo today. A later item exists; see "Outside finds".

### 5. `hypothesis-run-chatter-follows-large-exits.md`

- The Terra clock times and amounts, the bank payments figures, the bitcoin wallet bands and the Chicago Fed pages all match their notes.
- "Three library studies of financial runs order anything in time": the other held run notes (federal-reserve-2023, fed-oig-2023, rose-2023-speed-size, benmelech-2023, koont-2024, jiang-2024, fsoc-2022, cftc-2022-ftx) were read for a post series beside a flow series. None has one; the Inspector General's report has one unsourced clause with no time.
- Outside finds still have no notes and no newer version (arXiv API: 2612.14298 version 1; 2606.07442 version 2 of June 2026). Four fresh OpenAlex queries: no direct test.

### 6. `hypothesis-stockpiling-follows-announcements.md`

- All figures match keane-2021, oconnell-2021, rose-2023-walmart, brackley-2025, nagy-2025 and bentall-2021. Abstracts re-read today for O'Connell, Nagy and Rose.
- Every held note on panic buying or stockpiling is cited. None sets regional announcement windows against local coverage on purchase data.
- Absence line retried: Chua and Tsiaplias 2024 (SSRN doi 10.2139/ssrn.4816459) still has no abstract on OpenAlex or Crossref. Their 2026 Oxford Bulletin paper's abstract is about grocery prices, as the file says.

## Wording (W54)

`tools/wording_check.py --offline --cross --paths <seven files>`: 3 prose hits, each 7 tokens, each shared with the open text of a note the file links; 0 long quotes; 13 exempt number or name runs.

- File 6, line 178: the Prime Minister's public instruction on contact and travel. Already classed `generic` in `work/cross-triage-rest.md` line 50.
- File 7, line 207: the timeline chart's label for the school return. An event label. Rewording it ("pupils in England were due back in school on 8 March 2021") removes the run.
- File 7, line 91, frontmatter review text: a 7-token run from the Jack paper about the third lockdown. Not body text.

None is a copied sentence. No verdict rests on them.

## Not re-opened

- **Vosoughi 2018, full text (science.org, HTTP 403; no open copy on OpenAlex or Unpaywall).** Unverified recollection, not evidence: the paper reports a robustness check on a second set of rumour cascades that no fact-checking organisation had verified, labelled by student annotators, with similar results. If that is right, file 2's line "The sample holds only stories that fact-checkers chose to check" and its why-open point 2 are too wide, and the held study has itself probed part (a). The MIT research brief that was opened does not mention the check. Request to the librarian: open the Science full text or its supplement through a route that works, and add the check to the vosoughi-2018 note or record that it is not there. Until then file 2 passes.
- OSF registration x6kqg and project 965dz: HTTP 403 today. The Khiani "no results" line was re-checked on Zenodo only.
- Aslett data repository on GitHub: HTTP 403 (access not enabled for this session).
- Europe PMC full-text endpoint returned HTTP 500 for PMC9014744 and PMC9129092; both were read through NCBI efetch instead.
- Juul 2021 full text: NCBI returned a stub; not read.
- Jack 2023 figure: the by-eye monthly values were not re-read from the figure.
- Douven 2026, ACM version of record: not tried today; the note records a 403.
- Full-text figures behind the notes of Spiro, Karger, Schoenegger, Keane, Brackley, Cipriani and Liu were checked at note level only today.
- Wang and Yang 2026, Hasso 2022, Chua and Tsiaplias 2024: still no abstract served.

## Outside finds (no notes; W40/W57)

- Cavanna and colleagues 2023, doi 10.1111/ene.15867, and Cavanna and colleagues 2025, doi 10.36922/an.8525: both need notes; see T1.
- Mueller-Vahl article and reply, open full texts: the article dates the first Hannover patient to May 2019 and says about half the patients were male; the reply reports 32 patients analysed and a further Tourette diagnosis in 47%. The note should carry these (librarian; same item as the known wrong line).
- Khiani preregistration, Zenodo version 1.3-addendum-2, doi 10.5281/zenodo.25258818, posted 15 December 2026 (record and addendum file opened today). No results. It logs deviations 25 to 30: two models retired, so the primary panel ends at seven models with one within-family pair; two hypotheses are now judged on the questions asked before 10 October 2026 with all nine models; 299 of 959 filing questions cannot resolve by the freeze. The khiani-2026 note (last checked 2026-12-13) should add it. File 4's "nine models from six vendors" is still the registered plan; a clause on the seven-model primary panel would keep it current.
- Fresh titles seen in the file 4 search, abstracts read, not tests of the claim: arXiv 2612.33534 (whether models forecast inductively), doi 10.31234/kcape (combined model forecasts of experiments, no human panel), arXiv 2611.12834 (interviews with bot builders).
- Tic literature, abstracts read today, none with an incidence series: Mueller-Vahl and colleagues 2023 (doi 10.1002/mdc3.13932, 71 patients with Tourette syndrome and functional tics); Nilles and colleagues 2023 (doi 10.1111/ene.16051, 83 patients followed to April 2023); Mathew and colleagues 2023 (doi 10.1176/appi.neuropsych.20220186); Andersen and colleagues 2026 (doi 10.1016/j.pediatrneurol.2026.02.007); Gary and colleagues 2026 (doi 10.3389/frcha.2026.1936806, 39 studies).
- File 2 search: PMC10927527 (2024), on producer strategies and engagement with misinformation; title seen, not read.

## Requests

- Librarian: notes for the two Cavanna papers; add the May 2019 date, the sex split and the reply's figures to mueller-vahl-2022; add addendum 2 to khiani-2026; open the Vosoughi full text.
- Theorist: the five corrections under T1, the addition under J2, and the echo-chamber bullet in the theme file.
