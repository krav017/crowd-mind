---
id: den-elzen-2026-bad-news-youth
type: source-note
title: "Effects of a misinformation inoculation game in youth"
authors: ["den Elzen, Jessica I.", "Asscher, Jessica J.", "Lang, Kyle M.", "Duindam, Hanne M."]
year: 2026
venue: "Computers in Human Behavior Reports"
doi_or_url: 10.1016/j.chbr.2026.101471
verified: true
verified_via: https://api.crossref.org/works/10.1016/j.chbr.2026.101471
verified_on: 2026-12-27
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_o3: {date: 2026-12-27, checked: "Opened today: Crossref record (volume 24, article 101471, December 2026, CC BY on the version of record, four authors, relation empty, no update-to), OpenAlex record and abstract (online 18 November 2026, not retracted, no citing works), and the publisher PDF from the Utrecht repository handle 1874/493965, read in full with its reference list. Every sentence of Thesis, Method and Key findings compared with sections 2.1 to 3.5, Tables 1 and 2 and section 4.1: sample, arms, play times, all adjusted means, d values, intervals and p values, the raw changes of -0.04 and 0.09, the complete-case result and the dropout split match. evidence_type kept as large-preregistered on the paper's own statement (section 2.2) with 2,010 randomised people; the registry page osf.io/skdfq returned 403 to me too, so the registration date and text are not confirmed, and the registered discernment measure was replaced by AUC as the note says. Bias, true-post and conspiracy-belief results are exploratory and marked so. Authors compared by script with the authors line of every library note: no match. The Roozenbeek acknowledgement, the faculty grant and the no-conflict statement are on the page. No held note for the two developer-group studies the authors cite (grep of library). Files said to name the study checked by grep; the inoculation card names it as the 2026 Dutch trial without the authors. Fixed in place, wording only: page count (11 article pages behind a cover sheet), the recruitment counts, the 177 earlier exclusions that make the flow add up, and the order of the control-variable list. No result changed. wording_check --notes and --offline --cross: 0 hits.", verdict: minor}
---
## Thesis
The Bad News game in Dutch translation, played once by 16 to 25 year olds, made them rate false posts a little lower. It did not make them better at separating false posts from true ones. They also rated true posts lower, so the small effect looks like more doubt of everything.

## Method
Record from Crossref: volume 24, article 101471, dated December 2026, CC BY. The full text (publisher version, 11 pages behind a repository cover sheet) was read on 2026-12-27 in the Utrecht University repository copy that OpenAlex lists (dspace.library.uu.nl/handle/1874/493965). The supplement was not opened.

- Sample: 2,010 Dutch-speaking people aged 16 to 25, mean age 19.48 years, 64.1% women. 1,648 were recruited through 18 schools and colleges, 228 through social media, 52 at public places or events and 74 by referral; the paper's four counts sum to 2,002 (section 2.2; Table 1). They came from a larger survey project of 2,474 people. That project first dropped 177 for thin data or failed quality checks, which left 2,297. People who never started the pre-test (253) or had played the game before (34) were then removed (section 2.1).
- Design: randomised, two arms. 996 played Bad News, 1,014 played Tetris. Tetris ran 7 minutes. Bad News took 14.7 minutes on average.
- Outcome: before and after the game each person rated eight social media posts for reliability on a 7-point scale. Six posts used one manipulation technique each and two were true. The two sets were different and their order was counterbalanced. The post-test came straight after the game. There was no later follow-up.
- Measures: mean reliability of the manipulative posts; confidence; discernment as the area under the ROC curve (AUC); response bias as the index B''D.
- Analysis: intent to treat with multiple imputation (ten datasets). ANCOVA, controlling for the pre-test score, age, gender, education and which post set came first (section 2.4).
- Preregistration: the paper says the study was registered at OSF (osf.io/skdfq). The OSF record returned 403 on 2026-12-27 and was not read. The paper reports one change: discernment was registered as a difference in mean ratings and analysed as AUC. The authors say the registered measure gives the same conclusion, in the supplement.
- Registered hypotheses: lower reliability ratings for manipulative posts, higher confidence, better discernment. The analyses of true posts, response bias and conspiracy beliefs are exploratory (section 2.4).

## Key findings
All from sections 3.3 to 3.5 and Table 1.

- Manipulative posts: adjusted means 2.72 (Bad News) against 2.86 (Tetris), d = 0.18, 95% CI 0.09 to 0.27, p < .001. The authors call this very small. In the raw means the Bad News group fell by 0.04 points and the Tetris group rose by 0.09.
- Confidence: 5.49 against 5.47, p = .374. No effect.
- Discernment: adjusted AUC 0.75 against 0.76, p = .071. No gain.
- True posts (exploratory): rated lower after Bad News, 4.22 against 4.46, d = 0.22, 95% CI 0.13 to 0.31.
- Response bias (exploratory): slightly more conservative after Bad News, 0.02 against -0.04, p = .012, d = -0.12, 95% CI -0.21 to -0.03.
- Conspiracy beliefs (exploratory): the drop for manipulative posts appeared among people with low beliefs (d = 0.32) and moderate beliefs (d = 0.20), and not among those with high beliefs (p = .253). Beliefs did not moderate discernment.
- Complete cases only (1,797 people): discernment was slightly worse after Bad News, p = .018, d = 0.11.
- Dropout: 213 people left during the game or post-test. 149 of them (70.0%) were in the Bad News arm (Table 2).

## Replication and critique
Checked 2026-12-27.

- Crossref lists no correction, relation or update. OpenAlex: not retracted, no citing works yet. The article went online on 18 November 2026, so no reply could be expected.
- Relation to held notes. The pattern matches [[modirrousta-galian-2023-gamified-inoculation]], whose AUC and bias measures it adopts, and the measurement point in [[higham-2024-difference-scores-discernment]]. It does not match [[simchon-2026-inoculation-sdt-meta]]; the authors suggest the different method or the wider set of interventions there may explain the gap. Its post items build on those of [[maertens-2021-long-term-inoculation]], and it uses the same Tetris control. The authors set their d = 0.18 against the larger average in [[banas-2010-inoculation-meta]]. A preprint that pools individual data, [[sun-2025-prebunking-ipd-network-meta]], points the same way.
- Independence. None of the four authors, all at Utrecht University, appears on any held note on this question (author lists of the 13 held inoculation and discernment notes compared, 2026-12-27). The data are new. Funding is a Utrecht University faculty grant, and no competing interests are declared. Two ties to the developers are on the page: the acknowledgements thank Jon Roozenbeek for advice early in the study, and the Dutch game sits on the developers' site. Neither is authorship. The note is left without an independence group.
- Limits the authors state: one item per technique; about 15% of participants already had a perfect AUC at pre-test; Tetris differs from Bad News in content and length; this is the first test of the Dutch translation (section 4.1).
- Limits added here: each set has only two true posts, so discernment and bias rest on few true items. The bias and true-post results are exploratory and small. More people dropped out of the Bad News arm; the intent-to-treat and complete-case results agree on no gain. Data are available on request only.
- The authors do not read the result as a verdict on the game in every setting. They cite two studies that found discernment gains when the game came with a classroom lesson or feedback exercises. Both list members of the developers' group as authors (reference list). Neither has a note here.
- The study measures nothing after the day of play, so it is silent on durability. The outcome is a rating of short posts in a survey, the limit raised in [[tay-2026-short-format-claims]].

## What it changes in the map
A lead for the owners, not a grade ruling.

- [[prebunking]], [[inoculation-theory]] and the claim [[prebunking-durability]]: a large, registered, randomised test by a team outside both camps finds the blanket-doubt pattern for the Bad News game. It can now be cited with weight. The effect on bias is small and exploratory, and the firm result is the null on discernment.
- It covers one game, one play, one age group and one language. It does not test the videos in [[roozenbeek-2022-inoculation-videos]].
- The files that name it say false items were rated slightly lower and discernment did not improve. That holds. They can add the lower ratings of true posts, the dropout imbalance and the complete-case result.
- It adds nothing on durability.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[inoculation-theory]]`, `[[prebunking]]`; claims: `[[prebunking-durability]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[review]]`; mind: `[[06-intervention-design]]`, `[[08-ethics-line]]`; exams: `[[exam-intervene-ethically]]`; synthesis: `[[unified-model]]`; other notes: `[[higham-2024-difference-scores-discernment]]`, `[[lu-2023-inoculation-meta]]`, `[[maertens-2021-long-term-inoculation]]`, `[[modirrousta-galian-2023-gamified-inoculation]]`, `[[simchon-2026-inoculation-sdt-meta]]`, `[[sun-2025-prebunking-ipd-network-meta]]`.
