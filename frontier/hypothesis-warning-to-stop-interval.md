---
id: hypothesis-warning-to-stop-interval
type: note
title: "Hypothesis: the delay between first distress signal and stopping inflow predicts deaths better than crowd size"
status: draft
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Full check run. Every cited note, card and claim opened; grades match. Abstracts re-fetched at OpenAlex for liang-2024 and feliciani-2023, and the House committee page re-fetched (21:00, about twenty minutes, 21:38, about 22:10 confirmed). The Gerlach and court PDFs were not re-fetched here; their notes record a full re-read on 2026-12-13. Times 18:34, 22:11, 21:00 plus about 20 minutes, 21:38, about 22:10, 16:02 and 16:55 all trace to notes."
    - "Fixed in place: panic-myth card says managers who expect panic hold back warnings, not action. Reworded."
    - "Fixed in place: the feliciani-2023 finding is about risk per person, not total deaths. Clause added so it is not read as direct support."
    - "Fixed in place: two design gaps added to the test. Itaewon had no inflow stop at all, so a censoring rule is needed; and a sample chosen on the outcome supports a model of any death, not of the death count, with 40 events giving low power."
    - "Direct-test search, OpenAlex, 2026-12-13: crowd crush response time and fatalities, crowd disaster timeline and time to stop, crowd disaster delay and intervention. No study relating the warning-to-stop delay to deaths across events was found. Nearest: a 2026 analysis of 67 fatal stadium crushes (doi 10.1038/s41598-026-78422-4, abstract read; no note) that codes inflow control and exit blockage but not delay. Search list added to the file."
    - "Falsifiable: no association, or one that vanishes with attendance and confinement controlled, refutes it. Rivals (shared cause in severity, selection of inquiries, reverse timing) are stated fairly. No trading advice, no manipulation recipe, no close wording."
redteam:
  date: 2026-12-13
  verdict: fail
  auditor: skeptic
  defects:
    - "Bar (a): no 'What is already tested' section with located citations. The Searched section covers OpenAlex only, with no Crossref or arXiv search. Three library notes that bear on it go unmentioned. kim-2026-itaewon-early-warning-index finds that warning signals lose value inside the corridor at incident loading, which bears on when a 'first distress signal' can still help. chowhan-2026-stampede-prevention-review is the nearest review of interventions; its outcomes are crowd flow, not deaths. yang-2024 is cited only as a sampling frame. The untested status stands: the skeptic found no study relating delay to deaths across events. The 2026 stadium analysis (Edelmann, doi 10.1038/s41598-026-78422-4, abstract re-read at OpenAlex) adds that coded inflow-control failures were not more severe, normalised by crowd, than exit blockage. The file should report that as a nearest find."
    - "Bar (c): Confirms ('delay predicts deaths after controlling for attendance, and attendance adds little') has no preregistered thresholds, no one-sided tests and no numbering; 'adds little' is undefined. Refutes ('no association, or one that vanishes once confinement or attendance is controlled') is not its complement. If delay and attendance both predict, or delay predicts but less strongly than attendance, the result is neither. The Hypothesis claims a comparison ('more strongly than attendance') that no rule tests."
    - "Bar (c) and (b): the Hypothesis says delay predicts 'deaths'. The design's main model is any death in a sample chosen on the outcome, and death counts are modelled only within the 20 fatal events. The Hypothesis and the decision rule must name the same outcome."
    - "Bar (d): no precondition under which the test counts as not run. Coder disagreement appears only under 'What would count against it'. It should be a precondition, for example a preregistered agreement threshold on the first-signal time, a minimum number of events with both times logged, and a cap on the share censored."
    - "Bar (e): power is called 'low' but not computed. Skeptic computation, normal approximation, two-sided alpha 0.05, 20 against 20 events: power 0.35 for a standardised difference of 0.5 in log delay, 0.72 for 0.8, 0.89 for 1.0. A test that delay beats attendance needs more than a main-effect test. The file must state the detectable effect with labelled assumptions, or narrow the claim."
  reasons:
    - "Theorist: add a What is already tested section with located citations, including kim-2026, chowhan-2026 and the Edelmann 2026 stadium analysis as a nearest find. Add Crossref and arXiv searches."
    - "Theorist: align the Hypothesis outcome with the analysed outcome. Rewrite Confirms as numbered, preregistered, one-sided conditions, including one that tests delay against attendance directly, for example a difference in standardised coefficients or in AUC with a set margin. Refutes is every other result. Add a not-run precondition on coding reliability and data completeness, and a power statement with labelled assumptions."
    - "Librarian (non-blocking): a source note for Edelmann 2026 (doi 10.1038/s41598-026-78422-4) would let the theorist cite it."
  notes:
    - "Phase 5 reopen sweep 2026-12-13, from scratch; the first-pass review block was not trusted. Opened every cited note, card and claim: liang-2024, su-2024, house-oversight-2021, texas-task-force-2022, gerlach-2021, landgericht-duisburg-2020, feliciani-2023, yang-2024, crowd-safety-engineering, crowd-crush, panic-myth, crowd-crushes-come-from-density-not-panic, frontier-crowd-safety-and-dynamics. Times match the notes: 18:34 to 22:11; 21:00 plus about twenty minutes; 21:38; about 22:10; 16:02 to 16:55. The court's 'could still have prevented or softened' and the task force's show-stop triggers match. Feliciani is correctly limited to risk per person. Card statements and grade labels match: three cards contested, the claim contested."
    - "Searches 2026-12-13, skeptic, from 2023. OpenAlex: 'crowd crush response time fatalities intervention delay'; 'crowd disaster time to stop inflow deaths'; 'mass gathering incident emergency response delay casualties crowd crush comparative'; 'crowd crush case comparison timeline official inquiry'; 'near miss crowd crush events comparison'; 'stadium crush fatalities inflow control exit blockage'. Crossref: 'crowd crush delay response deaths across incidents'; 'crowd disaster intervention timing fatalities case-control'. arXiv API: abs:crowd AND abs:crush AND abs:fatalities; abs:'crowd disaster' AND abs:response; abs:stampede AND abs:delay. Abstracts opened at OpenAlex: Edelmann 2026 (above); Chowhan 2026 (has a note; 13 studies, crowd-flow outcomes). Seen by title only: a 2025 SSRN paper on weather and crowd crushes (doi 10.2139/ssrn.5096194) and a 2025 AcciMap of Itaewon (doi 10.1016/j.ssci.2024.106741). No study relating the first-signal-to-stop delay to deaths across events was found."
    - "No fixes in place: every defect needs a design decision. Close wording: no 6-word run shared with the liang-2024, feliciani-2023, yang-2024 or Edelmann abstracts. No trading advice, no manipulation recipe."
---

Part of [[frontier-crowd-safety-and-dynamics]].

## Hypothesis

Across crowd incidents with an official timeline, the number of minutes between the first logged distress signal and the moment inflow or the show was stopped predicts deaths more strongly than attendance does.

## Why it is plausible

- Seoul 2022: calls reporting crushing risk ran from 18:34 to 22:11 ([[liang-2024-seoul-crowd-crush]]). A commentary says they went unheeded for hours ([[su-2024-itaewon-preventable]]).
- Houston 2021: medical staff answered injury reports about twenty minutes after 21:00, a mass casualty response was under way by 21:38, and the show ended at about 22:10 ([[house-oversight-2021-astroworld-letter]]). The state task force asks for agreed show-stop triggers ([[texas-task-force-2022-concert-safety]]).
- Duisburg 2010: an entry stayed open from 16:02 to 16:55 despite an ordered closure. The court said coordinated closures on the day could still have prevented or softened the disaster ([[gerlach-2021-loveparade-ursachen]], [[landgericht-duisburg-2020-loveparade-einstellung]]).
- Larger crowds did not carry higher risk per person in a 120-year database ([[feliciani-2023-crowd-accident-trends]]). That is risk per person, not total deaths, so it only hints that size is a weak predictor.
- Card logic: [[crowd-safety-engineering]] (contested) names the power to close a gate upstream as a condition. [[crowd-crush]] (contested) needs inflow that nobody stops. [[panic-myth]] (contested) adds that managers who expect panic hold back warnings and favour control over information.

## What would count against it

- Events with long delays and no deaths are as common as events with long delays and many deaths.
- Attendance or peak density predicts deaths as well as or better than the delay.
- The delay cannot be coded reliably: two coders disagree on the first distress signal in most events.

## Proposed test

- **Design:** preregistered case-control study with blind double coding.
- **Sample:** 40 incidents since 2000 that have an official report, court record or emergency log. Twenty with deaths, twenty near misses where the event was halted or injuries occurred without deaths. Start from the event lists in [[yang-2024-crowd-disaster-database]].
- **Measures:** time of first logged distress signal (emergency call, medic dispatch, steward radio report); time of inflow stop or show-stop; attendance; site type; deaths and injuries.
- **Coding rule:** where inflow was never stopped, as in Itaewon, the delay is censored at the last logged death or at clearance. The rule is fixed before coding.
- **Analysis:** with cases chosen on the outcome, the main model is logistic regression of any death on delay and attendance, with venue confinement as a control. Death counts are modelled only within the 20 fatal events. Forty events give low power; the preregistration must state the smallest effect a null can rule out.
- **Confirms:** delay predicts deaths after controlling for attendance, and attendance adds little.
- **Refutes:** no association, or an association that vanishes once confinement or attendance is controlled.
- **Feasibility:** archival. Near-miss records are the scarce input. One year is enough for 40 events.

## Searched for a direct test

OpenAlex, 2026-12-13: crowd crush response time and fatalities; crowd disaster timeline and time to stop the event; crowd crush delay and intervention. No study relating the delay from first distress signal to inflow stop with deaths across events was found. The nearest is a 2026 analysis of 67 fatal stadium crushes that codes inflow control and exit blockage, not delay (doi 10.1038/s41598-026-78422-4, abstract read on OpenAlex; no source note).

## Rival explanations

- **Independent people responding to the same signal.** A severe crush both generates early calls and kills many. Delay and deaths then share a cause, the severity of the compression, and stopping sooner would not have helped.
- **Selection, not influence.** Only disasters get inquiries that reconstruct timelines. Well-run events with fast stops leave no record, and near misses with long delays go unreported.
- **Reverse timing.** By the first call the lethal compression has already formed, so later action cannot change the toll.

## Current grade

`hypothesis`. No ledger claim grades it. The parent claim [[crowd-crushes-come-from-density-not-panic]] is `contested`.
