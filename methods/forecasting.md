---
id: forecasting
type: note
title: "Forecasting: probability forecasts for crowd events"
status: verified
author_agent: modeler
reviewer_agent: skeptic
last_checked: 2026-12-26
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
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (section 1, 'A warning', Grossmann tournaments). Compared with the Thesis and Key findings of the grossmann-2023-societal-change-forecasts note and with the abstract re-fetched at Europe PMC (search DOI 10.1038/s41562-022-01517-1, 200; OpenAlex serves no abstract, is_retracted false): social scientists' forecasts were on average no more accurate than simple statistical models or the aggregate forecasts of a general-public sample. The 'on average' hedge, both comparison groups and the link are kept; no number in the sentence. Grade labels: validate.py reports no mislabelled link. wording_check --offline --cross --paths: 0 prose hits. The cited note is verified: true; its status is still draft (signature owed from the g-k batch).", verdict: pass}
---
# Forecasting: probability forecasts for crowd events

An explanation of a crowd is tested when it is turned into a number, a date and a score. This guide gives the method and the evidence behind it. The step-by-step procedure is in [[05-forecasting-protocol]] and the playbook [[write-a-forecast]]. The mechanism card is [[forecasting-and-calibration]], graded contested.

## 1. What the evidence supports

Hold each part of the method at its grade.

- **Solid:** some people forecast geopolitical questions better than others, and the lead persists ([[forecasting-accuracy-differences-persist]]). The stability is moderate. In [[himmelstein-2021-forecasting-forecaster-accuracy]], accuracy on the first half of the questions correlated with accuracy on the second half at 0.29 to 0.41 in one season and 0.49 to 0.66 in the next.
- **Contested:** that short training causes the skill ([[forecasting-skill-is-real-and-trainable]]). [[chang-2016-forecasting-training]] reports a gain of 6 to 11% in Brier scores. [[hauenstein-2024-teams-training]] reanalysed the same project and found the training and teaming effects shrank, vanished or reversed.
- **A warning:** credentials do not guarantee accuracy. In [[grossmann-2023-societal-change-forecasts]], teams of social scientists did not, on average, forecast more accurately than simple statistical benchmarks or the pooled forecasts of lay people.
- **A counter-example:** [[mandel-2014-strategic-intelligence-forecasts]] scored 1,514 forecasts from real intelligence reports. Discrimination and calibration were both very good.

Sections 2 to 4 are common advice. The card states that no source in the library tests it directly. Let the log test it.

## 2. Reference classes and base rates

A base rate is how often events of the same kind happened in the past. Start there, before the story of the case.

1. Ask what the event is a case of. Name one narrow class and one broad class.
2. Find a counted record for each class in a verified source.
3. If no count exists, write "base rate not verified" and widen the uncertainty. Never invent a rate.

The tournament training in [[mellers-2014-forecasting-tournament]] taught reference classes and averaging of estimates. Sources of counts in the library:

- Crowd accidents: [[feliciani-2023-crowd-accident-trends]], [[hsieh-2009-human-stampedes-epidemiology]] and [[yang-2024-crowd-disaster-database]]. All three are built from news or press reports. Yang found 246 of its 293 incidents through a search of the Factiva news archive and 47 through Wikipedia and a crowd-safety website. Every incident still had to have been reported by a well-known news publisher, and each was coded from up to three news articles.
- Protest campaigns: the data behind [[nonviolent-campaigns-succeed-more-often]], graded contested.

Two cautions about base rates.

- **They drift.** [[chenoweth-2020-future-nonviolent-resistance]] reports that the effectiveness of nonviolent campaigns had started to decline. A rate from the older sample needs adjusting.
- **A rule from one sample is not a law.** [[the-3-5-percent-rule]] is graded dead.

Simple benchmarks are base rates too. The Grossmann tournaments used historical means, random walks and linear regressions.

## 3. Decomposition

Split a hard question into parts that can each be checked.

- Write the event as a chain: the gathering happens, it passes a stated size, a named source reports it by the date.
- Give each link a probability. Multiply links that must all hold.
- Check the product against the base rate for the whole event.

The trap: each link looks likely, so the story feels strong, while the product is small. No source in the library measures how much decomposition helps.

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

- Collect a private first number from each forecaster before any discussion. [[exchange-after-first-estimates-helps]] is graded contested for numeric questions with a true answer. Exchange of averaged peer estimates after a private first answer has strong support. Small-group discussion rests on one study.
- Shared errors do not cancel. If everyone read the same headline, the average inherits its bias.
- Visible earlier answers can lock in an error. In [[frey-2021-sequential-wisdom]], majorities were wrong more often when people chose in sequence with earlier choices visible.
- Weighting helps when a track record exists. In [[himmelstein-2021-forecasting-forecaster-accuracy]], measured skill improved weighted crowd aggregates.
- In [[mellers-2014-forecasting-tournament]], training, teaming and tracking combined with statistical aggregation gave the best forecasts in both years.

The broad claim [[crowd-wisdom-needs-independence]] is contested. Do not cite it as fact.

**Extremizing.** Extremizing means pushing a pooled probability away from 0.5 after averaging. The usual argument is that an average of forecasters who each hold part of the evidence is too cautious. No verified source note in the library describes or tests extremizing. The tournament notes mention statistical aggregation and give no detail. Grade it here as a hypothesis. Proposed test: score the plain mean and an extremized mean on the same resolved questions in this log and compare mean Brier scores. Until then, log the plain mean.

## 8. Why narrative confidence misleads

A good story raises confidence. It does not raise accuracy.

- **Agreement feels like evidence.** In [[lorenz-2011-social-influence-wisdom]], participants grew more confident after their estimates converged, with no gain in accuracy. One experiment, 144 people, no replication.
- **Shared cues give shared errors.** A vivid event or a headline figure moves everyone the same way; see [[heuristics-and-biases]], graded contested.
- **Famous crowd stories were wrong.** [[war-of-the-worlds-mass-panic]] is dead. The "mindless mob" of [[le-bon-group-mind]] is dead. A forecast built on either starts from a false base rate. See [[panic-myth]].

The defence is procedure. Fix the base rate first. Write the counter-case. State a number a stranger can score.

## 9. How forecasts are logged and scored here

The log is `forecasts/log.csv`. One row per forecast, with seven columns:

`id, date, statement, probability, resolve_by, outcome, brier`

- The statement is binary, dated and checkable from public records. The resolution source is named inside it.
- `outcome` and `brier` are empty at logging. They are filled on resolution.
- No row is edited after logging, except to fill those two fields.

`tools/score_forecasts.py` reads the log, checks every row, fills the Brier score of each resolved row and rewrites `forecasts/calibration.md`. The report groups resolved forecasts into ten probability bins and compares the mean forecast in each bin with the observed frequency.

Rules of use:

- One score means little. Judge the method on the whole log.
- Compare the mean with 0.25, the score of always saying 0.5.
- Market questions describe probabilities of events. They are never instructions to buy or sell.
