---
id: exam-predict-and-forecast
type: note
title: "Exam: predict and forecast"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Q51, stem: the length of the rise at the scenario date, counted from 22 February 2017"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "git show 1230f89 read: one clause in the Q51 stem. The San Francisco Fed letter opened today dates the rise from 22 February to 17 December 2017 at about ten months, so late November is about nine; its statement that no derivatives market existed before December 2017 supports the rest of the stem. The case agrees; the model answer uses no month count.", verdict: pass}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read: two sentences and one link added to the Q48 answer. Compared with the PubMed abstract fetched again (PMID 34620497, 200): 1,958 people in groups of 22 to 212, mean 59; on factual problems the pooled answer improved or did not change. Compared with the mercier-2022 note (Key findings: error of the group mean down in all six groups on one numeric question, two up and two down on the other; a different team from Navajas; large rooms) and with the claim exchange-after-first-estimates-helps (Why contested; What would change the grade): the claim says in terms that the study is not counted as support, for the two reasons the answer gives. The split by question rests on the note; the author manuscript at HAL answered 503 today and was not opened. The link resolves to a verified note. Leads: the held large-room study is now carried; the extremizing sentence rightly unchanged, since section 7 of the forecasting guide still grades that step a hypothesis and no note for Baron 2014 is held (OpenAlex record of 10.1287/deca.2014.0293 opened, five authors, not retracted). Neighbours read: the one-study line, the claim label contested and the 144-participant line still hold. No other copy of the one-study line in exams. wording_check --offline --cross: 0 prose hits; 7-word run test of the added lines against the abstract: 0 hits.", verdict: pass}
r6t_p8: {date: 2026-12-27, changed: "Q48: the held large-room discussion test added beside the one-study line (rooms of 22 to 212 people, error of the group mean down on one numeric question and not on the other, not counted as support by the claim), with its link. Extremizing sentence checked against the forecasting guide, unchanged."}
review:
  verdict: minor
  date: 2026-12-13
  by: skeptic
  checked: "All 20 questions, Q41 to Q60. 64 distinct links opened and their grade, status and procedure read. Every model answer cites at least one model card. Every link sits in a sentence with its exact current grade; one stale grade fixed (Q48). Simulation figures checked against the three simulation READMEs (threshold sweep and small-crowd counts, cascade seed-1 output and robustness notes, contagion sweep). Brier arithmetic recomputed (0.04, 0.09, 0.81; mean 0.3133; baseline 0.25). Mean of the five private numbers recomputed (0.62). Every other number traced to the card, claim, case or note named: 9.6 million followers (Kony, Pew para 15), 94% uninsured and 22 run banks (SVB), 10.4 million tweets (IRA), 1.4 reproduction number (Ice Bucket), factor of about six (Hong Kong), 48% recount and 2010s decline (3.5% and nonviolent claims), 10% of doublings (bubbles claim), 69.3%, 55.3%, one third and 15% (cascade README and card), 17/25/33%, 20 groups, 16 flipped and 10% to 43% (committed-minorities claim; Ye 2021 record re-fetched at OpenAlex, not retracted; Everall note), 18 minutes (Frey note). Probabilities are ranges with stated inputs; no trading instruction."
  fixes:
    - "Q48: stale grade. exchange-after-first-estimates-helps was labelled solid; it is contested (averaged peer estimates keep strong support, small-group discussion rests on one study). Relabelled with that reason."
    - "Q47: 'Leave that band only with a counted base rate' is not a rule in the repo and contradicted Q50, Q54, Q55, Q56 and Q57, which leave the 0.30 to 0.70 band without counted base rates. Narrowed: the band describes the seed log; 05-forecasting-protocol step 4 says write 'base rate not verified' and widen."
    - "Q52: added that the base rate is not verified (the case gives no count of weak banks not run on). Resolution fixed: a closure notice does not resolve 'a run'; now a regulator's report or closure notice naming a run, by the six-month date."
    - "Q53: 'most heavily shorted stocks are never squeezed' overstated the case, which says most stocks are almost never squeezed and short interest alone did not pick targets. Reworded to the case."
    - "Q54: the case says small early differences can decide fizzle or flood, and the 1.4 comes from celebrities only; both restored. 'Quick passing-on' was not in the case's foreseeable list; replaced with its two items (compliance with a public named ask; a fading spike). Added a resolution line."
    - "Q55: 'reach is not influence' is on network-degree-and-hubs (contested), not structural-virality; link and grade added. Framing card wording corrected to 'stated attitudes and emotions'. 'Mid-March' narrowed to the case's 'second week of March'."
    - "Q56: the 18-minute ship result was given without its limit. Added that it measures survival, not acts, and that the 18-wreck study found no link between sinking time and norm strength (ledger claim and frey-2010 note)."
    - "Q60: the two 'reasons to keep above zero' (individual-level design, three-month dose) are limits that cap what the trial can show, not reasons for a drop. Reordered with case content: the 2020 result covers one feed version in one season and critics say the comparison feed may have been unusually cautious; the two limits now stated as caps."
    - "Q50, Q57: added resolution lines (named source, definition fixed before logging). Q58: Ye 2021 minorities were bots; 'bot' added."
  recheck:
    date: 2026-12-13
    by: skeptic
    result: "to_verify followed. The three blocked files are now verified: exchange-after-first-estimates-helps (contested, librarian countersign), london-riots-2011 and black-lives-matter-2020 (procedure 2, status verified). Q48 re-read against the claim: contested, averaged peer estimates strong, small-group discussion on one study (Navajas 2018), Lorenz 2011 with 144 people; unchanged. Mean 0.62 recomputed. Q57 re-read against both cases: peaceful start, many deprived areas quiet, diffusion order explained after the fact, targets widen when police seem unable to respond, and 'vast majority of protests 2017 to 2021 with no arrests or injuries' (Pressman abstract, via the BLM case) all match. All 65 linked files now read status verified."
    procedure_note_recheck: "The five cases in the earlier procedure_note (hong-kong-protests-2019, leipzig-monday-demonstrations-1989, ice-bucket-challenge-2014, london-bombings-2005, ira-troll-farm-2016) now carry procedure 2 and status verified. Their questions were re-read against the current text: Q49 factor of about six (IPCC para 4.28, 2 million against 338,000); Q50 prison terms and fines (p. 91), foreseeable list, inverted-U emigration result; Q54 earlier versions for other causes (Sohn para 10), 1.4 from celebrities only, fizzle or flood, two foreseeable items; Q56 coded accounts, about half an hour, selection rival (survivors who chose to speak); Q59 10.4 million tweets (Senate p. 7), Facebook and Instagram effect unmeasured, both attitude studies observational. All match except the two fixes below."
    fixes:
      - "Q57: 'the library holds no base rate' was wider than the case, which says the sources it read hold none (with a searched list). Narrowed."
      - "Q59: the re-audited IRA case now calls a null on vote choice a reasonable prior in 2016 and says its firm base-rate status is hindsight. 'The base-rate expectation' narrowed to that wording."
    verdict: "minor; status verified. No trading instruction, no manipulation recipe."
  redteam:
    date: 2026-12-13
    seed: 20261218
    by: skeptic
    units: [Q46, Q47, Q56, Q58]
    checked: "Re-audited from scratch; earlier review lines not relied on. 16 distinct links opened; every grade label matches its file (forecasting-accuracy-differences-persist solid, the rest contested), every file reads status verified, and london-bombings-2005 carries procedure 2. Every answer cites a model card. Q46: contagion README confirms the below flag (default 0.0, adoption with 1 to m-1 active neighbours) and the below=0.05 sweep that restores spread on random ties; card boundary line and complex-contagion claim upgrade route read; Eckles 2024 PubMed abstract re-fetched (small sub-threshold adoption makes rewiring speed spread). Q47: Brier recomputed, (0.8-1)^2 + 0.3^2 + 0.9^2 = 0.94, mean 0.3133 against 0.25; forecasting note section 5, protocol step 4 and scoring paragraph read; log.csv holds 12 seed forecasts, 11 between 0.30 and 0.70. Q56: claim text read; Elinder 2012 abstract (18 disasters, over 15,000 people, no association between duration and norms) and Frey 2010 abstract (Lusitania 18 minutes, selfish behaviour dominated) re-fetched; Drury 2009 note and London Assembly paragraphs as cited in the case. Q58: Ye 2021 full text re-opened at Europe PMC (2, 3 or 4 bots, 17%, 25%, 33%; 20 groups; 16 of 20 trials diffused; group money reward); Everall 2025 abstract (10% to 43%); Ehret 2022 PubMed abstract (payoff-irrelevant partisan relabelling destroyed tipping); Centola 2018 abstract. None retracted. Ranges are labelled judgments; resolution criteria checkable (adoption beyond seeds at a fixed date; coded behaviour under a prior definition; audit date). No trading instruction, no manipulation recipe."
    verdicts:
      Q46: "pass"
      Q47: "pass"
      Q56: "pass"
      Q58: "pass"
    fixes: []
    fail_count: 0
r6_p8: {date: 2026-12-27, changed: "Q58: the second lab's 16 of 20 groups now carries its limit (3 switches did not last) and its 25% follow-up (37 of 56 tipped, 30 of 56 full conversion), the review's band is marked as adopter share, the identity study as a payoff push; Q52: the case's counted rate from March 2023 now stated (22 of 624 banks, 3.5%), with its hindsight limit, the 9 of 22 gap and the depositor-type rival; Q60: the case's foreseeable list restated as it reads today, the narrow claim on the time-ordered switch linked with both tests and its open check, reasons to stay above zero restated from that claim; Q49: the 48% recount held nearer an upper bound, size backed by the reproduced participation result, range moved to 30% to 55%; Q50: the pooled gap marked as not specific to autocracies, the African survey study and the Leipzig survey on repression added, the base-rate absence line given its search; Q51: the unresolved outside test of the 2019 result added; Q53: base-rate study scoped to recall-driven squeezes, definition dependence and the SEC staff finding added; Q41, Q44, Q45, Q48, Q54, Q56, Q57, Q59: thinness and absence lines scoped to what the card, claim or case says today; Purpose: base-rate line scoped to the library"}
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7 read in full: 15 model answers and the Purpose changed. Each changed sentence compared with the file it rests on as it stands today. Q41 threshold-models card (no held study of thresholds in a real crowd; built settings). Q44 fragility claim and cascades card (one third, 15%, the long-sequence result). Q45 complex-contagion claim (cheap one-off acts; two seeding trials; the runners study; one clustering experiment, no replication). Q48 wisdom-of-crowds card (144 people, no gain in collective error, no direct replication, the published reply). Q49 nonviolent claim, 3.5% claim and the dworschak-2023 note (missing-cases argument pp. 6-8; logged participants 0.387 and 0.520, no threshold tested; 48% recount). Q50 preference-falsification card with the tannenberg-2021, blair-2020 and opp-1993 notes and the chenoweth-2017 note. Q51 bubbles claim (one outside test, abstract only, both halves). Q52 SVB case (22 of 624, 3.5%, 1.7 to 2.1 points, 7.6% against 1.0%, 9 of 22, Kelly and Rose). Q53 short-squeezes card and GameStop case (recall-driven only; 9.9% recorded without a note; covering a small part of buying). Q54 structural-virality card and Ice Bucket case. Q56 panic claim, van-der-wal-2021 note (126 videos, no panic category) and London case (25 to 30 minutes, para 2.9 and pp. 36-37 testimony). Q57 both cases (93%, 2017 to 2021, three readings, patterned). Q58 claim with the ye-2021, mlakar-2026, everall-2025 and ehret-2022 notes (16 of 20, 3 of 7 two-bot switches not lasting, 37 and 30 of 56, 10% to 43% as adopter share, payoff change for half of each group); Mlakar record re-fetched at OpenAlex, not retracted. Q59 troll-farms claim and IRA case. Q60 Meta case and the narrow claim (3 months; about 7 weeks, 4,965 users; two unread errata; about 2 points of 100). Audit finding Q58 cured; the three o3 leads (Q49, Q50, Q51) cured, none over-corrected; no r6-leads entry. Whole file: 67 links, every grade label equals today (2 solid, 2 dead, the rest contested; validator reports no mislabelled link); simulation figures re-read in the three READMEs; Brier arithmetic and the 0.62 mean recomputed; forecasts log holds 12 rows. Absence and thinness lines tried by grep over library, map, claims, cases and frontier: Q41, Q45, Q48, Q50, Q51, Q52, Q53, Q54, Q55, Q56, Q57, Q59, Q60 all hold as scoped. No buy or sell instruction. wording_check --offline --cross: 0 prose hits. Four wording fixes in place: Q45 says which seeding trial was on a costly act; Q56 names the official review, which had no antecedent; Q57 scopes the foreseeable line to the spread; Q60 dates the corrected paper to the 2020 experiment, not to 2020. Ranges are judgments and are labelled so.", verdict: minor}
---
## Purpose

Twenty PREDICT questions, Q41 to Q60. They test base rates, reference classes, thresholds and tipping, calibrated probabilities, what to measure, how a forecast is scored and what would change it. Q41 to Q46 use the three simulations in `simulations/`. Q47 and Q48 use [[forecasting]] and [[05-forecasting-protocol]]. Q49 to Q60 use verified cases and ledger claims. Grades are given beside every card and claim.

How to read the ranges. Simulation figures are copied from the README of the named simulation. Counts come from the linked card, claim, case or note. Every probability range is a judgment built from those inputs. Where the library holds no counted base rate, the answer says so and widens the range. Market questions describe probabilities and never tell a reader to buy or sell.

## Questions

### Q41

A survey finds two crowds of 100 people with almost the same average willingness to riot. In crowd A the thresholds run 0, 1, 2 and so on up to 99. Crowd B is the same, except that the person with threshold 1 has threshold 2. Use `simulations/threshold` to predict each outcome. Then say how sure you would be about a real crowd with the same survey result.

**Model answer**

Run the classic demo. Crowd A ends with 100 of 100 acting. Crowd B ends with 1 of 100. The mean thresholds are 49.50 and 49.51. This is [[threshold-models]] (`contested`): the spread of thresholds decides the outcome, not the average. Inside the model the forecast is certain. For a real crowd it is not. The card's counter-evidence says a little random behaviour bridges gaps in the sequence. The card also says no held study measured individual thresholds in a real crowd beforehand, and that its experiments used built settings, so none shows that people in a street crowd carry stable thresholds. [[agent-based-models]] (`contested`) adds that a simulation shows rules are sufficient, not that they operated. A survey of average attitude supports only a wide range: 10% to 50% that one instigator's act spreads through most of the crowd. The library holds no counted base rate for this, so the range is a judgment. Measure the low end of the distribution, not the mean.
Common wrong answer: "Equal average attitude means equal outcomes."

### Q42

In the threshold simulation, thresholds are normal with a mean of 0.25. Your best estimate of the standard deviation is 0.12, and it could as easily be 0.13. Give the chance that most of the group ends up acting, first for a city of 10,000 and then for a workplace of 100. Say what you would measure next.

**Model answer**

The sweep in the README puts the jump at a standard deviation of 0.1222. With 10,000 agents and seeds 1 to 20, 0 of 20 runs passed 50% at 0.12 and 20 of 20 did at 0.13. So the city forecast is a bet on which side of the edge the true spread lies. With the two values equally likely, say 40% to 60%. With 100 agents the edge blurs: 5 of 20 runs tipped at 0.12 and 9 of 20 at 0.13. Say 25% to 45%. Both ranges hold inside the model only. [[threshold-models]] and [[critical-mass]] are `contested`, and the critical size moves with payoffs. Next, measure the spread of thresholds and count the people who would act first. See [[simulation]] for the limits of the method.
Common wrong answer: "The average person needs a quarter of the crowd, so the act cannot spread."

### Q43

Forty buyers choose between two suppliers, one after another. Each has a private signal that is right 55% of the time, and each sees the earlier choices but not the earlier signals. The last 36 all chose supplier A. Use `simulations/cascade` to say how likely it is that A is the better supplier. Then adjust for real people.

**Model answer**

[[informational-cascades]] (`contested`): once one action leads by two revealed signals, later choices carry no news. In the documented run with seed 1, 59.2% of cascades sat on the correct action and 40.8% on the wrong one. The README puts the public belief inside a cascade at 60%. So the model answer is about 60%, not near certainty. Real people differ. [[lab-cascades-form-but-subjects-under-follow]] is `solid`: subjects lean on their own signal more than would pay. The under-follow variant leaves the last agent right 65.0% of the time. A fair range is 58% to 68%. It falls toward 50% if the first buyers shared one source. Check for a price that moves with the choices, because the card says priced markets showed little herding.
Common wrong answer: "36 of 40 agree, so A is almost surely better." A long line of copiers adds no evidence.

### Q44

A herd has formed on the wrong option, and you believe it is an informational cascade. An auditor is about to publish one credible fact. Give the probability that the herd ends on the right option. Use the cascade simulation and the laboratory record, and say which of the two you weight more.

**Model answer**

The simulation is optimistic. With private signals right 55% of the time, a public signal of precision 0.70 flipped 69.3% of wrong cascades. The README warns that this straight flip is specific to that setting: with signals at 0.6, only 55.3% ended correct. The laboratory record is split, which is why the fragility half of [[rational-herding-and-fragile-cascades]] is `contested`. In the direct test, the [[informational-cascades]] card (`contested`) records that better-informed subjects broke only one third of cascades, and 15% after five or more matching guesses. On the other side, one laboratory ran long sequences and found cascades short-lived, with switches usually toward the correct state. Weight the human data over the model, and the direct test of a contrary fact over the long-sequence result: 15% to 45% for a long herd, higher for a short one. If the herd ignores the fact, suspect another mechanism such as [[reputational-herding]] (`contested`). [[tell-herding-from-common-information]] gives the checks. Resolve on a dated count of who switched.
Common wrong answer: "Cascades are fragile, so one fact will break it."

### Q45

A firm wants staff to adopt a costly safety routine. It can seed adopters inside one tight team, or scatter them across a workforce with random ties. In `simulations/contagion`, complex contagion needs two adopting contacts. Forecast which arm spreads further in the model and then in a real trial. Give a probability for the real trial.

**Model answer**

In the model the answer is stark. With two contacts required and fully random ties, 0 of 20 runs spread and mean adoption was 1.1%. On the clustered ring, 20 of 20 runs reached everyone. The real trial is close to a coin flip. [[simple-versus-complex-contagion]] is `contested`, and its network half rests mainly on one lab. The ledger claim [[complex-contagion]] is `contested` too. The reinforcement half has support from several teams, and it is firmest for cheap, one-off acts. For costly acts the held evidence is thinner and split. Two seeding trials, one of them on a costly farm technique, fit reinforcement without randomizing how many sources each person had. In one large natural experiment on a costly repeated behaviour, the friend-count effect vanished once variety of sources was controlled. The clustering half rests on one experiment from one lab, and no replication of it was found. Give 45% to 60% that the clustered arm wins. [[seed-adoption-of-a-costly-behaviour]] says to run both arms and log the forecast first. Score on adoption beyond the seeds at a fixed date.
Common wrong answer: Quoting the simulation's 20 of 20 as the real-world probability.

### Q46

You may take one measurement before the trial in Q45 starts. The contagion simulation has a `--below` flag: the chance of adopting with fewer adopting contacts than the threshold. Which quantity would you measure in a pilot? Say how each result would move your probability, and name the evidence behind your choice.

**Model answer**

Measure how often a person adopts after a single exposure. The simulation sets that chance to 0 by default, and the clustering result depends on it. The [[simple-versus-complex-contagion]] card (`contested`) states the boundary: if people sometimes adopt after one exposure, even rarely, shortcuts speed spread again. The ledger claim [[complex-contagion]] (`contested`) names this measurement as one route to a higher grade. A rate near zero supports clustered seeding. Move the Q45 range up, to 60% to 75%. A clear positive rate supports scattered seeding. Move it down, to 30% to 45%. Both moves are modest because one pilot is one sample. [[agent-based-models]] (`contested`) says a rule earns trust when it is measured, not assumed. Also count the separate groups behind each adopter's contacts. The card says variety of sources can matter more than their number.
Common wrong answer: "Measure average enthusiasm for the routine." The mean does not set the spread.

### Q47

A forecaster logs three forecasts at 0.80, 0.30 and 0.90. The outcomes are 1, 0 and 0. Compute her mean Brier score and compare it with the score for always saying 0.5. What should she conclude about her skill? What range of probabilities suits crowd questions with small reference classes?

**Model answer**

The three scores are 0.04, 0.09 and 0.81. The mean is 0.3133. That is worse than 0.25, the score for always saying 0.5 ([[forecasting]]). One confident miss did almost all the damage, because the penalty is squared. She should conclude little about her skill. [[05-forecasting-protocol]] says luck dominates a single outcome and the method is judged on the whole log. The lesson concerns overprecision. [[forecasting-and-calibration]] is `contested`: stable differences between forecasters are `solid` ([[forecasting-accuracy-differences-persist]]), but trained skill is `contested` ([[forecasting-skill-is-real-and-trainable]]). For crowd questions with few past cases, the repository's seed forecasts sit mostly between 0.30 and 0.70, for that stated reason ([[reasoning-2026-12]]). That describes the log; it is not a rule. [[05-forecasting-protocol]] step 4 says that with no counted base rate you write "base rate not verified" and widen the range. Do not retreat to 0.5 either. Hedging removes information.
Common wrong answer: "She is a bad forecaster." Three rows cannot show that.

### Q48

Five analysts each write a private probability for the same crowd event: 0.45, 0.55, 0.60, 0.70 and 0.80. They then talk for an hour. All five now say 0.80 and feel sure. Which number do you log, and what range do you report? Justify the choice with the evidence on pooled judgment.

**Model answer**

Log the plain mean of the private numbers: 0.62. Report the range 0.45 to 0.80, the spread before the talk. [[wisdom-of-crowds]] (`contested`) says pooling cancels personal errors that point in different directions. It also says agreement raises confidence whether or not accuracy rises. In an experiment on the card, 144 participants converged and grew more confident, and collective error did not improve. No direct replication of it was found, and a published reply reads the same data as less spread, not less accuracy. [[exchange-after-first-estimates-helps]] is `contested`: averaged peer estimates after a private first answer keep strong support, but small-group discussion rests on one study. A second team tested free discussion in rooms of 22 to 212 people: the error of the group mean fell on one numeric question and not on the other. The rooms were large and the questions two, so the claim does not count it as support ([[mercier-2022-discussion-crowds-wiser]]). So the talk may carry real information, though not proof of it. But the group did not average. It moved to its highest member, which looks like one voice dominating, a failure condition on the card. [[crowd-wisdom-needs-independence]] stays `contested`. Do not extremize: [[forecasting]] grades that step a hypothesis. Score both 0.62 and 0.80 on resolution and keep the comparison.
Common wrong answer: "They all agree at 0.80, so 0.80 is the best estimate."

### Q49

A commentator says a protest campaign has put 4% of the population on the street and so must win, citing the 3.5% rule. Counts of the largest march differ widely between sources. Give the probability that the campaign achieves its main goal, and name your reference classes. Use Hong Kong in 2019 to show the measurement problem.

**Model answer**

The rule is `dead` ([[the-3-5-percent-rule]]). Its author records two campaigns above the line that failed and calls it a tendency. [[critical-mass]] (`contested`) says no fixed share holds, and that coordination results do not carry over to contests where the other side can use force. Use two reference classes. Broad: nonviolent campaigns, where one recount gives 48% success ([[nonviolent-campaigns-succeed-more-often]], `contested`). Hold that nearer an upper bound than a midpoint: a peer-reviewed re-analysis argues that failed nonviolent campaigns are the cases most likely to be missing from the recorded list. Narrow: recent campaigns, where the original author reports that success fell in the 2010s. Large size is a reason to move up a little: when an outside author re-ran the dataset's own regressions, the logged number of participants stayed a firm predictor of success. That is a graded link, with no threshold tested. Say 30% to 55%, not certainty; the range is a judgment from these inputs. The input is weak as well. In [[hong-kong-protests-2019]] two counts for one march differ by a factor of about six, so the 4% may be far lower. Resolve on a named concession by a set date.
Common wrong answer: "Above 3.5% always wins."

### Q50

It is September 1989. In Leipzig a small weekly march has just been punished with prison terms and fines, and public loyalty to the regime still looks firm. Forecast the chance that the marches reach mass scale within a year. Say what public behaviour can and cannot tell you, and name your update triggers.

**Model answer**

Public calm is weak evidence. [[preference-falsification]] (`contested`) says costly dissent hides private views, so a regime can look stable until a few defections trigger a reversal. The card limits itself: a meta-analysis of list experiments finds the hidden gap is typically under 10 percentage points. That pooled figure is not specific to autocracies. One held observational study of African surveys finds a bias in answers about the government in more autocratic countries, among people who think the government ordered the survey; it gives no size in percentage points. The ledger adds that the link to sudden collapse is inferred after the fact ([[preference-falsification-and-sudden-cascades]], `contested`). The library holds no counted base rate of such breakouts (searched: library notes on campaign lists and on uprising onsets; the lists count campaigns that already reached scale, and a held forecasting test of onsets, [[chenoweth-2017-structural-conditions]], gives no rate). Write "base rate not verified" and stay wide: 5% to 25%. [[leipzig-monday-demonstrations-1989]] lists what was foreseeable: a fixed place and day, real costs, and discontent of unknown width. Timing and scale were not. Update up if turnout grows week on week after punishment. Update down if it shrinks. Do not treat fear as the only brake: in a survey of Leipzig residents taken a year later, expected repression made no difference to who joined. Emigration is ambiguous: county protest rose with it up to a point, then fell. Resolve by September 1990 on a turnout count from a named source, with "mass scale" set as a number before logging.
Common wrong answer: "Nobody protests, so the regime is safe." Its mirror, "collapse was obvious", is hindsight.

### Q51

It is late November 2017. Bitcoin has risen for about nine months, no derivatives market exists yet and short selling is hard. Forecast the chance that the price gives back most of the rise within a year. Say which features raise the risk, which cannot be forecast, and how the call would be scored.

**Model answer**

Start with the base rate. In the ledger, a study of world markets found about 10% of doublings were given back, while a United States industry study found that a sharp run-up predicts a substantially higher chance of a crash ([[bubbles-are-identifiable-in-advance]], `contested`). The one held test of the industry result from outside its team does not settle it: a 2026 working paper, read in abstract only, says both that it repeated the 2019 findings and that booms do not reliably predict crashes. The classes disagree, so start between them. Adjust up modestly: sceptics could not easily short ([[limits-to-arbitrage]], `contested`). [[minsky-kindleberger-anatomy]] (`contested`) describes the sequence, but says most price booms do not crash and gives no timing rule. A fair range is 20% to 45%. [[bitcoin-bubble-2017]] marks raised risk as foreseeable and the date of the peak as not. [[detect-a-late-stage-mania]] lists the checks. Score a binary statement with a price level, a source and a date. This is a probability, not an instruction to buy or sell.
Common wrong answer: "It is a bubble, so it bursts next month." A stage is not a clock.

### Q52

At the end of 2022 a bank has about 94% of its deposits uninsured, and rising rates have cut the value of bank assets. Forecast the chance of a run on this bank within six months. Say what makes the bank fragile, why fragility is not a date, and what you would watch.

**Model answer**

The exposure was knowable. The date was not ([[silicon-valley-bank-run-2023]]). [[reflexivity]] (`contested`) explains the fragility: belief that a bank is unsafe causes withdrawals, and withdrawals make it unsafe. A bank with losses, thin capital and uninsured funding can therefore be run on. The case holds one counted rate, from one episode. In a payments study of 624 banks, 22 were run on between 9 and 14 March 2023, a rate of 3.5%. One standard deviation more in the uninsured share of deposits added about 2 percentage points, and listed banks were run on at 7.6% against 1.0% for private ones. These figures were estimated from the run itself, and they describe a panic week that nobody could date at the end of 2022, so they are hindsight and not a six-month base rate. Balance sheets shifted the odds and did not name the victims: some weak banks were spared, and 9 of the 22 run banks were in the worst tenth on none of four weakness measures. A rival working paper argues that the kind of depositor, crypto and venture-capital firms, picks out the run banks better. Give one fragile bank 5% to 20% over six months, the upper end for the unusual funding. Watch who the depositors are, and watch for a public signal that all large depositors see at once, such as a loss announcement. That is the common-signal rival, strong here; see [[tell-herding-from-common-information]]. [[threshold-models]] (`contested`) fits, but no threshold was measured beforehand. Resolve on a regulator's report or closure notice that names a run, by the six-month date.
Common wrong answer: "A weak balance sheet makes a run certain."

### Q53

After January 2021 an analyst asks how likely another squeeze is in one stock whose short interest is very high. Use the GameStop case and the base-rate evidence. Give a probability range for a squeeze in the next quarter, say what to measure, and say how the forecast must be worded so it can be scored.

**Model answer**

Start from the base rate, not the famous case. [[short-squeezes]] (`contested`) says the base-rate study held in the library finds recall-driven squeezes very unlikely outside the hardest-to-borrow stocks, and that short interest alone says little. The card warns that the base rate depends on the definition. That study counts only squeezes that begin with a lender's recall. A 2025 study recorded on the card, with no library note and so no weight, also counts squeezes set off by price rises and finds one in 9.9% of United States stocks in a quarter. [[gamestop-2021]] agrees on the narrow count: recall-driven squeezes are very unlikely in most stocks, short interest alone did not pick the crowd's targets, and the sources it read give no rule for the date or the size. The famous case is also a poor model of a squeeze: SEC staff found that short covering was a small part of the buying. For one named stock give 3% to 15% for the quarter, and say which definition the number is for. Go toward the top only if lendable shares are scarce and the shorts cannot wait. Fix the definition first: a stated price rise over stated days, from a named data source. Measure borrow conditions and free float, not forum volume alone. [[meme-stocks]] (`contested`) covers the retail side. This is a probability, not a trading instruction.
Common wrong answer: "Short interest above the float guarantees a squeeze."

### Q54

A charity plans a cheap, public challenge in which people film a stunt and name friends to follow. It asks for the chance of matching the Ice Bucket Challenge. Give a probability before launch. Say what you would measure in the first week, and how far that should move the number.

**Model answer**

Before launch stay low: 1% to 5% for comparable scale. The library holds no count of challenges that failed, so the base rate is not verified (searched: library text for challenge and for counts of cascade size; the held diffusion studies say most online cascades stay small and give no rate for charity challenges). The direction is firm. [[cumulative-advantage]] (`contested`) says an early lead can be luck, and [[social-influence-makes-hits-unpredictable]] is `contested`. [[ice-bucket-challenge-2014]] records that the stunt existed earlier without taking off, and that with a reproduction number near 1.4, measured among celebrities only, small early differences can decide between fizzle and flood. Only the form was foreseeable: compliance with a public, named ask, and a spike that fades. After launch, measure early growth and whether an account with large measured reach passes it on ([[structural-virality]], `contested`). The card warns that reach must be measured, not read off a follower count. [[forecasting]] notes that early growth is informative once a cascade is running. Strong first-week growth could justify 15% to 30%. [[explain-a-viral-event]] lists the checks. Resolve on a count named before launch, such as money received by a set date, against the case's 2014 figure.
Common wrong answer: "Copy the design and the result follows."

### Q55

A campaign video passes tens of millions of views in a week and calls for a street action six weeks later. The organisers expect a large turnout. Forecast the chance that the street action is large in most target cities. Use the Kony 2012 case, and say what to measure in place of views.

**Model answer**

Views are a poor guide to turnout. In [[kony-2012]] reported views jumped on the day an account with 9.6 million followers posted. That fits [[structural-virality]] (`contested`): big events grow from a few large broadcasts. [[network-degree-and-hubs]] (`contested`) adds that reach is not influence. Watching is cheap and passes on one contact. A street action is costly and is said to need several sources ([[simple-versus-complex-contagion]], `contested`). [[collective-action-framing]] (`contested`) says frames move stated attitudes and emotions far more than behaviour. In the case the April action was sharply scaled back, and its turnout is not established. Give 5% to 20%. Move up only for measured commitment, such as local sign-ups and earlier offline events ([[resource-mobilization]], `contested`). Guard against hindsight: in the second week of March the visible numbers pointed the other way. Resolve on counted turnout from a named source.
Common wrong answer: "Tens of millions of views means a mass turnout."

### Q56

An emergency planner asks for the chance that passengers trapped in a bombed underground train will panic and trample each other, as opposed to helping. Give a range. Name the conditions that would raise it, and say why the evidence does not allow a tight number.

**Model answer**

Give 5% to 15% for mass panic as the main response. The ledger claim [[mass-panic-in-disasters-is-rare]] is `contested`. Many independent lines agree, but no source gives a frequency of panic and none is a meta-analysis. The nearest held count codes 126 videos of incidents and has no panic category. That is why the number cannot be tight. In [[london-bombings-2005]] a coded analysis of survivor accounts found selfish acts rare and mutual help more common, and passengers on one train organised themselves for 25 to 30 minutes. [[collective-resilience]] (`contested`) predicts that. Two things weaken it. The accounts come from survivors who chose to speak. And the official review that the case rests on prints testimony of screaming, of a false alarm that spread in the dark, and of flight from a bus. None of it reports a selfish act, but it is not only calm help. Raise the number when time is very short and exits seem to be closing. One maritime study reads self-saving in who survived on a ship that sank in 18 minutes. Hold this loosely: it measures who survived, not what people did, and a study of 18 wrecks found no link between sinking time and norm strength. [[assess-a-claim-of-mass-panic]] lists the markers. Score on behaviour coded from records made at the time, under a definition fixed beforehand.
Common wrong answer: "Panic never happens." That overstates a `contested` claim as much as "crowds always panic".

### Q57

A peaceful protest over a police shooting is planned for Saturday in a deprived district. A city official wants two forecasts: the chance of serious disorder that night, and which other districts would follow. Use the London 2011 case. Say which forecast is feasible and which is not.

**Model answer**

The first forecast is feasible but wide. [[london-riots-2011]] states that the sources it read hold no base rate of such protests that stayed peaceful. Another case, [[black-lives-matter-2020]], gives two counts from the United States. The vast majority of protests from 2017 to 2021 had no arrests and no injuries. In summer 2020 one event dataset found no demonstrator violence or destruction in more than 93% of that movement's demonstrations. That is another country and another year, so it is a guide only. Start low: 5% to 20%. [[riot-escalation]] (`contested`) names what to watch: force applied to everyone alike unites a mixed crowd against the police. [[indiscriminate-policing-escalates-crowd-conflict]] is `contested`, a known risk and not a forecast. Update up if police visibly cannot respond, because targets then widen. The second forecast is not feasible as a list of districts. The card covers escalation inside one event only. In the case many deprived areas stayed quiet. Three readings of the spread all fit after the fact: identity-based diffusion, repeat choice of the same areas, and contagion by closeness. About the spread, the case counts as foreseeable only that disorder would be patterned, not random. Say so plainly. Resolve the first forecast on a named police record for that night, with "serious disorder" defined before logging.
Common wrong answer: "Deprivation predicts where a riot spreads."

### Q58

A company wants all teams to switch to a new file-naming convention. A quarter of staff will use only the new one. A consultant says 25% is the tipping point, so success is assured. Give the probability of a full switch. Say how it changes if the old convention marks team identity.

**Model answer**

The 25% law does not exist. [[committed-minorities]] (`contested`) says the critical share depends on payoffs, group structure and who the minority are. The ledger claim [[committed-minorities-flip-conventions]] is `contested`: one experiment carries the 25% figure, with minimal stakes, and its authors say 25% is not a universal value. Still, this case is close to that experiment's terms: pure coordination at low cost. A second lab used real money and a different game. It put committed bot minorities of 17%, 25% or 33% into 20 groups of 12 seats. In 16 the regular players all chose the alternative at some round, but 3 of those switches, all with the 17% minority, did not last. The same group then held a consistent 25% bot minority fixed, in 56 groups. On the paper's main outcome, which rests partly on rater judgment, 37 tipped. On the preregistered outcome, full conversion, 30 did. A review of models and experiments found take-off at adopter shares anywhere from 10% to 43%; that share counts everyone who has adopted, not a committed core. Give 50% to 75%. Lower it sharply if the old convention marks team identity: in one study a partisan label that changed no payoff stopped tipping, though the push there was a payoff change for about half of each group, not a committed minority. The minority must also interact with the rest. Measure the cost of switching and who the committed are. Log the forecast with [[write-a-forecast]], resolved on an audit date.
Common wrong answer: "25% is the tipping point."

### Q59

A report reveals that a foreign troll operation posted millions of messages before an election. A journalist asks for the probability that it shifted vote intention by one percentage point or more. Give a range, the base rate behind it, and the kind of study that could resolve the question.

**Model answer**

Start from the persuasion base rate. [[mass-persuasion-is-easy]] is `dead`, and the [[propaganda]] card (`contested`) puts effects near zero on choices with strong prior cues. [[troll-farms-shift-opinion]] is `contested` and sits at the bottom of that grade. The best direct tests found no meaningful shift, and exposure was concentrated among strong partisans. The only field evidence for a shift is one correlation, in aggregate data, between retweets of troll content and one candidate's polls. [[ira-troll-farm-2016]] calls a null on vote choice a reasonable prior, and notes that its firm base-rate status came only with later studies. Volume is not effect: the case counts 10.4 million tweets. Give 2% to 10%. It is not zero. The case records that the sources it searched do not measure the effect on Facebook and Instagram, and the two attitude studies are observational. A resolving study would link a survey panel to each person's measured exposure, with the threshold fixed in advance.
Common wrong answer: "Millions of posts must have moved millions of votes."

### Q60

A platform plans to switch a sample of users from an engagement-ranked feed to a newest-first feed for three months before an election. Forecast the chance that the switch measurably lowers affective polarization in that sample. Use the 2020 Meta studies, and name one outcome you do expect to move.

**Model answer**

Expect exposure to change and attitudes to hold. [[meta-election-studies-2020]] lists small attitude effects as foreseeable, since [[mass-persuasion-is-easy]] is `dead`. It says ranking was expected to move exposure, but not by how much: most of the evidence on the [[engagement-ranking]] card (`contested`) came later. It also records a surprise: the newest-first feed raised exposure to untrustworthy sources. The switch itself has two tests. The ledger claim [[time-ordered-feed-leaves-affective-polarization-unchanged]] is `contested`. On Facebook and Instagram in 2020, for 3 months, and on X in 2023, for about 7 weeks with 4,965 users, moving people from the ranked feed to a time-ordered one left affective polarization without a significant change. The claim stops short of solid because two published corrections to the paper on the 2020 experiment have not been read. The wider claim [[algorithms-drive-polarization]] is `contested`. Give 5% to 15% for a measurable drop in [[affective-polarization]] (`contested`). Keep it above zero for four reasons. A null means not detected. Each platform has one test. The project's own later paper confirms that Meta made temporary ranking changes around the election, so the ranked feed in the 2020 comparison may not have been the everyday one. And a time-ordered feed is not a low-hostility feed: in a 10-day test on X, moving hostile political posts down or up shifted feeling toward the other party by about 2 points out of 100. Two limits in the case also cap what this trial can show: an individual-level treatment cannot test a network-level change, and three months cannot show slow effects. Predict with more confidence, 70% to 85%, that what users see shifts. Resolve on a preregistered outcome and threshold. Read a null as a null for this dose, not for years of use.
Common wrong answer: "Remove the algorithm and polarization falls."
