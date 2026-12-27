---
id: preference-falsification
type: model-card
title: Preference falsification
branch: 2
grade: contested
sources: [kuran-1995-private-truths, kuran-1991-now-out-of-never, granovetter-1978-threshold, jiang-2016-lying-or-believing, lohmann-1994-informational-cascades, blair-2020-sensitivity-bias, shen-2021-self-censorship, frye-2017-putin-popularity, pfaff-2003-exit-voice-dynamics, opp-1993-dissident-groups-networks, andreoni-2021-social-tipping, matthes-2018-spiral-silence-meta]
related: [pluralistic-ignorance, spiral-of-silence-model, threshold-models, informational-cascades, critical-mass, normative-conformity, reputational-herding, networked-protest, political-opportunity]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 read in full. Compared with the notes: jiang-2016 with the studies it records (Tannenberg 2021, 228,000 people in 37 countries; Carter 2024; DeSisto 2026), shen-2021, frye-2017, blair-2020, andreoni-2021 (54 groups, 1,020 people, 96%), matthes-2018 (.10, .34; 66 studies), opp-1993. The count lines on held measurements and the one-natural-experiment line were tried by grep over library/ and hold. carryback.py at score 3 read. Wording check: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one pointer sentence added to the Leipzig bullet in Evidence, one bullet added to Rival explanations (exit), one source added. Compared with the pfaff-2003-exit-voice-dynamics note (verified; Method, Key findings, Replication and critique) and with the abstract re-fetched at OpenAlex (doi 10.1086/378342, 200, not retracted): East German revolution of 1989-90, variation across counties, inverted U between emigration and protest, no coefficients. The card says abstract only and names the county as the unit. The causal wording sits under Rival explanations and follows the note, which also records that a third local factor is not ruled out. Grade contested unchanged; the new source is a rival, not support. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands and matches the ledger claim preference-falsification-and-sudden-cascades."
    - "Abstracts of Jiang and Yang 2016 and Blair 2020 re-fetched on OpenAlex; claims and numbers match. No edits."
glossary:
  preference falsification: Stating a public preference that differs from the private one because honest expression is costly.
  private preference: What a person would choose in a secret ballot.
  public preference: What a person says or shows in front of others.
  list experiment: A survey design in which respondents report only how many listed items they agree with, hiding their answer on the sensitive item.
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T1: X0107 (downstream)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1086/378342 (200): Pfaff abstract.'
  - Note pfaff-2003-exit-voice-dynamics read.
  changes:
  - 'Rival explanations: added exit as a second rival for the Leipzig marches (county-level inverted U between emigration and protest; abstract only). Evidence, Leipzig bullet: one pointer sentence.'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - pfaff-2003-exit-voice-dynamics
carryback_p8: {date: 2026-12-26, added: [opp-1993-dissident-groups-networks], thin_lines_changed: 1, twins_14: {date: 2026-12-27, added: [], thin_lines_changed: 3, changed: "mechanism step 7, sanction condition, Kuran model wording, China measurements (two, not one), limit on the Blair base rate"}, r2_sign: {date: 2026-12-27, added: [andreoni-2021-social-tipping, matthes-2018-spiral-silence-meta], thin_lines_changed: 2, changed: "recorded 37-country survey study and recorded 2026 list-experiment critique added; laboratory test of the threshold half and the pooled link between opinion climate and voice added; grade paragraph recounted; grade untouched"}}
---
## Claim
Where open dissent is costly, people state public preferences that differ from their private ones, which can make an arrangement look stable until a few defections trigger a fast public reversal; how large the hidden gap usually is remains disputed.

## Mechanism
1. Each person has a private preference and chooses a public one.
2. Honest expression carries a social cost, such as sanction or lost reputation.
3. Each person has a threshold: the share of others who must dissent openly before they will too.
4. With high costs, almost nobody dissents. Public opinion looks solid. Nobody, dissidents included, can see the private distribution.
5. A shock lowers the cost or raises private discontent. A few low-threshold people defect.
6. Each defection raises the visible share and pulls in the next threshold group. Public opinion flips quickly.
7. After the flip, the event is easy to explain, although nobody foresaw it.

The threshold logic comes from [[granovetter-1978-threshold]]. See [[threshold-models]].

## Boundary conditions
- It needs a real cost for expression and a way to monitor who says what.
- Concealment was higher under regimes with no electoral competition for the executive. [[shen-2021-self-censorship]]
- In the one natural experiment held, falsification was strongest among people who could reach alternative information and had also been exposed to political sanctions. A sudden, visible threat is not the only condition: two later studies in China found large gaps without naming such a shock (see Evidence). [[jiang-2016-lying-or-believing]]

## Evidence
- Theory: a model of private and public preferences, with a reading of the 1989 East European revolutions. The article's abstract states no personal threshold; secondary accounts of the book describe a threshold-style model. The article note records that the same author had set the account out in a paper dated April 1989, before the events, with no note of its own. There is no new quantitative data. Article and book count as one source. [[kuran-1991-now-out-of-never]] [[kuran-1995-private-truths]]
- Direct measurement: a national Chinese survey was in the field in 2006 when a political purge hit Shanghai. Among Shanghai respondents, expressed support rose sharply after the purge. The authors' measure of actual support fell, and the abstract calls the fall equally marked; it gives no size for either change. One event, one city. The note records two list-experiment studies in China by different teams, neither with a note of its own. One, from 2019, put self-censorship of regime support at 24.5 to 26.5 percentage points in a web sample. The other, from 2024, found party approval above 90% when asked directly and between 50% and 70% in lists, and read the gap as fear of repression. Both agree on direction; neither followed a change over time. [[jiang-2016-lying-or-believing]]
- A documented cascade: 42 Monday demonstrations in Leipzig between 1989 and 1991. Turnout dynamics fit a process in which protest size carries information. This supports the sudden shift but with a different mechanism. [[lohmann-1994-informational-cascades]] A second rival for the same marches is exit; see Rival explanations.
- The threshold half has a laboratory test. In 54 groups with 1,020 participants, the experimenters set the preferences through payoffs, and a threshold model correctly predicted in 96% of instances whether a harmful norm was dropped. Harmful norms often survived, because moving first cost too much. Nothing was hidden by fear there, so it tests the cascade and not the falsification. [[andreoni-2021-social-tipping]]

Grade: contested, matching the ledger claim [[preference-falsification-and-sudden-cascades]]. The supporting side has no replication or meta-analysis in the library (searched 2026-12-27: the Replication and critique sections of the notes cited here). Three supporting measurements are recorded inside those notes without notes of their own, two in China and one across 37 African countries, and they carry no weight here. No field source measured hidden preferences first and then watched a cascade arrive.

## Best counter-evidence
- A meta-analysis of about 30 years of list experiments finds that sensitivity bias is typically under 10 percentage points and near zero in some domains. Its abstract does not say how many of the pooled studies come from authoritarian states, so using the figure for such regimes is an extrapolation. [[blair-2020-sensitivity-bias]]
- List experiments in Russia in early 2015 put support for Putin at about 80%, within 10 percentage points of direct polls. The note records the same team's repeat for late 2020 to mid-2022: a naive reading put him 10 to 20 points below the polls, placebo tests showed the list method itself deflates estimates, and the authors judged him roughly as popular as polls suggest while saying they cannot be definitive. It also records a wartime online survey of 3,000 Russians by another team, 71% support for the war when asked directly against 61% in a list. A 2026 paper recorded there argues that gaps of this kind partly reflect weak preferences and a list format that can set a higher bar for stating support, and that few Russian respondents lie outright. None of the three has a note of its own. [[frye-2017-putin-popularity]]
- A cross-national index built from skipped questions finds that citizens of many authoritarian states do not avoid regime questions more than citizens of democracies. The same note records a 2021 study, with no note of its own, that points the other way: among more than 228,000 respondents in 37 African countries, believing that the government had commissioned the survey biased answers on trust and approval in more autocratic countries and not in more democratic ones. [[shen-2021-self-censorship]]
- A retrospective survey of Leipzig residents, taken a year after the 1989 marches, found that expected repression made no difference to taking part; political discontent weighted by a sense of influence did, and friendship networks carried the mobilisation. That conflicts with a fear-based threshold account. Answers given after the regime fell may be coloured by the outcome. Abstract only. [[opp-1993-dissident-groups-networks]]
- The everyday pull of opinion climate looks small. In a meta-analysis of 66 studies with more than 27,000 participants, perceived support for one's opinion correlated with voicing it at r = .10. The largest value, r = .34, came with family, friends or neighbours. That measures staying silent, not stating a false view. [[matthes-2018-spiral-silence-meta]] See [[spiral-of-silence-model]].
- Limits of this side: list designs can deflate estimates, and a nonresponse index cannot see a false "yes". The base rate may understate the gap under acute threat.

## Rival explanations
- Information, not unmasking. In the Leipzig account, protests reveal facts about the regime and people update their beliefs. Preferences change. They were not fixed and hidden. See [[informational-cascades]].
- Exit, not unmasking. Across East German counties in 1989 and 1990, protest rose with emigration up to a point and fell beyond it, an inverted U. That makes the emigration wave a driver of protest in its own right, which an information-only account does not cover. Abstract only; the unit is the county, not the person. [[pfaff-2003-exit-voice-dynamics]]
- Independent people responding to the same signal. An external shock, such as a patron state withdrawing its backing, lowers the cost for everyone at once. Each person acts on the shock, not on the sight of others.
- Sincere support. Measured approval is mostly real, and the regime falls for other reasons: elite splits, fiscal crisis or loss of coercive capacity.
- Selection, not influence. Early protesters are a self-selected set with low costs or strong grievances. Rising turnout may reflect new kinds of people becoming able to attend, not earlier marchers persuading them.

## Real example
East Germany, 1989. Hidden dislike of the regime made it look secure. Mass Monday demonstrations in Leipzig then grew, and the regime lost its viability. Leaders, participants and outside observers were surprised. Kuran reads this as hidden dislike becoming visible once fear dropped. Lohmann reads the same marches as signals that spread information about the regime. The turnout record cannot separate the two readings.

## How to use it
- Forecasting: discount public statements where dissent is costly. Start from the base rate of hidden opinion, usually single-digit percentage points, and raise it only on specific evidence, such as a recent visible sanction or a list-experiment gap already measured in that country.
- Marketing and research: customers and employees understate complaints when the asker has power over them. Use anonymous or indirect questions. Compare what people say with what they do.
- Trading: professionals may voice the consensus view while privately doubting it, because being wrong alone is costly. This can add to the chance of abrupt repricing. It does not say when. See [[reputational-herding]].
- Ethics: never use this to expose individual dissenters.

## How it fails or backfires
- Over-reading: assuming a silent majority agrees with you. Most measured gaps are small.
- Unfalsifiable use: every surprise is explained by hidden preferences, and every non-event by thresholds not yet reached.

## Diagnostic questions
1. What does honest expression cost here, and who can observe it?
2. Do indirect or anonymous measures diverge from direct ones, and by how many percentage points?
3. Did a recent visible sanction raise the cost of speaking?
4. After a shift, are people changing beliefs because of new information, or voicing old ones?
5. Is there a connected chain of low-threshold people, or a gap that would stop a cascade?
