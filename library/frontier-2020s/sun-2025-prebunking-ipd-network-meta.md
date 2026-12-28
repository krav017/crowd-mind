---
id: sun-2025-prebunking-ipd-network-meta
type: source-note
title: "The Impact of Prebunking Interventions Against Misinformation on Discrimination Ability and Criterion: An IPD Network Meta-Analysis"
authors: ["Sun, Xiaojun", "Bai, Xuqing", "Chen, Bizhong", "Niu, Gengfeng", "Mao, Peipei"]
year: 2025
venue: "Research Square (preprint, version 1, not peer reviewed)"
doi_or_url: 10.21203/rs.3.rs-6660774/v1
verified: true
verified_via: https://api.crossref.org/works/10.21203/rs.3.rs-6660774/v1
verified_on: 2026-12-27
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_o3: {date: 2026-12-27, checked: "Opened today: Crossref record (posted-content, preprint, 26 May 2025, five authors, relation empty, no update-to), OpenAlex record and abstract (preprint, not retracted, one citing work), the Research Square page (one version, status posted, no version of record), the 21-page PDF read in full, and the supplement docx (Tables S3, S6, S7, S8, S9). Every sentence of Thesis, Method and Key findings compared. Arm sizes sum to 19,260 (Table S3). All Table S7 and S9 figures match. The reading of the 3 and 4 week rows holds: the model formula is treatment by phase (Table S6), the phase rows are main effects set against post-test and control, and the inoculation by 4 week row is -0.221 (-0.329 to -0.112). Study-level rows of Table S8 all cross zero. OSF qpuz8 returned 403 to me too and was not read. Later items repeated: OpenAlex and Crossref title searches (no journal version), the ScienceDB dataset abstract (27 papers, 51 experiments, 59,361, search to 21 August 2026), the one citing work (Gawronski and colleagues 2026, a review, not a reply). Authors compared by script with the authors line of every library note: no match on this question. The supplement leaves the reference label of each paper blank, so the 15 papers are not named. Fixed in place, wording only: Thesis narrowed to the three approaches that shifted the criterion; the extended analysis described as multi-phase, with the data-points caution from Table S6; the authors' own reading of the 3 and 4 week rows stated before the caution; the sixth study feature added; scope line of Key findings and the moderator bullet made exact. No number changed. wording_check --notes and --offline --cross: 0 hits; own 7-word scan against the PDF and supplement: only the method's name.", verdict: minor}
o3_p8: {date: 2026-12-27, added: [den-elzen-2026-bad-news-youth], changed: "Relation to held notes: the registered Dutch trial of the Bad News game linked as a fresh sample that points the same way; Key findings: the accuracy-prompt figures added from Table S7, opened again today"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD, both changed sentences. Sun: Crossref record (preprint, 26 May 2025, relation empty), OpenAlex abstract, the Research Square main PDF and the supplement docx downloaded and read today: 14 papers, 25 experiments, 19,260 and 15 papers, 30 experiments, 30,530 (Results; Table S3, inoculation arm 729), Table S7 rows, Table S6 formula (treatment by phase), Table S9 phase rows and the inoculation by 4 week row; 29 of 44 papers without data; OpenAlex and Crossref title searches, no journal version. Accuracy prompts in Table S7: ability 0.044 (-0.101 to 0.203), criterion 0.002 (-0.091 to 0.086); arm of 1,150 in Table S3. The den Elzen sentence against the publisher PDF (2,010 people aged 16 to 25, no AUC gain, exploratory lower ratings of true posts and stricter bias). Fixed in place, wording only: two lines of What it changes described the cards and the claim as they stood before today's corrections; they now carry the date. The Cards that depend on it section is left to the orchestrator's refresh. Impact bullets for this file: cured, none over-corrected. Stale no-note, 30,530-base and late-gain wording: none left in the body. wording_check --offline --cross: 0 hits; own 7-word scan against both full texts, the supplement and three abstracts: identifiers and the method's name only.", verdict: minor}
---
## Thesis
Most training given before people meet false claims does not make them better at separating true items from false ones. Three kinds (media literacy, inoculation, writing letters to elders) make them call more items false. Financial incentives are the one approach in this pool that sharpened judgement without that side effect.

## Method
Preprint, version 1, posted 26 May 2025, not peer reviewed (Crossref record; Research Square page, status "Posted"). The full text (21 pages, CC BY) and the supplement were read at Research Square on 2026-12-27.

- Design: a one-step Bayesian network meta-analysis of individual participant data, run with the R package multinma. Each participant's answers were recoded to true or false, and two signal detection scores were computed: discrimination ability and criterion (Materials and Methods).
- Search: Web of Science, ProQuest, PubMed and PsycINFO on 23 January 2024 and 21 October 2024. 16,345 records were screened and 44 papers were eligible. Only 15 supplied usable individual data. The other 29 gave none, or gave incomplete data and did not answer email (Results, first section).
- Samples: the post-test comparison uses 14 papers, 25 experiments and 19,260 people. The multi-phase ("extended") analysis, which adds pre-test and follow-up measurements, uses 15 papers, 30 experiments and 30,530 people. The check without imputed moderators uses 5 papers, 8 experiments and 12,331 people (same section; Table S3). The paper calls these totals participants. Table S6 lists the same totals as data points, and the pages opened do not say whether the multi-phase model counts a person once per phase.
- Arms in the post-test comparison (Table S3): control 9,228; media literacy 5,015; letters to elders 1,458; financial incentives 1,246; accuracy prompts 1,150; inoculation 729; bias awareness 377; feedback 57. The multi-phase analysis has 2,711 in inoculation arms and 1,466 in an inoculation plus feedback arm.
- Odd-numbered rating scales: midpoint answers were set to missing and those participants were dropped. The paper gives an overall loss of 27.68%.
- Risk of bias (Cochrane RoB 2): no experiment rated high; 33.33% low, 66.67% some concerns.
- The authors say the protocol was registered at OSF (osf.io/qpuz8) before coding. The OSF record returned 403 on 2026-12-27 and was not read. Data and code are said to be on OSF.
- The supplement does not name the 15 papers. Its risk-of-bias table quotes their methods sections. Those quotes show that some inoculation arms played the Bad News game and one took the Spot the Troll quiz.

## Key findings
Numbers are in signal detection units with 95% credible intervals, from the Results section and Tables S7 to S9. They are differences from control unless a bullet names another comparison.

- Inoculation: ability 0.002 (-0.127 to 0.144); criterion 0.104 (0.008 to 0.212). No gain in telling true from false, and a stricter threshold. The interval for the criterion only just clears zero, and the arm has 729 people.
- Media literacy: ability 0.078 (-0.002 to 0.161); criterion 0.106 (0.049 to 0.157).
- Writing letters to elders: ability 0.050 (-0.091 to 0.198); criterion 0.106 (0.016 to 0.201).
- Financial incentives: ability 0.199 (0.089 to 0.314); criterion -0.017 (-0.091 to 0.053). The only arm with a clear gain in ability.
- Accuracy prompts, feedback and bias awareness: no clear effect on either score. Accuracy prompts (1,150 people): ability 0.044 (-0.101 to 0.203); criterion 0.002 (-0.091 to 0.086) (Table S7).
- Moderators after treatment (Table S8, main rows): men, people over 50, people with more education and people with higher reflection-test scores scored higher on ability and were also stricter. Against Africa as the reference, Asian samples were more lenient, and European and Oceanian samples stricter. These rows compare groups of people, not arms. The treatment by moderator rows are a separate block of the table and are not summarised here.
- Study features (topic, images, social media cues, reuse of items across phases, scale type, balance of true and false items) did not moderate either score (Discussion; Table S8).
- Multi-phase analysis, against the immediate post-test (Table S9): ability was higher at 3 weeks, 0.154 (0.114 to 0.193), and at 4 weeks, 0.181 (0.126 to 0.238). The criterion was stricter at both points: 0.109 and 0.168. The 1 week row is too wide to read: 0.220 (-0.751 to 1.214) on ability. The authors read the 3 and 4 week rows as a gain in ability that takes weeks to appear (abstract; Discussion).
- Caution on that last result. The model is treatment by phase (Table S6), and the table note says rows are set against post-test and control. So the 3 and 4 week rows read as shifts over time that the control arm shares, not as gains from training. The interaction row for inoculation at 4 weeks is -0.221 (-0.329 to -0.112) on ability (Table S9). On this reading the inoculation arm did worse against control at 4 weeks than right after training. The main text does not discuss these rows. The reading is the librarian's, not the authors'. The skeptic checked it against Tables S6 and S9 and agrees.
- Egger tests found no sign of publication bias among the included experiments.

## Replication and critique
Checked 2026-12-27.

- Status: still version 1 of a preprint. Crossref lists no relation or update. The Research Square page lists no journal version. OpenAlex and Crossref title searches found no published version. OpenAlex: not retracted.
- A dataset record by four of the five authors was posted at ScienceDB on 19 October 2026 (doi 10.57760/sciencedb.016ia, abstract read at OpenAlex). It describes a larger pool: 27 papers, 51 experiments and 59,361 people, searched up to 21 August 2026. It reports no results. An updated analysis may follow.
- OpenAlex lists one citing work, a review by Gawronski and colleagues (2026, doi 10.1080/10463283.2026.2675803, abstract read). It is not a reply. No comment, correction or replication was found.
- Relation to held notes. The result agrees with [[modirrousta-galian-2023-gamified-inoculation]] and with the argument in [[higham-2024-difference-scores-discernment]]. It goes against [[simchon-2026-inoculation-sdt-meta]], which found better discrimination and no stricter bias in 33 experiments. It qualifies the discernment gain in [[lu-2023-inoculation-meta]], which rests on difference scores. Its coding of ratings into true and false follows [[pfander-2025-news-judgements-meta]]. A randomised trial of the Bad News game by an outside team, registered by the paper's own statement, [[den-elzen-2026-bad-news-youth]], is a fresh sample that points the same way: no discernment gain on AUC in 2,010 people aged 16 to 25, with lower ratings of true posts and a slightly stricter bias in exploratory analyses.
- Independence. None of the five authors, all at Central China Normal University, appears on any held note on this question (author lists of the 13 held inoculation and discernment notes compared, 2026-12-27). The data are not new. They are other teams' experiments, and the included papers are not named in the pages opened. Overlap with the experiments re-analysed in the two held re-analyses is likely and not confirmed. So this is an outside team's analysis, not a fresh sample, and it is left without an independence group.
- Limits. Not peer reviewed. 29 of 44 eligible papers are missing, and inclusion depended on authors sharing data. The inoculation arm in the main comparison is small. Data preparation, which includes dropping people with midpoint answers, lost 27.68% of participants. Follow-up phases come from a subset of studies, so differences between phases mix time with study. All outcomes are ratings of short items in surveys, the limit raised in [[tay-2026-short-format-claims]].

## What it changes in the map
A lead for the owners, not a grade ruling.

- [[prebunking]], [[inoculation-theory]] and the claim [[prebunking-durability]]: an outside team now sides with the critics on blanket doubt. Weight it as a preprint with a small inoculation arm.
- Until 2026-12-27 those files, written from the abstract, gave 30 experiments and 30,530 people as the base of the result. That is the multi-phase analysis. The post-test finding rests on 25 experiments and 19,260 people.
- Until the same date they also reported a gain after three to four weeks as an exception to the null. The supplement does not support reading that as a benefit of inoculation.
- The financial incentive result bears on any card that treats accuracy motivation as the lever.
- It adds nothing on how long a real effect lasts.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[inoculation-theory]]`, `[[prebunking]]`; claims: `[[prebunking-durability]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[review]]`; mind: `[[08-ethics-line]]`; other notes: `[[den-elzen-2026-bad-news-youth]]`, `[[higham-2024-difference-scores-discernment]]`, `[[lu-2023-inoculation-meta]]`, `[[maertens-2021-long-term-inoculation]]`, `[[modirrousta-galian-2023-gamified-inoculation]]`, `[[simchon-2026-inoculation-sdt-meta]]`.
