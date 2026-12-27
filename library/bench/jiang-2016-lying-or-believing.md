---
id: jiang-2016-lying-or-believing
type: source-note
title: "Lying or Believing? Measuring Preference Falsification From a Political Purge in China"
authors: ["Jiang, Junyan", "Yang, Dali L."]
year: 2016
venue: "Comparative Political Studies, 49(5), 600-634"
doi_or_url: 10.1177/0010414015626450
verified: true
verified_via: https://api.openalex.org/works/doi:10.1177/0010414015626450
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added Robinson and Tannenberg 2019 list experiments in China"
redteam_fix_r1: {date: 2026-12-26, changed: "Method: the description of the two measures cut back to what the abstract states (re-opened today); venue carries volume and pages from the OpenAlex record; deps line lists citing files"}
redteam_refix_r1: {date: 2026-12-27, changed: "Replication and critique: the assumption is tied to the measure of actual support, not to indirect items; the abstract gives no size for either change; Carter, Carter and Schick 2024 (list experiments in China) added from its opened abstract; the summary line no longer says falsification is episodic"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Full diff against ebc3b01, note read whole. OpenAlex abstracts opened today for this paper, for Robinson and Tannenberg 2019 (24.5 to 26.5 points) and for Carter, Carter and Schick 2024 (above 90% direct, 50 to 70% in list experiments). One fix in place: a threat became a sudden, visible threat, because Carter and colleagues do read their gap as fear of repression.", verdict: minor}
---
## Thesis
Preference falsification is widely assumed in studies of authoritarian rule but rarely measured. The authors use a natural experiment to show people raising their stated support for the regime while their real support falls.

## Method
A nationwide Chinese survey was in the field in 2006 when a major political purge occurred in Shanghai. The authors compare Shanghai respondents interviewed before and after the purge. They build two composite measures, one of expressed political support and one of actual support. The abstract does not say which survey items go into each. They track both and run robustness checks against other explanations. The sample size was not in the abstract opened.

## Key findings
- After the purge, expressed support among Shanghai respondents rose sharply.
- Over the same period the measure of actual support fell; the abstract describes the fall as equally marked and puts no size on either change.
- The authors read the divergence as preference falsification.
- Falsification was strongest among people with access to alternative information who were also exposed to political sanctions.
- No effect sizes were read on the opened page.

## Replication and critique
OpenAlex lists no retraction. The authors call it the first quantitative study of its kind in a non-democracy. It rests on one event in one city, and on the assumption that the measure of actual support captures true attitudes. Broader evidence points the other way on prevalence. [[shen-2021-self-censorship]] finds that citizens of many authoritarian states do not avoid regime questions more than citizens of democracies. The list-experiment meta-analysis [[blair-2020-sensitivity-bias]] finds sensitivity bias is usually under 10 percentage points. [[frye-2017-putin-popularity]] finds little hidden opposition in Russia. Together they suggest that the size of falsification varies a great deal by country and setting. This paper shows it growing after a visible threat. The two China studies below report large gaps without naming any such shock, so a sudden, visible threat is not the only condition.

Two list-experiment studies in China agree with this paper on direction. Robinson and Tannenberg (2019, Research & Politics, DOI 10.1177/2053168019856449, abstract read on OpenAlex, no note yet) ran four list experiments in a web survey in China and estimate self-censorship of regime support at 24.5 to 26.5 percentage points. That is a different team and a different method, but a web sample. Carter, Carter and Schick (2024, The China Quarterly 259, 804-813, DOI 10.1017/s0305741023001819, abstract read on OpenAlex on 2026-12-27, no note yet) got approval of the party above 90% with direct questions and between 50% and 70% with list experiments. They read the gap as fear of repression, and they treat the lower figure as a ceiling. Neither study measured a change over time.

## What it changes in the map
It is the best direct evidence for the first half of the claim: public support can rise while private support falls. It does not observe a cascade.

## Cards that depend on it
As of 2026-12-26 these files cite the note: card [[preference-falsification]]; claim [[preference-falsification-and-sudden-cascades]].
