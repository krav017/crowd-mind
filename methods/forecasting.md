---
id: forecasting
type: note
title: "Forecasting: probability forecasts for crowd events"
status: verified
author_agent: modeler
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "every stated grade compared with the linked card or claim; all match"
    - "every number traced to the linked source note or claim file"
  notes:
    - "worked Brier example recomputed: 0.04 + 0.09 + 0.81 = 0.94, mean 0.3133"
    - "section 9 compared with tools/score_forecasts.py: seven columns, ten bins and the 0.25 baseline match the code"
  fixes:
    - "2026-12-13 skeptic recheck (file owned by the modeler, author_agent unchanged): section 7 said exchange-after-first-estimates-helps is graded solid. The ledger claim is contested. Label corrected to contested, and the sentence now states the claim's split: averaged peer estimates keep strong support (Becker 2019 preregistered with internal replication, plus Jayles 2017), while small-group discussion rests on Navajas 2018 alone. Mechanical fix; no other grade in the file changed (script check of every grade label against its card or claim)."
modeler_fix_r6:
  date: 2026-12-20
  agent: modeler
  location: "section 2, list of crowd-accident count sources"
  old: "All three crowd-accident databases, Yang 2024 included, were said to be built from press reports."
  new: "Feliciani 2023 and Hsieh 2009 stay press-based. Yang 2024 is now described as mostly news: 246 of 293 incidents from the Factiva search, 47 from Wikipedia and a crowd-safety website."
  note_location: "library/frontier-2020s/yang-2024-crowd-disaster-database.md, Method, Sources paragraph (paper sections 4.1, pp. 5 to 6)"
recheck_r6:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  checked:
    - "Section 2, crowd-accident bullet (line 53), both changed sentences. Feliciani: note Thesis and Method say press and media reports. Hsieh: note Method says a LexisNexis search then English-language news sites. Yang: 293 incidents, 246 from the Factiva search, 47 from Wikipedia and a crowd-safety website, matches the note's Method, Sources paragraph and the paper. 246 + 47 = 293."
    - "Cited notes feliciani-2023-crowd-accident-trends, hsieh-2009-human-stampedes-epidemiology and yang-2024-crowd-disaster-database are verified: true and status: verified."
    - "Own words: no run of 7 or more words shared with the Yang paper text on pp. 5 to 6."
  opened:
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes): PDF p. 6, section 4.1, gives 293 in all, 246 from the Factiva keyword search (47 of them only from Chinese news) and 47 more from the supplementary Internet sources; p. 6 names them as Wikipedia and a crowd-safety website."
modeler_fix_r6z:
  date: 2026-12-20
  agent: modeler
  reverses: "modeler_fix_r6, which misread Yang 2024 as mostly news with 47 incidents from Wikipedia and a crowd-safety website"
  location: "section 2, crowd-accident bullet in the list of count sources"
  old: "The first two are built from press reports. Yang is mostly news: 246 of its 293 incidents came from a search of the Factiva news archive, and the other 47 from Wikipedia and a crowd-safety website."
  new: "All three are built from news or press reports. Yang found 246 of its 293 incidents through a search of the Factiva news archive and 47 through Wikipedia and a crowd-safety website. Every incident still had to have been reported by a well-known news publisher, and each was coded from up to three news articles."
  why: "The 47 were found through those websites, not coded from them. Yang inclusion rule II (PDF p. 5) requires news reporting; up to three news articles per disaster were downloaded as the data source (p. 6); section 4.2 (p. 6) codes those articles. So all 293 are coded from news, and the pre-r6 wording 'built from press reports' was right for Yang."
  opened:
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes): p. 5 section 4.1 and rule II read; p. 6 supplementary sources, three-article rule, 246 identified through Factiva and 47 identified through supplementary sources, start of section 4.2 read."
  status_change: "verified to draft; reviewer_agent cleared pending a new review"
recheck_r6z:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  scope: "Skeptic recheck of modeler_fix_r6z (section 2, crowd-accident bullet)."
  opened:
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes, 15 pages; characters counted per page, p. 7 at 1,977 read by eye as an image): rule II (p. 5); supplemental sources, same rules, up to three news articles per disaster as the data source, 246 through Factiva and 47 through the supplemental sources (p. 6); section 4.2 codes the news articles (p. 6); Fig. 3 (p. 7). Read with line breaks removed, then searched with spaces and hyphens removed."
    - "Notes feliciani-2023-crowd-accident-trends, hsieh-2009-human-stampedes-epidemiology and yang-2024-crowd-disaster-database, all signed verified today (review_r6sign4)."
  checked:
    - "'All three are built from news or press reports': Hsieh abstract (news reports, LexisNexis then news agencies), Feliciani title and abstract (press and media reports), Yang rule II (p. 5) and coded news articles (p. 6). 246 through Factiva and 47 through Wikipedia and a crowd-safety website (p. 6); 246 + 47 = 293. Well-known news publisher (rule II, p. 5); up to three news articles per incident as data source (p. 6); coded (section 4.2, p. 6)."
    - "The earlier recheck_r6 lines that passed 'mostly news' are superseded history; this block replaces them."
    - "All 32 body wikilinks resolve to status verified files after today's signing. Wording agrees with the other six r6z files. 7-word check of the body and the r6z block against the Yang full text and the three abstracts: no shared run."
  fixes: []
modeler_fix_p8:
  - date: 2026-12-26
    agent: modeler
    item: "R5, work/cross-triage-rest.md, methods/forecasting.md, row at line 72 (class reword)"
    location: "section 1, bullet 'A warning', sentence on the Grossmann tournaments"
    change: "Sentence rewritten in own words from the Thesis and Key findings of the grossmann-2023-societal-change-forecasts note. Meaning, the 'on average' hedge, both comparison groups and the link unchanged."
    status_change: "verified to draft; reviewer_agent cleared pending a skeptic recheck"
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (section 1, 'A warning', Grossmann tournaments). Compared with the Thesis and Key findings of the grossmann-2023-societal-change-forecasts note and with the abstract re-fetched at Europe PMC (search DOI 10.1038/s41562-022-01517-1, 200; OpenAlex serves no abstract, is_retracted false): on average the scientists' teams did not beat simple statistical models or the pooled forecasts of a general-public sample. The 'on average' hedge, both comparison groups and the link are kept; no number in the sentence. Grade labels: validate.py reports no mislabelled link. wording_check --offline --cross --paths: 0 prose hits. The cited note is verified: true; its status is still draft (signature owed from the g-k batch).", verdict: pass}
r6_p8: {date: 2026-12-27, changed: "section 1: the two outside randomized training tests added (katsagounos-2021, benjamin-2023), the disputed 2026 code rerun added to the Grossmann bullet, a bullet on the correlates of accuracy, and the line on sections 2 to 4 brought to the card (no source isolates the advice; tournament training is the nearest test); section 2: stadium list added, the campaign bullet now gives the 323-campaign list, the 134-campaign count, the Anisin recount and the claim ruling that the ratio is no base rate, cautions raised from two to four (uneven recording of failures from the Dworschak note; floor and missing denominator of accident lists); section 3: absence line scoped with its search and one outside study named without weight; section 5: scale caution; section 7: Mercier large-room result, Frey group-size limits, Stein follow-up, the two opposite randomized contrasts on blind first forecasts with a link to the hypothesis file, hedge on the Mellers bullet, extremizing paragraph rewritten to the two same-team records now held or found (grade word kept, proposed test made runnable); section 8: Lorenz line now says no direct replication located and the accuracy reading disputed; section 9: commands, the score split and the state of the log; frontmatter: a run of words shared with the Grossmann abstract removed from the skeptic_recheck_p8 record", second_pass: "after the skeptic's fail of 2026-12-27, three places: section 2, uneven-recording caution, now carries the one outside count of real missing campaigns (13 South American, 11 nonviolent, 3 of the 11 successful; lehoucq-2016 linked, held second-hand through the Dworschak note, p. 7, essay not read) and the answer of the book's first author (letter not held); section 7, extremizing, first bullet, now says the report prints no number and no test and gives the four bar heights the mellers-2014 note holds from the report's Figure 3; section 1, closing paragraph, now names the three pieces of advice the card says no source isolates and says the card does not cover decomposition"}
skeptic_r6_p8: {date: 2026-12-27, checked: "Second check after the fail of the same day. git diff e38ced7 read whole (38 insertions, 18 deletions, then the second pass) and the body re-read from top to bottom. C1 cured: the uneven-recording caution now carries the one count of real missing campaigns (13 in South America, 11 nonviolent, 3 of the 11 successful) and the 2016 answer of the book's first author, marked second-hand; compared with the dworschak-2023 and lehoucq-2016 notes, the claim file, and the accepted manuscript fetched again from White Rose (eprint 196441, 200, 471,933 bytes, 35 PDF pages; the passage sits on PDF page 8, numbered 7; stress test on the next page; appendix A.3 on the three source works). C2 cured: the 2012 first-year report fetched again (cdn.aaai.org, 200, 454,593 bytes, 6 pages); pp. 39 and 42 carry no error figure and no test for the transformation; Figure 3 (p. 41) rendered and read by eye: plain means about 0.32 blind and 0.29 with the spread in sight, transformed about 0.24 and 0.26, blind group ahead under one of five rules. The owner's change of one word (the report's Figure 3) is right. C3 cured: card forecasting-and-calibration, Mechanism step 5, names the three pieces of advice; grep of the card for decompos: no hit. Every other changed sentence against its note as it stands today: katsagounos-2021, benjamin-2023 (section 5.5 and the 0 to 2 scale), martinovici-2026, hauenstein-2024, edelmann-2026, feliciani-2023, hsieh-2009, anisin-2020, chenoweth-2020, mercier-2022, frey-2021 (Tables 1 and 2), stein-2023, da-2020, lorenz-2011, farrell-2011, mellers-2014, the blind-first hypothesis file and the claims on training, exchange and nonviolent campaigns. Both outside abstracts opened again at OpenAlex (10.1287/deca.2014.0293 and 10.1038/s41467-026-76365-y, 200, not retracted): four of five authors shared with the 2012 report; 1,140 deliberations and N = 240 as printed. Audit findings F1 to F4 of redteam-r1-M1 unit 3 and the three leads of r6-o3-leads: cured; the auditor's wording 'the one outside test' rightly declined, since benjamin-2023 is a second. Grade words: the 12 grade labels in the body equal today's grades of the 14 linked cards and claims (validator and by eye); all 44 linked files are status verified. Absence lines tried by grep over library, map, ledger/claims, cases and frontier: decomposition, extremizing, no rate for all 323, no direct replication of Lorenz, no outside test of extremizing; all hold as scoped. carryback --unit forecasting --min-score 3: 11 candidates read; lehoucq-2016 now carried; the 2026 preprint, the team's reply, the Onken reply and the book contradict no sentence here. Section 9 against score_forecasts.py --help, MIN_FOR_MURPHY = 10, ten bins and --check (12 logged, 12 open, 0 resolved; first resolve date 2027-06-30; 12 distinct statements). wording_check --offline --cross: 0 prose hits. One wording fix in place: section 7, extremizing, first bullet, now attributes the ranking of the adjustments to the report and adds 'overall' with pages 39 and 42, because the report's p. 39 says overall and in its Figure 3 the transformation alone is not the lowest single adjustment for the group that saw the spread. Advisories, not defects: the grade word hypothesis for extremizing stands only while no note is held; a link to the Onken reply after 'disputed' would name the dispute.", verdict: minor}
r6t_p8: {date: 2026-12-28, changed: "section 2: the held accident lists counted as five with the 137-incident compilation named, and the bullet now says the lists give no rate per gathering; section 7: the randomized consensus display of the Simoiu experiment and its chance-of-event reading from the preprint reanalysis added to the blind-first bullet (paper and preprint opened 2026-12-28), and the exception in Figure 3 of the 2012 report added to the extremizing bullet (figure viewed 2026-12-28); section 9: a void rule stated, with what the scoring tool does to a void row (tested on a scratch copy of the log); extremizing keeps the word hypothesis, since no note for the 2014 paper is held; no grade label changed"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read (sections 2, 7 and 9). Section 2: the vanumu-2020 note gives 137 incidents, 1883 to 2017, from reports, journal papers and web searches; the feliciani-2023 note says only gatherings that ended in an accident are in the data; the count of five lists equals methods/fieldwork.md section 6. Section 7, blind-first: Simoiu and colleagues 2019 PDF opened (ojs.aaai.org, 200): four conditions assigned at random, Table 3 gives consensus below control in all four cells (63 against 66, 57 against 60, 81 against 86, 80 against 87); three of the four gaps are significant and the open-ended domain-level one is not (p. 178). Kontalexi and colleagues 2026 opened at arxiv.org/html/2612.17048v1 (200): reanalysis of the control and consensus arms, 399 tasks, Oscar, business and political prediction domains with the lowest copying shares; the three positive gaps are readings from a figure, and the guide prints the direction only. Section 7, extremizing: Ungar and colleagues 2012 PDF opened (cdn.aaai.org, 200) and Figure 3, p. 41, rendered and viewed: for the group that saw the spread the decay bar is about 0.24 and the transformation bar about 0.26; for the blind group the transformation bar is about 0.24. Section 9: void rule compared with mind/05-forecasting-protocol.md and forecasts/reasoning-2026-12.md; tools/score_forecasts.py read (outcome must be empty, 0 or 1; overdue is every open row past its date) and --check run: 12 logged, 12 open, 0 resolved, 0 overdue. Leads: accident lists cured; blind-first advisory applied; void rule stated and equal to what the tool does; Mercier already carried; extremizing rightly kept as hypothesis, since ls library finds no note for the 2014 paper. No grade label changed. wording_check --offline --cross --paths: 0 prose hits. Advisory: the Simoiu sentence names two of the four arms; the other two displays did not differ from control (note, Key findings).", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "section 7, extremizing: the count of near records raised to three, with the pooling corrections of the 2019 Hybrid Forecasting Competition added from its open full text (arXiv version 1, pp. 7, 10 and 11); the absence line on outside tests limited to a controlled contrast; search repeated"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "commit diff read whole. Third extremizing record against arXiv 2412.10981v1 pp. 7, 10 and 11, opened today: single forecasts less extreme, pooled ones more extreme, slightly more extreme on net, the best slot pulled in at the start and pushed out lightly at the end, less extremizing as the mark of the best human rule, no with-and-without contrast printed: match. Crossref author lists of benjamin-2023 and mellers-2014: one shared name, Atanasov. Absence line now limited to a controlled test; hypothesis grade still fits, with its proposed test. Fixed in place: the rerun is explained where a bare term stood. wording_check --offline --cross: 0 prose hits", verdict: minor}
---
# Forecasting: probability forecasts for crowd events

An explanation of a crowd is tested when it is turned into a number, a date and a score. This guide gives the method and the evidence behind it. The step-by-step procedure is in [[05-forecasting-protocol]] and the playbook [[write-a-forecast]]. The mechanism card is [[forecasting-and-calibration]], graded contested.

## 1. What the evidence supports

Hold each part of the method at its grade.

- **Solid:** some people forecast geopolitical questions better than others, and the lead persists ([[forecasting-accuracy-differences-persist]]). The stability is moderate. In [[himmelstein-2021-forecasting-forecaster-accuracy]], accuracy on the first half of the questions correlated with accuracy on the second half at 0.29 to 0.41 in one season and 0.49 to 0.66 in the next.
- **Contested:** that short training causes the skill ([[forecasting-skill-is-real-and-trainable]]). [[chang-2016-forecasting-training]] reports a gain of 6 to 11% in Brier scores. [[hauenstein-2024-teams-training]] reanalysed the first 2 years of the same project and found the training and teaming effects shrank, vanished or reversed. Two randomized tests from outside the first project are held, and neither settles it.
  - In [[katsagounos-2021-superforecasting-reality-check]], one arm got about 20 minutes of extra training. Each arm produced 1 superforecaster. The gaps in the top 10% and top 25% bands were not significant. Only a test on the whole score distribution favoured the trained arm (Key findings, section 4.3).
  - In a 2019 tournament, forecasters given one session of about 30 minutes were more accurate afterwards than forecasters who read popular articles on forecasting, d = 0.56 ([[benjamin-2023-hybrid-forecasting]], Key findings, section 5.5). The passage gives no group sizes and no test statistic. One author also wrote for the first project.
- **A warning:** credentials do not guarantee accuracy. In [[grossmann-2023-societal-change-forecasts]], teams of social scientists did not, on average, forecast more accurately than simple statistical benchmarks or the pooled forecasts of lay people. A 2026 attempt to rerun that paper's public code did not succeed in about 20 hours; the authors answer that it runs when their instructions are followed. The dispute is about code and does not test the finding ([[martinovici-2026-forecasting-collaborative-reproduction]]).
- **What did go with accuracy:** narrow domain expertise and simple models (Grossmann), seniority (Mandel, below), and tested ability and practice (Chang, Himmelstein). Each link comes from at least one study and is correlational. None shows that adding the trait would improve a given forecaster.
- **A counter-example:** [[mandel-2014-strategic-intelligence-forecasts]] scored 1,514 forecasts from real intelligence reports. Discrimination and calibration were both very good.

Sections 2 to 4 are common advice. The card says no source in the library isolates the advice it lists: start from a base rate or a simple trend, adjust for the case, update in small steps. The card does not cover decomposition; section 3 gives its own search. The nearest test is the tournament training, which taught reference classes and the averaging of estimates ([[mellers-2014-forecasting-tournament]]), so the contested training results above are the closest evidence. The log can test the advice once forecasts resolve. None has yet (section 9).

## 2. Reference classes and base rates

A base rate is how often events of the same kind happened in the past. Start there, before the story of the case.

1. Ask what the event is a case of. Name one narrow class and one broad class.
2. Find a counted record for each class in a verified source.
3. If no count exists, write "base rate not verified" and widen the uncertainty. Never invent a rate.

The tournament training in [[mellers-2014-forecasting-tournament]] taught reference classes and averaging of estimates. Sources of counts in the library:

- Crowd accidents: [[feliciani-2023-crowd-accident-trends]], [[hsieh-2009-human-stampedes-epidemiology]] and [[yang-2024-crowd-disaster-database]]. All three are built from news or press reports. Yang found 246 of its 293 incidents through a search of the Factiva news archive and 47 through Wikipedia and a crowd-safety website. Every incident still had to have been reported by a well-known news publisher, and each was coded from up to three news articles. A fourth list holds 137 incidents from 1883 to 2017, compiled from reports, journal papers and web searches ([[vanumu-2020-human-stampedes-overview]]). A fifth covers stadiums only: 67 fatal crushes from 1979 to 2025, built from press reports, eyewitness accounts, video, and police, legal and forensic material ([[edelmann-2026-stadium-crushes]]). All five hold only gatherings that ended in an accident. They give counts of accidents and no rate per gathering; see the fourth caution below.
- Protest campaigns: the campaign list behind [[nonviolent-campaigns-succeed-more-often]], graded contested. It holds 323 campaigns from 1900 to 2006. No held note gives a success rate for all 323. One count from inside the list is held, for the 134 campaigns in the source book's two fullest models: 29 of 50 nonviolent campaigns succeeded and 23 of 84 violent ones ([[dworschak-2023-civil-resistance-streetlight]], Figure 1). A critic's recount of a recoded and extended list gives 48% success for nonviolent campaigns and 30% for fully violent ones ([[anisin-2020-debunking-nonviolent-myths]]); his coding is disputed and has not been repeated by others. The claim file rules that the success ratio it grades is a count for a named sample, never a base rate for campaigns in general. Start from a recorded count only with its sample named and the cautions below applied.

Four cautions about base rates.

- **They drift.** [[chenoweth-2020-future-nonviolent-resistance]] reports that the effectiveness of nonviolent campaigns had started to decline. It is an essay by the dataset's author, and its abstract gives no figures. A rate from the older sample needs adjusting.
- **A rule from one sample is not a law.** [[the-3-5-percent-rule]] is graded dead.
- **Failures are recorded unevenly.** A failed campaign is more likely to be on record when it was violent and bloody. A success is recorded whatever its method. So failed nonviolent campaigns are the cases most likely to be missing from the list, and a recorded success rate for nonviolent campaigns is more likely too high than too low ([[dworschak-2023-civil-resistance-streetlight]], pp. 6 to 8). The nonviolent list was drawn mainly from three qualitative works, and one of them studies transitions to democracy, so it selects on success (same note, appendix A.3). This is mostly an argument about the list. In his own tests the author adds missing failures by simulation and codes no overlooked campaign. He relays one outside count of real ones: an earlier review essay found 13 South American campaigns missing from the list, 11 of them nonviolent, and 3 of those 11 succeeded ([[lehoucq-2016-does-nonviolence-work]]; the count is held second-hand through the Dworschak note, p. 7, and the essay was not read). The book's first author answered that some cases were left out and that the essay's inclusion rules may have differed from the book's (same page; her letter is not held). The book's own stress test recast half of the violent campaigns as failed nonviolent ones, and violence still did not come out ahead; that test compares two variables with no covariates. In the same re-analysis the book's coefficients reproduce. The nonviolent lead cannot be told apart from zero in the fullest model, which holds participation and regime strength constant. Without the participation covariate it stays significant, and is open to confounding.
- **A list of accidents has a floor and no denominator.** The Feliciani list needs a death or at least ten injured. The stadium list holds fatal events only. Press-based counts also miss small, old and remote events (notes, Replication and critique). Such a list gives accidents per year or per setting. It does not count the gatherings that passed safely, so it cannot give the chance that one gathering goes wrong.

Simple benchmarks are base rates too. The Grossmann tournaments used historical means, random walks and linear regressions.

## 3. Decomposition

Split a hard question into parts that can each be checked.

- Write the event as a chain: the gathering happens, it passes a stated size, a named source reports it by the date.
- Give each link a probability. Multiply links that must all hold.
- Check the product against the base rate for the whole event.

The trap: each link looks likely, so the story feels strong, while the product is small. No source note in the library measures how much decomposition helps a forecast (searched 2026-12-27: grep of `library/`, `map/`, `ledger/claims/`, `cases/` and `frontier/` for decompos, Fermi and sub-question). One outside study has no note and carries no weight here. It reports three studies of 1,140 online chat-room deliberations. In the second (N = 240 as the abstract prints it), groups told to break an estimation problem into parts did better than groups told to combine their first guesses (Barrera-Lemarchand and colleagues 2026, Nature Communications, doi 10.1038/s41467-026-76365-y, abstract opened at OpenAlex on 2026-12-27). Those were group estimates of quantities, not dated forecasts.

## 4. Updating

- Update on evidence, not on the volume of commentary. Repeated reports of one fact are one report.
- Move in small steps for ordinary news. Move far only for evidence that would be unlikely if the current view were true.
- Time passing is evidence. For "X happens by date D", the number drifts down as D nears with no sign of X.
- An update is a new row in the log, never an edit.

Crowd events add a reason for humility. Before a cascade starts, its size is hard to predict. In [[martin-2016-limits-prediction]], even the strongest models explained under half of the variance in cascade size. Once a cascade is running, early growth is informative ([[cheng-2014-cascades-predicted]]). So update on early momentum. See [[social-influence-makes-hits-unpredictable]], graded contested, and [[informational-cascades]].

## 5. The Brier score

The score for one forecast:

`brier = (probability - outcome)^2`

`probability` is a decimal from 0 to 1. `outcome` is 1 if the statement came true and 0 if not. Lower is better. The origin is [[brier-1950-verification-probability-forecasts]]. Only the record of that paper was opened.

The record over N forecasts is the mean:

`mean brier = (1/N) * sum of (probability_i - outcome_i)^2`

**Worked example.** Three invented forecasts, for arithmetic only.

| forecast | probability | outcome | calculation | brier |
|---|---|---|---|---|
| A | 0.80 | 1 | (0.80 - 1)^2 | 0.04 |
| B | 0.30 | 0 | (0.30 - 0)^2 | 0.09 |
| C | 0.90 | 0 | (0.90 - 0)^2 | 0.81 |

Mean: (0.04 + 0.09 + 0.81) / 3 = 0.3133.

- Saying 0.5 every time scores 0.25. The mean of 0.3133 is worse than that.
- Forecast C, one confident miss, does almost all the damage. The penalty is squared.
- A mean score depends on how hard the questions were. Do not compare scores across different question sets.
- Check the scale of a published score. Some papers use a version that runs from 0 to 2 ([[benjamin-2023-hybrid-forecasting]], Method). The 0.25 line applies only to the 0 to 1 form used here.

## 6. Calibration versus resolution

A score is read for two properties. Both were measured in [[mandel-2014-strategic-intelligence-forecasts]].

- **Calibration.** Stated odds match observed frequencies. Of statements given 70%, about seven in ten come true.
- **Resolution.** The forecaster gives different numbers to events that happen and events that do not. It is also called discrimination.

They come apart. A forecaster who always states the base rate is well calibrated and has zero resolution.

Two failure patterns follow.

- **Hedging toward 50%** protects the score and removes information.
- **Overprecision.** Being too sure is the most persistent form of overconfidence ([[moore-2008-trouble-with-overconfidence]]).

Miscalibration can run the other way. The Mandel analysts were mostly underconfident, and statistical recalibration removed much of it.

## 7. Aggregation and extremizing

**Aggregation.** Pooling several forecasts cancels part of the personal error. See [[wisdom-of-crowds]], graded contested.

- Collect a private first number from each forecaster before any discussion. [[exchange-after-first-estimates-helps]] is graded contested for numeric questions with a true answer. Exchange of averaged peer estimates after a private first answer has strong support. Small-group discussion rests on one study. A second team tested talk in large rooms: the error of the group mean fell on one numeric question and not on the other, so it is not counted as support ([[mercier-2022-discussion-crowds-wiser]]).
- Shared errors do not cancel. If everyone read the same headline, the average inherits its bias.
- Visible earlier answers can lock in an error. In [[frey-2021-sequential-wisdom]], majorities were wrong more often when people chose in sequence with earlier choices visible. That held in the laboratory and in online groups of 15. In groups of 100 the gap was not significant, and it showed only on harder questions. A preregistered follow-up by the same two authors and a third cuts both ways: a visible tally raised the share of correct true-or-false ratings from 64.0% to 68.5% when the two political sides rated in turn, and lowered it when the side a false statement flattered rated first ([[stein-2023-realtime-user-ratings]]).
- Whether a blind first forecast gives a better pooled forecast is open: see [[hypothesis-blind-first-forecast-gain]]. That file lists the evidence. Two randomized contrasts on real forecasts point opposite ways. On a platform for company earnings forecasts, the blind consensus was the more accurate one in 62 of 103 releases; blind users could still see the Wall Street consensus ([[da-2020-harnessing-wisdom-crowds]]). In the first year of a geopolitical tournament, forecasters who saw the spread of others' forecasts did better than forecasters who worked blind. Their plain mean also scored better, a Brier score of about 0.29 against 0.32, read by eye from a figure with no test. Under one of the five pooling rules in that figure the blind group was ahead. That report is by the tournament's own team and has no source note, so it carries no weight (recorded in the [[mellers-2014-forecasting-tournament]] note, Key findings). It does not say whether people saw the spread before their first forecast. A third randomized display is held. It comes from an online experiment, not from a forecasting platform or a tournament. People on Mechanical Turk were assigned to see a running consensus of earlier answers, the median on numerical questions, or nothing. Over all the questions, the crowd that saw the consensus ranked below the blind crowd in all four comparisons, significantly in three ([[simoiu-2019-wisdom-at-scale]], Key findings). On the three sets of questions that asked for the chance of a future event it leaned the other way: the crowd with the median in sight scored a little above the blind one in all three. Those are point readings from one figure of a preprint reanalysis, with no test, and the score is a rank among answers, not a Brier score ([[kontalexi-2026-mean-vs-median]], Key findings; the same data, so one line of evidence). This guide keeps the private first number for a plain reason: the log scores each forecaster's own number, and a private number can be pooled either way later.
- Weighting helps when a track record exists. In [[himmelstein-2021-forecasting-forecaster-accuracy]], measured skill improved weighted crowd aggregates.
- In [[mellers-2014-forecasting-tournament]], training, teaming and tracking combined with statistical aggregation gave the best forecasts in both years. The abstract gives no effect sizes, and the reanalysis in section 1 disputes the training and teaming parts.

The broad claim [[crowd-wisdom-needs-independence]] is contested. Do not cite it as fact.

**Extremizing.** Extremizing means pushing a pooled probability away from 0.5 after averaging. The usual argument is that an average of forecasters who each hold part of the evidence is too cautious. No source note in the library has extremizing as its subject (searched 2026-12-27: grep of `library/`, `map/`, `ledger/claims/`, `cases/` and `frontier/` for extremiz, away from 0.5, transform and recalibrat; repeated 2026-12-30). Three records come near it. The first two are by the first tournament's own team, neither has a source note, and neither carries weight here. The third is from another tournament, and its source note is held.

- The [[mellers-2014-forecasting-tournament]] note records the team's first-year report (Ungar and colleagues 2012). Among the pooling adjustments it tried, the report says that pushing the pooled average away from 0.5 helped most overall and that weighting people by test scores added least (pp. 39 and 42). The report prints no number and no test for that result. The note's only figures are bar heights read by eye from the report's Figure 3: with the average pushed away from 0.5, about 0.26 for the group that saw the spread and 0.24 for the blind group, against plain means of about 0.29 and 0.32. Read the same way, the figure holds one exception to the overall ranking: for the group that saw the spread, discounting old forecasts alone scored lower, about 0.24, than the push alone.
- A 2014 paper, four of whose five authors also wrote that report, states that averages pushed toward 0 or 1 match outcomes better and gives two reasons (Baron and colleagues 2014, Decision Analysis, doi 10.1287/deca.2014.0293, abstract opened at OpenAlex on 2026-12-27). The abstract gives no numbers.
- In the 2019 Hybrid Forecasting Competition another team, which shares one author with the first project, corrected its human forecasts in two directions. It pulled single forecasts toward the middle, because people tended to be too sure, and pushed the pooled forecast out toward 0% or 100%, because averages tend to be too cautious. The net result was a pooled forecast slightly more extreme than one with no correction ([[benjamin-2023-hybrid-forecasting]]; arXiv version 1, section 3.5, p. 7, opened 2026-12-30). The push grew over the season in its best-scoring entry: the pooled forecast was pulled in at the start and pushed out lightly by the end. Looking back, the authors say that what marked out the best rule for pooling human forecasts was that it extremized less, above all early in the season (section 5.1, pp. 10-11). This is no test of the push. The authors reran the pooling rules on the resolved questions afterwards. That rerun scores the whole rule, which also weights forecasters unequally, and it prints no contrast of the same rule with and without the push.

A nearby held result concerns single forecasts, not pooled ones: recalibration removed much of the underconfidence of the Mandel analysts (section 6). No controlled test of an extremized mean against a plain mean by an outside team is held. Grade extremizing here as a hypothesis. Proposed test: when two or more forecasters log a private number for the same statement, score the plain mean and an extremized mean of those numbers on the same resolved questions and compare mean Brier scores. The log cannot run this test today. Each of its 12 rows is one forecast of a different statement (checked 2026-12-27). Until then, log the plain mean.

## 8. Why narrative confidence misleads

A good story raises confidence. It does not raise accuracy.

- **Agreement feels like evidence.** In [[lorenz-2011-social-influence-wisdom]], participants grew more confident after their estimates converged, with no gain in accuracy. One experiment, 144 people. No direct replication was located. Whether convergence harms accuracy is disputed: a published reply reads the same data as less spread, not less accuracy ([[farrell-2011-social-influence-letter]]), and later experiments found gains after exchange (section 7).
- **Shared cues give shared errors.** A vivid event or a headline figure moves everyone the same way; see [[heuristics-and-biases]], graded contested.
- **Famous crowd stories were wrong.** [[war-of-the-worlds-mass-panic]] is dead. The "mindless mob" of [[le-bon-group-mind]] is dead. A forecast built on either starts from a false base rate. See [[panic-myth]].

The defence is procedure. Fix the base rate first. Write the counter-case. State a number a stranger can score.

## 9. How forecasts are logged and scored here

The log is `forecasts/log.csv`. One row per forecast, with seven columns:

`id, date, statement, probability, resolve_by, outcome, brier`

- The statement is binary, dated and checkable from public records. The resolution source is named inside it.
- `outcome` and `brier` are empty at logging. They are filled on resolution.
- No row is edited after logging, except to fill those two fields.
- **Void forecasts.** A forecast is void when its named resolution source and the backup are both gone on the resolve date ([[05-forecasting-protocol]]). Leave `outcome` and `brier` empty. List the id as void, with the date and the reason, in the reasoning note for that batch. Never resolve by guess.

`tools/score_forecasts.py` reads the log, checks every row, fills the Brier score of each resolved row and rewrites `forecasts/calibration.md`. The report groups resolved forecasts into ten probability bins and compares the mean forecast in each bin with the observed frequency. Once 10 forecasts have resolved it also splits the mean score into reliability, resolution, uncertainty and a within-bin term. Reliability is the calibration of section 6. Uncertainty is set by the questions.

```
python3 tools/score_forecasts.py           # score the log and rewrite the report
python3 tools/score_forecasts.py --check   # validate only, write nothing
```

State of the log on 2026-12-27, from `--check`: 12 forecasts logged, 12 open, 0 resolved. The first resolve date is 2027-06-30. There is no score yet, so nothing in this guide has been tested on the log.

The tool has no void state. `outcome` accepts only empty, 0 or 1, and any other value stops the run with an error. A void row therefore stays out of the mean and out of the calibration table, which is the intended result. The report still counts it as open and, once its resolve date has passed, as overdue, and it tells the reader to resolve every overdue id. So read the two counts against the void list in the reasoning note: overdue minus void is what still needs resolving. No forecast has been voided so far (reasoning note read 2026-12-28).

Rules of use:

- One score means little. Judge the method on the whole log.
- Compare the mean with 0.25, the score of always saying 0.5.
- Market questions describe probabilities of events. They are never instructions to buy or sell.
