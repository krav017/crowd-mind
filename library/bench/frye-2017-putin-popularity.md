---
id: frye-2017-putin-popularity
type: source-note
title: "Is Putin's popularity real?"
authors: ["Frye, Timothy", "Gehlbach, Scott", "Marquardt, Kyle L.", "Reuter, Ora John"]
year: 2017
venue: "Post-Soviet Affairs"
doi_or_url: 10.1080/1060586x.2016.1144334
verified: true
verified_via: https://api.openalex.org/works/doi:10.1080/1060586x.2016.1144334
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
    - "added wartime list experiments (Chapkovski and Schaub 2022; DeSisto et al. 2026)"
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the DeSisto 2026 sentence reworded in own words from its OpenAlex abstract (re-opened today); no fact changed; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "OpenAlex abstracts opened for this paper, Frye 2023, Chapkovski and Schaub 2022 (3,000; 71%; 61%) and DeSisto 2026. The reworded DeSisto sentence keeps its three points (weak preferences, higher bar in the list format, little outright lying) and the copied run is gone. Deps line matches a grep.", verdict: pass}
---
## Thesis
High approval ratings for an authoritarian leader might be faked by fearful respondents. The authors test this for Vladimir Putin and conclude the ratings mostly reflect real attitudes.

## Method
A series of list experiments run in Russia in early 2015. In a list experiment respondents report only how many items on a list they agree with, so no one reveals a view on the sensitive item. Comparing lists with and without the item gives an estimate of true support. The authors added checks for floor effects and placebo lists to detect design artefacts. Sample sizes were not in the abstract opened. Crossref gives online publication in March 2016 and print in January 2017, volume 33, issue 1.

## Key findings
- Estimated support for Putin was about 80%.
- That is within 10 percentage points of the figure from direct questions.
- Little evidence that floor effects inflated the estimates.
- Placebo experiments pointed to a small downward bias from the list design itself.
- No retraction listed by OpenAlex.

## Replication and critique
The same team repeated the design for late 2020 to mid-2022 (Frye et al. 2023, DOI 10.1080/1060586x.2023.2187195, abstract read on OpenAlex). A naive reading of the new lists put Putin 10 to 20 points below the polls. Placebo tests showed the list method deflates estimates, and the authors judged him roughly as popular as polls suggest, while saying they cannot be definitive. So the method itself is uncertain. List experiments cannot detect people who have internalised the official view, and they cover one country. [[blair-2020-sensitivity-bias]] gives the cross-study picture. [[jiang-2016-lying-or-believing]] is the main contrary case.

Later wartime work is mixed. Chapkovski and Schaub (2022, Research & Politics, DOI 10.1177/20531680221108328, abstract read on OpenAlex, no note yet) surveyed 3,000 Russians online: 71% backed the war when asked directly and 61% in a list experiment. DeSisto, Pop-Eleches and Tucker (2026, British Journal of Political Science, DOI 10.1017/s0007123426101768, abstract read on OpenAlex, no note yet) argue that such gaps partly reflect weak preferences and the list format, which can set a higher bar for stating support, and that few Russian respondents lie outright.

## What it changes in the map
It is opposing evidence for the first half of the cascade claim. Measured hidden opposition in a major autocracy is small, around 10 points or less.

## Cards that depend on it
As of 2026-12-26 these files cite the note: card [[preference-falsification]]; claim [[preference-falsification-and-sudden-cascades]].
