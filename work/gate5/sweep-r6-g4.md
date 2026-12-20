---
id: sweep-r6-g4
type: note
title: Gate 5 round 6 full-text sweep, group g4 (four hypothesis files)
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-20
---

# Full-text sweep, group g4 (report only)

Brief: `work/gate5/sweep-r6-fulltext.md`. No file under `frontier/`, `library/`, `map/`, `ledger/` or `cases/` was edited. No git command was run. All requests used the client name `research-client/1.0`. No bot challenge was solved, no user-agent was spoofed and no web-archive copy was requested. Downloads sit in the scratch directory, one directory per text, apart from scripts, and were read with `python3 -I`. Slugs are written in backticks, not as wikilinks.

Scope freeze (owner decision 2026-12-20): no fix below asks for a new note. Where a study without a note matters, the fix narrows the file's sentence to what the library holds and names the study as an outside find with a `(searched: ...)` record. Extending an existing note from its full text is allowed and is asked for.

Known items not re-derived: the Dim 2025 popularity result is open as r6-fixlist item 5; it is recorded here as F3-1 with the table checked, nothing more. `kakhbod-2023-finfluencers` full texts: tried once, refused again (W24).

## Summary

| file | verdict | worst severity | findings |
|---|---|---|---|
| `frontier/hypothesis-blind-first-forecast-gain.md` | finding, partial (2 texts unopened) | material | F1-1 to F1-4 |
| `frontier/hypothesis-exchange-helps-mean-hurts-vote.md` | finding, partial (1 text unopened) | material | F2-1 to F2-4 |
| `frontier/hypothesis-finfluencer-audience-ignores-accuracy.md` | finding, partial (1 text unopened) | material (known item) | F3-1, F3-2 |
| `frontier/hypothesis-forum-fame-dilutes-signal.md` | finding, partial (3 texts unopened) | material | F4-1 to F4-3 |

No finding is fatal: in all four files the hypothesis as posed is still unanswered. Seven findings are material: F1-1, F1-2, F2-1, F2-2, F3-1, F4-1, F4-2.

The finding with the largest effect is F1-2 with F1-1. Two notes cited as separate studies in file 1 (`simoiu-2019-wisdom-at-scale` and `kontalexi-2026-mean-vs-median`) describe one randomized experiment. Its public data include 60 binary event forecasts outside earnings (Oscars, business, politics), randomized between a shown running median and no display. In all three of those domains, the shown median scored slightly above the no-display control (point estimates, read from a figure). That points toward the file's Refutes side, and the file must report it. It is not a platform test, so the hypothesis stands. The pattern is the same as r6-fixlist item 3: a public, randomized dataset already holds the contrast the test proposes.

Second largest: F4-1. Dim 2025 does split skill by author tenure on Seeking Alpha research articles. Authors with longer tenure were less often of the high-skill type, and skilled authors joined as the platform grew. File 4 says only three studies split by tenure and calls Dim "context, not a test of tenure".

Numbers marked "my arithmetic" were computed by me from figures printed in the source. Values marked "read by eye" come from a figure image I opened. Everything else was read at the place named. Page numbers are printed pages unless "PDF page" is written.

---

## File 1: `frontier/hypothesis-blind-first-forecast-gain.md`

Verdict: **finding, partial.** Two notes cited as separate studies share one dataset. That dataset holds a randomized contrast between median display and no display on binary event forecasts, and it is public. Two texts unopened.

### Texts opened

| source | URL opened | HTTP | what was read |
|---|---|---|---|
| Simoiu 2019 (`simoiu-2019-wisdom-at-scale`) | `https://ojs.aaai.org/index.php/HCOMP/article/download/5271/5123` (from OpenAlex locations) | 200 | whole paper, 9 PDF pages (printed pp. 171-179), including Tables 2 and 3 and the data statement |
| Kontalexi 2026 (`kontalexi-2026-mean-vs-median`) | `https://arxiv.org/html/2612.17048` (v1) | 200 | whole text: sections 3.1 to 3.5, Table 1, appendix A.5 and A.6 captions |
| Kontalexi 2026, Figure 7 image | `https://arxiv.org/html/2612.17048v1/media/WOC_error_per_c.png` | 200 | read by eye |
| Frey and van de Rijt 2021 (`frey-2021-sequential-wisdom`) | `https://pure.rug.nl/ws/files/201842991/mnsc.2020.3713.pdf` (version of record, Groningen repository) | 200 | pp. 4273-4282: model, laboratory and online experiments, Tables 1 and 2 |

### Unopened

- `da-2020-harnessing-wisdom-crowds`: the only open location in OpenAlex is SSRN (abstract 2731884). It returned 403. Not worked around.
- `markou-2025-fda-voting-protocols`: SSRN (abstract 4433822) returned 403.
- `stein-2023-realtime-user-ratings` and `becker-2019-wisdom-partisan-crowds`: their notes record a full-text read, so they were skipped.
- Simoiu data repository (`github.com/stanford-policylab/wisdom-of-crowds`, named on p. 179): GitHub access is blocked in this session (HTTP 403). The repository is described here only as the paper states it.

### Confirmed against full text (no change needed)

- Frey 2021, laboratory: 192 participants, groups of 10 to 14, 30 two-option questions answered in sequence (p. 4277). Correct majorities were 89.5% without visible counts and 80.0% with them (Table 1, p. 4279; Wilcoxon signed-rank, n = 8 sessions, p = 0.014). Individual accuracy rose from 71.2% to 74.0%. The file's line 76 holds.
- Kontalexi 2026: the mean-display result is a proof; only the median case is tested on data. Line 80 holds on that point.

### Findings

**F1-1 (material, tested section; hypothesis sentence untouched). Simoiu 2019 includes binary event forecasts and randomizes a running-median display against no display. Its data are public.**
- File line 78: "a running crowd answer shown before the own answer sometimes produced herding ... Neither the note nor the opened abstract describes the questions as forecasts on a forecasting platform".
- Full text, p. 174: participants were randomly assigned to one of four conditions. In "consensus", open-ended questions showed the running median and categorical questions showed the three most frequent answers. The control showed nothing. In all three social conditions, the first three respondents saw nothing.
- p. 174 and Table 2, p. 175: in 5 of the 50 domains, participants gave the likelihood of a future event on a 0 to 100% scale, scored 100 if the event happened and 0 if not. Three of the five are binary event questions: political events before a 2017 date, Academy Award winners, and technology or business events before a 2017 date. The other two are a Rotten Tomatoes rating and an NCAA tournament round.
- p. 176: about 510,000 responses from 1,707 people, with more than 100 respondents per question in each condition.
- Table 3, p. 177. Question level, crowd percentile rank against control respondents: control 66 (open-ended) and 60 (categorical); consensus 63 and 57. Domain level: control 86 and 87; consensus 81 and 80. The paper says consensus was worse in all four cells, significantly in three; the open-ended domain-level gap was not significant (p. 178). The two other displays (three most recent, three most confident) did not differ from control. One oddity in the same table: the average absolute relative error for open-ended questions is lower under consensus (0.19) than under control (0.22).
- p. 178 and Figure 7: questions with an inaccurate start did not recover under the consensus display; they did under the other two displays.
- p. 179: the data and media are public on GitHub.
- So "sometimes produced herding" understates the paper: one display, the running median, lowered crowd rank, and two others did not. "Not described as forecasts" is wrong for 5 of the 50 domains.
- Touches: a tested-section statement and "None tests it directly" (line 73). Not the hypothesis sentence: this is not an open forecasting platform. It ran on Mechanical Turk, randomized participants rather than questions, scored percentile rank rather than Brier, and resolved in 2017.
- Librarian: extend `simoiu-2019-wisdom-at-scale` from the full text: the four conditions, what consensus showed (median or top three), the five prediction domains, Table 3, the no-rebound result and the public data statement. Drop "the opened abstract gives no effect sizes" in favour of the table values.
- Theorist: rewrite line 78 from the extended note. Add the three binary event domains as the nearest randomized contrast outside earnings, and see F1-3.
- Twins: `frontier/frontier-collective-intelligence-and-forecasting.md` line 111 ("sometimes produced herding") and line 132 ("not described as platform forecasts"). `map/5-judgment-uncertainty/vigilance-wisdom/wisdom-of-crowds.md` line 39 ("Herding appeared in some social-influence conditions. Effect sizes not verified"): one condition, with Table 3 values now available.

**F1-2 (material, tested section and plausibility). Kontalexi's 399 tasks are Simoiu's data. In that data, the binary event-forecast domains copied least, and the shown median scored above control in all three.**
- File line 73: "Seven studies bear on this claim". Lines 78 and 80 cite simoiu-2019 and kontalexi-2026 as two studies. Line 80: "In data from 399 estimation tasks with heavy copying of a shown median, crowd accuracy dropped". Line 85: "Kontalexi and colleagues predict harm from a shown median that people copy". Line 94: "A shown median that people copy can trap the crowd ... and open platforms show a median".
- Full text, section 3.1: the empirical test is a reanalysis of Simoiu and colleagues' experiment, covering 20 open-ended domains with 399 eligible questions and 99,662 responses, split almost equally between the control and the median-display condition.
- Table 1: domains ordered by the share who copied the shown median exactly. The three binary event domains are among the four lowest: Oscar predictions 0.17, business predictions 0.20, political predictions 0.21 (Amazon prices 0.19). Each has about 110 to 115 control and 130 to 145 median-display respondents per question. Section 3.3: estimated copying ran from about 15% for Oscar predictions to more than 50% for dates of historical events.
- Section 3.3: the shown median slightly improved crowd performance against control in 9 of 20 domains and lowered it in 11. Performance did not deteriorate when the 10 lowest-copying domains were pooled; it deteriorated in the 10 highest. Figure 7 slope of the difference on copying: beta = -0.44, p = 0.016. Appendix A.6, Figure 13 caption: the median under social influence beat the control median in 151 of 399 tasks (37.8%).
- Figure 7, read by eye: the social-minus-control difference in percentile score is about +0.08 for Oscar predictions (domain 1), about +0.13 for business predictions (domain 4) and about +0.04 for political predictions (domain 5). All three are above zero. These are point estimates from a figure, with no confidence interval per domain.
- What this changes:
  - The two bullets are one experiment, not two studies, so "Seven studies" is six lines of evidence.
  - "Heavy copying" did not hold in the forecast domains. On the one randomized contrast of median display against no display for binary event forecasts outside earnings, the point estimates lean toward the file's Refutes side (D at or below zero), not its Confirms side.
  - Line 85 is right that the model predicts harm where copying is high. The data say copying was lowest on exactly the question type this hypothesis covers.
- Touches: the tested section, re-scope point 1 (line 85), Why it is plausible (line 94) and the Current grade. Not the hypothesis sentence.
- Librarian: extend `kontalexi-2026-mean-vs-median` from the arXiv HTML. Name the data source (Simoiu 2019), the 20 domains, 399 tasks and 99,662 responses, the copying range, 9 of 20 domains, the pooled split by copying, and the three event domains' copying shares and Figure 7 values marked "read by eye". Give both notes one `independence_group`.
- Theorist: merge the two bullets, or mark them as one dataset, and change the count. In line 80, replace "heavy copying" with the copying range, and add that the event-forecast domains copied least and leaned the other way. In line 85, say the predicted harm needs a high copier share. In line 94, add the same qualifier. Add the event-domain result to "What would count against it" as existing evidence that leans against the claim.
- Twins: `frontier/frontier-collective-intelligence-and-forecasting.md` line 111 ("a shown median that many copied lowered crowd accuracy in 399 estimation tasks") and line 132. `frontier/review.md` line 600 ("a copied median"). `frontier/hypothesis-model-ensembles-share-errors.md` line 136 cites kontalexi-2026 only for "seeing earlier answers can reduce independence", which holds.

**F1-3 (material, test design: public data allow a reanalysis). The proposed test's contrast can be run now, outside a platform, on public data.**
- File: Proposed test (lines 105 to 113) plans a new platform experiment only. Line 112: "the da-2020 note gives no effect size to anchor it".
- From F1-1 and F1-2: the Simoiu control arm is a blind first answer, and the consensus arm shows the running median from the start. The hypothesis scores only first forecasts, so the scored contrast is the same one. About 60 binary event questions in three domains have roughly 110 to 145 respondents per arm. The data are public, as stated on p. 179.
- A reanalysis would give a sourced question-level s.d. of the median-forecast Brier score, replacing the assumed 0.15. It would also give a first estimate of D outside earnings.
- Differences that keep it from being the test: not an open forecasting platform; Mechanical Turk with gamified pay; participants randomized, not questions; no comment thread; 2017 events, with some resolution dates possibly beyond 6 months.
- Theorist: make a preregistered reanalysis of the Simoiu event-forecast questions (Brier score of the median first answer, consensus against control) the first step of the test, or say why it cannot serve. Use its s.d. in the power section, or state why not. Recompute power if the design changes. The same choice was asked of `frontier/hypothesis-fresh-falsehood-discernment-gap.md` (r6-fixlist item 3).
- Twins: none.

**F1-4 (minor, description). Frey's online result is significant in small groups only.**
- File line 76: "In a lab experiment and a larger online one, majorities were wrong more often when earlier choices were visible".
- Full text, Table 2, p. 4280: in 15-person online groups, correct majorities were 91.5% without and 82.0% with visible counts (Mann-Whitney, n = 50 groups, p = 0.001). In 100-person groups: 94.3% against 92.1%, p = 0.823, not significant overall. There, visible counts hurt only on hard questions, where wrong majorities persisted (pp. 4281-4282).
- Theorist: "in the laboratory and in 15-person online groups; in 100-person groups only on hard questions".
- Librarian: optional; add the Table 1 and Table 2 values to `frey-2021-sequential-wisdom`.
- Twins: `frontier/hypothesis-exchange-helps-mean-hurts-vote.md` line 60 and `frontier/frontier-collective-intelligence-and-forecasting.md` line 111. Both say "majorities were wrong more often" without "larger", so they hold as worded.

---

## File 2: `frontier/hypothesis-exchange-helps-mean-hurts-vote.md`

Verdict: **finding, partial.** The source cited as the one direct test of the core split is described wrongly in design, independence and count. It also holds a chat dataset that bears on the file's "no talk" scope. One text unopened.

### Texts opened

| source | URL opened | HTTP | what was read |
|---|---|---|---|
| Becker, Guilbeault and Smith 2021 (`becker-2021-crowd-classification`), preprint "forthcoming in Management Science", last updated 4 March 2021 | `https://arxiv.org/pdf/2104.11300` | 200 | 41 PDF pages, whole text: sections 4 and 5, 6.3 and 6.4, e-companion EC.1 to EC.6, Tables A1 and 1 |
| Kontalexi 2026 | as in file 1 | 200 | as in file 1 |
| Frey 2021 | as in file 1 | 200 | as in file 1 |

### Unopened

- `markou-2025-fda-voting-protocols`: SSRN 403, as in file 1.
- The published version of Becker 2021 (Management Science 68(5)): paywalled. The UCL Discovery record is marked not open in OpenAlex. Differences between the preprint and the published text are not verified.
- `becker-2019-wisdom-partisan-crowds`, `burdea-2025-communication-voting-truth` and `stein-2023-realtime-user-ratings`: their notes record full-text reads, so they were skipped.

### Findings

**F2-1 (material, tested section). Becker 2021: the new dataset exchanged votes only. The numeric split comes from three reanalysed datasets from three teams, with thresholds set after the fact and no no-exchange control.**
- File line 55: "One new dataset plus three reanalysed: ... when people traded numeric estimates before voting, the vote could get less accurate while the average estimate got more accurate ... The note gives no sample or effect sizes". Line 53: "One tests its core in one lab". Line 68: "The only test of the core split comes from one lab, with sizes the library cannot check". Line 72: "One lab reported the split in four datasets". Line 113: "The core split has one direct test ... from one lab".
- Full text, section 4.1, p. 15, and EC.4, pp. ec33 to ec35: the new experiment was preregistered and used binary exchange. Subjects saw others' votes and a tally, not numbers. There were 60 trials of 20 Mechanical Turk subjects: 5 questions × 3 thresholds × 4 replications. Thresholds were set in advance from 150 pilot answers per question, by eye, aiming for majority-right, majority-wrong and even splits (p. ec34).
- Section 4.2, p. 15: initially wrong groups (N = 26) lost 6.3 points of accuracy (P < 0.02); initially right groups (N = 33) gained 9.3 points (P < 0.001). Among groups whose majority changed at all, 81% of the initially wrong ones got worse, by 7.8 points on average (pp. 15-16).
- Section 5.1, p. 17: the numeric-exchange result is a reanalysis of three published datasets: Lorenz and colleagues 2011, Gürçay, Mellers and Baron 2015, and Becker, Brackbill and Centola 2017.
- Section 5.1.1, pp. 18-19: no threshold exists in those data. The authors set one at every percentile from 1% to 99% of each trial's first answers, after the fact. Each trial-threshold pair is then scored against the model's prediction. No no-exchange control is used in this analysis.
- Results, pp. 19-21: the model matched 79%, 76% and 84% of trial-threshold outcomes (Lorenz, Gürçay, Becker 2017). The mean improved in 72%, 55% and 68% of trials. The condition behind the "mean better, vote worse" case held in over 50% of trials. The worked example is a calorie question, truth 729: the share wrongly answering "under 600" rose from 74% to 84% while the mean moved from 435 to 466 (p. 21).
- So:
  - "Split in four datasets" (line 72) is wrong. The new dataset has no numeric estimates and cannot show a mean.
  - "One lab" is one analysing team. The numeric data come from three teams, one of them (Lorenz 2011) unrelated to the authors.
  - "Direct test" (lines 53 and 113) overstates the design: post hoc thresholds, no controls, and a fit share plus one example, not a contrast of wrong-share change against controls.
  - The sizes now exist and can be cited.
- Touches: tested-section statements, Why it is plausible and Current grade. Not the hypothesis sentence. The file's proposed design (fixed thresholds, controls, outside lab) is what the paper lacks, so the case for running it gets stronger.
- Librarian: extend `becker-2021-crowd-classification` from the arXiv preprint, marked as the 4 March 2021 preprint. Add the new experiment's design and numbers, the three reanalysed datasets by name, post hoc thresholds, no controls, the fit shares, mean-improvement shares, the worked example and the OSF deposit (EC.1). In Replication and critique, record that the numeric data come from three teams and that `lorenz-2011-social-influence-wisdom` and `becker-2017-network-dynamics-wisdom` are two of them.
- Theorist: rewrite line 55 from the extended note, and lines 53, 68, 72 and 113. Suggested reading: one team's analysis; one preregistered vote-only experiment; a reanalysis of three numeric datasets with post hoc thresholds and no control, consistent with the split in 76% to 84% of trial-threshold pairs. Gürçay 2015 has no note, so name it only as a dataset inside becker-2021, with page.
- Twins: `frontier/frontier-collective-intelligence-and-forecasting.md` line 112 ("One lab, one new dataset plus three reanalysed"). `frontier/review.md` line 600 ("in one lab"). `ledger/claims/exchange-after-first-estimates-helps.md` line 35 ("shows ... the mean can improve while the majority gets worse") holds as worded with "can". It could add that the vote result rests on post hoc thresholds in reanalysed data, one set of which is Lorenz 2011, cited in the same paragraph.

**F2-2 (material, scope rationale). In Becker 2021's reanalysis, the one numeric dataset with chat behaved like the two without.**
- File line 66: "Talk carries arguments ... an average of four numbers carries only a position. The hypothesis now says 'no talk'". Line 101, rival "Persuasion, not position". Line 49: "has no talk". Theme twin, line 112: "talk may do the reverse".
- Full text, section 5.1, p. 17: in the Gürçay 2015 data, subjects also had free text chat and saw each other's confidence. Section 6.4, p. 26: those data gave outcomes comparable to the experiments without chat, consistent with majority growth. The authors read the problem as statistical rather than behavioural. Model fit for the chat data was 76%, against 79% and 84% for the no-chat sets (p. 19; Table A1, p. ec39). Section 6.3, p. 25: the authors expect persuasive argument to let a minority overturn a majority only as an exception.
- So the library's own source holds one numeric dataset with talk, and talk did not reverse the majority dynamic there. Burdea 2025 (votes after chat, groups of five, true-or-false statements) found the reverse sign on hard items. Talk alone does not explain the difference. The scope "no talk" can stay as a scope; its stated rationale ("the mode of exchange, numbers or arguments, may set the sign") has evidence on both sides.
- Touches: re-scope point 1, the rival, and the theme twin. Not the hypothesis sentence.
- Theorist: in point 1 and the rival at line 101, add the Gürçay chat data through becker-2021 (pp. 17, 26) as evidence against talk as the decisive difference. Name other differences from Burdea that remain: votes rather than numbers, groups of five, true-or-false items, an exploratory split.
- Librarian: covered by F2-1.
- Twins: `frontier/frontier-collective-intelligence-and-forecasting.md` line 112 ("talk may do the reverse"; "The mode of exchange, numbers or arguments, may set the sign").

**F2-3 (minor, power). A sourced vote-side effect size exists for vote-only exchange.**
- File line 92: smallest E_vote of 0.05 and s.d. of V of 0.08, "judgment calls".
- Full text, p. 15: in vote-only exchange, initially wrong groups of 20 lost 6.3 points over two revisions. Among groups that changed at all, they lost 7.8 points. Also: 21% of initially wrong and 13% of initially right individuals revised (p. 16).
- This is vote exchange, not numeric exchange, and groups of 20, not 35. It can be named as a reference point for the 5-point smallest effect, not as a design value.
- Theorist: optional sentence in Power.

**F2-4 (minor, description). Kontalexi: "as it did in data from 399 tasks".**
- File line 61.
- Full text (see F1-2): the data are Simoiu's. The shown median beat control in 9 of 20 domains, and the harm grew with the copying share.
- Theorist: "on average, and mostly in domains where many copied". This file does not cite simoiu-2019, so there is no double count here.
- Twins: as F1-2.

---

## File 3: `frontier/hypothesis-finfluencer-audience-ignores-accuracy.md`

Verdict: **finding, partial.** The known Dim omission is confirmed at the table. One minor addition comes from the Cookson full text. Kakhbod is unopened again.

### Texts opened

| source | URL opened | HTTP | what was read |
|---|---|---|---|
| Dim 2025 (`dim-2025-social-media-analysts-skill`) | the Cambridge PDF recorded in the note's `librarian_fix_r6s` block | 200 | 35 PDF pages (printed 3081-3115): Table 1 (p. 3089), section IV.A with Figure 1 (p. 3093), section IV.B with Table 4 (pp. 3094-3095), Tables A1 and A2 (pp. 3112-3113); searched for follow, popular, experience, horizon |
| Cookson, Engelberg and Mullins (`cookson-2023-echo-chambers`), public version of 14 February 2022 | `https://osf.io/download/5ede831608aad30131440b64/` (OpenAlex open location; redirected to the OSF file store) | 200 | 71 PDF pages; searched for followers, performance, accuracy, skill; read pp. 1-2, 7-9, 21, 24-25 and Table 8 |

### Unopened

- `kakhbod-2023-finfluencers`: `papers.ssrn.com` abstract 4428232 returned 403, and `cepr.org/publications/dp20204` returned 403. Tried once each and not worked around (W24 stands).

### Confirmed against full text

- Cookson 2022 public version: about 400,000 users, 33.4 million messages on 1,208 symbols, 14.3 million time-stamped follow decisions, 2013 to June 2020 (pp. 1-2, 7-9). Bulls were 5 times more likely than bears to follow a bullish user (p. 1). Users tag their messages bullish or bearish (p. 8). Lines 65 and 77 hold.
- Dim 2025: no variable counts followers (Table A1, p. 3112). The note's "one hit" for follower misses a second mention on p. 3103 ("incentive to attract followers", in the herding discussion). It is not a variable, so the conclusion holds. Note-level only.

### Findings

**F3-1 (material, tested section; known as r6-fixlist item 5, not re-derived beyond the table). Dim measures popularity and finds it goes with skill.**
- File line 64: "It does not measure followers, so it disputes the premise, not the claim". Line 82 (plausibility, from Kakhbod only). Line 90.
- Full text, Table 4 Panel B, p. 3094: among authors above the median for popularity, 15.38% are high type; below it, 9.65% (5%, one-sided bootstrap). Mean ability is 0.0015 against 0.0012 (1%). Popularity is the average number of comments per belief statement within 2 days (Table A1, p. 3112), with a median of 9.357 (Table A2, p. 3113). It is computed over the whole period, one characteristic at a time. These values match the note as extended.
- Touches: the tested section. On an edited long-form platform, attention measured as comments goes with skill. That is a level and an engagement measure, not follower growth, but it runs against the claim's direction. It is not "premise only".
- Theorist: as r6-fixlist item 5. Line 64: state the popularity result with its limits (comments, not followers; level, not growth; association over the whole period). Line 82: add it as the counter-pattern to Kakhbod.
- Twins: as listed in r6-fixlist (`frontier/frontier-retail-investors-and-social-finance.md` line 145; `frontier/review.md` line 467).

**F3-2 (minor, power assumption and plausibility). On StockTwits, tagged calls go the wrong way on average, and the call-level sign suggests a negative tone-accuracy link.**
- File line 104: power assumes "T and A correlate at 0.3". Line 98 defines accuracy at 20 trading days.
- Full text, p. 25 and Table 11 Panel A: bullish (bearish) declarations are followed by abnormal returns lower (higher) by 1.88 percentage points over the next 5 trading days, and by 2.48 points over 10 days. The authors read StockTwits opinions as misinformed on average. Table 8 also uses above-median follower count as a user trait.
- Two consequences:
  - At the call level, a bullish tag predicts a lower return than a bearish one. So the account-level link between bullish share and accuracy may be negative, not the assumed +0.3. Account-level correlation is not reported.
  - With rho at -0.3 instead of +0.3, the variance of b_T - b_A falls by the factor (1 - 0.3)/(1 + 0.3), my arithmetic ignoring the controls. Condition (2)'s power would rise from 0.90 to about 0.99. Conditions (1) and (3) depend on rho squared and do not change. So the design is not weakened, but the assumption's sign has a sourced reason to be the other way.
- The paper's data include time-stamped follow decisions, so follower growth could in principle be built from such a dataset. No public deposit was read.
- Version: a February 2022 working-paper copy, not the published RFS text.
- Theorist: in Power, state that the call-level result in `cookson-2023-echo-chambers` points to a negative correlation. Either use rho = -0.3 as an alternative or say why +0.3 is kept. Add the 5- and 10-day result to "Why it is plausible": calls on this platform are on average misinformed.
- Librarian: extend `cookson-2023-echo-chambers` with the return result (p. 25, Table 11) and the data sizes, marked as the February 2022 version.
- Twins: none for the correlation. `map/6-markets/retail-era/finfluencers.md` line 67 and `map/6-markets/retail-era/meme-stocks.md` line 53 restate only the 5-times figure, which holds.

---

## File 4: `frontier/hypothesis-forum-fame-dilutes-signal.md`

Verdict: **finding, partial.** Dim 2025 splits skill by tenure on Seeking Alpha research articles, and the file says it does not. The same paper prints a 21-day return figure and its s.d., which bear on the design value and the s.d. assumption. Three texts unopened.

### Texts opened

| source | URL opened | HTTP | what was read |
|---|---|---|---|
| Dim 2025 | as in file 3 | 200 | as in file 3 |
| Desiderio and colleagues 2025 (`desiderio-2025-gamestop-collective-action`) | `https://www.nature.com/articles/s44260-025-00029-z.pdf` | 200 | 9 PDF pages; Results pp. 3-4 (three phases), Figure 2 caption |

### Unopened

- `jin-2026-learning-digital-crowd`: SSRN abstract 6804820 returned 403. OpenAlex lists no other location.
- `kakhbod-2023-finfluencers`: as in file 3.
- `hirshleifer-2026-ai-opinion-ecosystems` (Searched only): the NBER PDF returned 403.
- `chen-2014-stock-opinions-social-media`: OpenAlex lists it as closed, with no open location.
- `cookson-2024-social-signal` and `bradley-2024-wallstreetbets-research`: their notes record full-text reads, so they were skipped.

### Findings

**F4-1 (material, tested section and Searched; hypothesis sentence untouched). Dim 2025 tests tenure on Seeking Alpha research articles: longer-tenure authors were less often skilled.**
- File line 188: "Three studies test parts of the original idea". Line 194: "Context, not a test of tenure". Line 256: "Only Cookson, Bradley and Jin split signal by author tenure". Power, line 232: "the no-surge control forums show no gap between recent and established authors ... The library holds no sourced value for ... the control-forum gap".
- Full text, Table 4 Panel B, p. 3094, column "SA Experience": authors above the median for experience on Seeking Alpha are 8.37% high type; those below it, 20.23%. Mean ability is 0.0010 against 0.0015. Both differences are significant at 5% on a one-sided bootstrap test. Text, p. 3095: a 12-point lower probability of being high type.
- Section IV.A, p. 3093 and Figure 1: the high-type share rose from 8% in 2005-2012 to 13% in 2013-2019. Their average abnormal return rose from 0.57% to 0.68%. The author reads both results together as skilled people joining as the platform became popular, not as authors learning.
- Measure and limits: "SA Experience" is the number of years between an author's first and last publication (Table A1, p. 3112); its mean is 2.811 years and its median 1.956 (Table A2, p. 3113). It is computed over the whole sample, one trait at a time. It is an activity span, not a join date, and an association.
- This is a second source, beside Jin, that newer authors on Seeking Alpha outside a surge carry more skill. It covers long-form research articles, the post type this hypothesis is about, where Jin covers comments. It also says platform growth brought skilled entrants. It does not test a surge, so the claim stands.
- For Power: two library sources point to a negative control gap (established minus recent). That makes the zero-gap assumption conservative for condition (3). It also means part of any H could come from the control-forum pattern rather than from the surge cohort. The file should say so.
- Touches: lines 188, 194, 200, 215, 232, 256 and Current grade (line 269). Not the hypothesis sentence.
- Librarian: extend `dim-2025-social-media-analysts-skill`: the SA Experience column with its definition and summary values, and the section IV.A subsample result. This is part of the open `librarian_fix_r6s` re-check, so fold it into that block.
- Theorist: move Dim from "context" into "What is already tested" as a fourth study: tenure on research articles, no surge, the opposite of plain dilution, an association over the whole period. Fix line 188's count and line 256's "Only Cookson, Bradley and Jin". Add Dim to line 215 and to the rationale for condition (3) at line 184. In Power, say the zero control gap is conservative for (3) given two sources, and what that implies for reading H.
- Twins: `frontier/frontier-retail-investors-and-social-finance.md` line 147 ("Fame degraded the forum": cites only Jin for Seeking Alpha). `library/frontier-2020s/jin-2026-learning-digital-crowd.md` Replication and critique contrasts Jin with Dim only on comments against articles, so the note should mention the Dim tenure result. That is a librarian edit to an existing note.

**F4-2 (material, plausibility, power and Current grade). Dim prints a 21-day abnormal-return figure and its s.d. The file's 0.5% design value scales a one-week figure by about 4, and the paper's own ratio is about 2.**
- File line 209: Dim's share-weighted one-week alpha of about 13 basis points, "held at that rate for about four weeks, which is an assumption the abstract does not test, that is roughly 0.5% over 21 trading days". Line 232: design value 0.5% from that figure; s.d. assumed 15%; "The library holds no sourced value for the s.d.". Line 269 repeats the 0.5%.
- Full text, Table 1 Panel B, p. 3089: the time-series average of stock-level abnormal returns after belief statements is 0.06% at 5 trading days and 0.13% (CAPM) or 0.14% (three-factor) at 21 trading days. The s.d. at 21 days is 12.01% (CAPM) and 11.84% (three-factor); at 5 days it is 6.41% and 6.31%.
- Table 1 Panel A, same page: 81% of the 236,250 belief statements are bullish. Text, p. 3090: the author uses 5-day returns because longer horizons may reflect later news.
- My arithmetic: the 21-day mean is about 2.2 to 2.3 times the 5-day mean (2 to 2.5 given rounding to four decimals), not about 4. Applied to the 13-basis-point figure, that gives about 0.3%, below the 0.40% floor in precondition (d). Caveats: these are stock-level means, not signed by direction and weighted by statements, while the 13 basis points is an author-weighted skill estimate. So this is a scale check, not a replacement value.
- The 21-day s.d. of about 12% is a sourced value against the assumed 15% (before the clustering factor). On that point the assumption is conservative.
- What it changes: the premise doubt gets stronger. The source's own 21-day figure puts the typical post signal well under 0.5%, near or below the floor, so "no signal to dilute" becomes the likely outcome. The design value of 0.5% has no support in that figure.
- Touches: Why it is plausible (line 209), Power (line 232) and Current grade (line 269). Not the hypothesis sentence.
- Librarian: extend `dim-2025-social-media-analysts-skill` with Table 1, Panels A and B (p. 3089), and the reason for 5-day returns (p. 3090).
- Theorist: in line 209 and the Current grade, replace "held at that rate for about four weeks" with the paper's 5-to-21-day ratio and its caveat, and say what that implies for (d). In Power, either keep 0.5% as a labelled assumption and say the source's 21-day figure points lower, or re-run the scenarios near 0.3%. Give the 12% s.d. as the sourced reference for the 15% assumption. Recompute the power figures if any value changes.
- Twins: none outside this file.

**F4-3 (minor, description). Desiderio: the forum's lead lasted about two weeks and concerned trading volume.**
- File line 206: "Reddit discussion led GameStop trading volume for a few weeks, and the lead weakened once the forum gained wide visibility on Twitter".
- Full text, p. 3: in hourly Granger tests on 15-day windows, Reddit activity had no predictive power for trading volume before 13 January 2021. On 13 January the index jumped to 0.47 (p < 0.05). p. 4: it stayed significant while declining for about 12 days, and was not significant from 27 January, the day of the Musk tweet. Also p. 4: after 27 January a much larger crowd joined the forum and changed its discussions; the paper cites other work for this.
- Theorist: "for about two weeks, 13 to 27 January 2021, on hourly trading volume". The influx sentence can be added under Why it is plausible, as the discovery sample.
- Librarian: extend `desiderio-2025-gamestop-collective-action` with the phase dates, the 0.47 index and the 12-day span (pp. 3-4). The note currently says abstract only.
- Twins: `cases/markets/gamestop-2021.md` line 45 ("some weeks ahead of the squeeze", cited to the abstract) and line 62 (holds). The analyst can locate both to pp. 3-4.

---

## Requests

- **Librarian** (extend existing notes only; no new notes):
  - `simoiu-2019-wisdom-at-scale`: conditions, median display, five prediction domains, Table 3, no-rebound result, public data (F1-1).
  - `kontalexi-2026-mean-vs-median`: data source is Simoiu 2019; copying shares; 9 of 20 domains; Figure 7 values read by eye for domains 1, 4 and 5; shared `independence_group` with simoiu-2019 (F1-2).
  - `becker-2021-crowd-classification`: preprint design and numbers; the three reanalysed datasets; post hoc thresholds; no controls; the chat dataset; OSF (F2-1, F2-2).
  - `dim-2025-social-media-analysts-skill`, inside the open `librarian_fix_r6s` re-check: SA Experience column and section IV.A (F4-1); Table 1 Panels A and B and p. 3090 (F4-2); the second follower mention on p. 3103.
  - `jin-2026-learning-digital-crowd`: one line in Replication and critique pointing to the Dim tenure result (F4-1).
  - `cookson-2023-echo-chambers`: the 5- and 10-day return result and the data sizes, February 2022 version (F3-2).
  - `desiderio-2025-gamestop-collective-action`: phase dates, 0.47 and the 12-day span (F4-3).
  - Optional: `frey-2021-sequential-wisdom`, Tables 1 and 2 (F1-4).
- **Theorist:**
  - File 1: F1-1 to F1-3 need new tested-section text, a corrected study count, revised plausibility and re-scope sentences, and a decision on a public-data reanalysis as the first step, with power recomputed if the design changes. F1-4 is one clause.
  - File 2: F2-1 and F2-2 need corrected sentences at lines 53, 55, 66, 68, 72, 101 and 113. F2-3 and F2-4 are optional or one clause.
  - File 3: F3-1 as r6-fixlist item 5. F3-2 is a Power sentence.
  - File 4: F4-1 and F4-2 need new tested-section text, corrected Searched and count statements, and a Power and Current grade revision, recomputed if the design value changes. F4-3 is one clause.
  - Twins: `frontier/frontier-collective-intelligence-and-forecasting.md` lines 111, 112 and 132; `frontier/review.md` line 600; `frontier/frontier-retail-investors-and-social-finance.md` line 147; `map/5-judgment-uncertainty/vigilance-wisdom/wisdom-of-crowds.md` line 39.
- **Analyst:** `cases/markets/gamestop-2021.md` line 45, locate the Desiderio lead to pp. 3-4 and give its span (F4-3). Minor.
- **Skeptic, with librarian countersign:** `ledger/claims/exchange-after-first-estimates-helps.md` line 35 holds as worded. Optional clause on post hoc thresholds and on Lorenz 2011 being one of the reanalysed sets (F2-1). No grade change.
- **Orchestrator:** all four files carry `status: verified` with reviews that predate these reads. Each needs a recheck after the fixes. F1-2 and F1-3 are the priority: they put existing randomized evidence on the Refutes side of a file that calls itself untested.

## Not verified

- Kontalexi Figure 7 values for domains 1, 4 and 5 were read by eye from the image. They are approximate, with no per-domain interval. Figure 13 was downloaded but not read by eye.
- The Simoiu GitHub repository was not opened (blocked in this session). Its contents are as the paper states.
- The Becker 2021 published version was not read; the preprint of 4 March 2021 was. Page numbers are the preprint's.
- The Cookson text is the February 2022 public version, not the RFS version of record.
- `da-2020-harnessing-wisdom-crowds`, `markou-2025-fda-voting-protocols`, `jin-2026-learning-digital-crowd`, `kakhbod-2023-finfluencers` and `hirshleifer-2026-ai-opinion-ecosystems`: full texts refused (403). `chen-2014-stock-opinions-social-media`: no open copy.
- Dim Table 1 numbers were read from text extraction, in which minus signs were lost. The means used here are positive per the text on p. 3089 ("Average ABRs are positive").
- Nothing in this report came from the memory store.
