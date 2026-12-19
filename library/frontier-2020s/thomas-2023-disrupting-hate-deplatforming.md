---
id: thomas-2023-disrupting-hate-deplatforming
type: source-note
title: "Disrupting hate: The effect of deplatforming hate organizations on their online audience"
authors: ["Thomas, Daniel Robert", "Wahedi, Laila A."]
year: 2023
venue: "Proceedings of the National Academy of Sciences, 120(24), e2214080120"
doi_or_url: 10.1073/pnas.2214080120
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2214080120
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: minor
  date: 2026-12-19
  reviewer: skeptic
  scope: "First skeptic check of this note, from scratch."
  checks:
    - "Sources opened 2026-12-19: Crossref (verified_via: two authors, PNAS 120(24), e2214080120, 5 June 2023, CC BY 4.0, no update-to, updated-by or relation); OpenAlex W4379468430 (is_retracted false, PMC10268571); full text at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10268571/fullTextXML, read whole, footnotes included."
    - "Every Method and Key findings statement traced to the full text: six disruptions on four organizations, several hundred core members each, organizations unnamed (footnote); audience rule (more than four distinct items, or direct engagement, in the month before); 10% sample, 26,359 users, 44 days; counterfactual estimators, clustering by disruption, 500 bootstraps; six never-treated control groups, cosine similarity 0.8 to 0.9, 73 days; three subgroups by views; classifier threshold at roughly 0.4 precision after a check of about 50 posts (footnote); nearly half an item less per day against a mean of 4.9; result holds without the removed users' own content; production, ratio and network results; short-term backlash in the top quartile; reversal in the 73-day data with one exception."
    - "Limits traced: both authors Meta employees with Meta stock (competing-interest statement); only cluster-day aggregates shared (data availability); placebo test fails with one kind of p-value and passes the equivalence test (footnote); timing set by investigations, not randomised; Facebook only."
    - "Critique search: titles of all 47 OpenAlex citing works (cites:W4379468430) screened for comment, reply, correction, replication and critique; none found. Crossref shows no update."
    - "evidence_type primary-study is right: one observational difference-in-differences study on six clusters, no preregistration stated."
    - "independence_group left empty on purpose. The field marks shared data or a shared lab. This paper uses its own internal dataset and shares no data, design or author with the six meta-2020-election notes or any other library note (library grep for both surnames). The Meta employment is a conflict of interest, recorded in the note body, not a data overlap. If a second note by Meta staff on the same disruption data is added, the two must share a group."
    - "Copying: no 7-word run shared with the full text or the abstract. One short quoted label (the name of the intervention)."
    - "Links checked: mitts-2022-anti-vaccine-removal, horta-ribeiro-2023-parler-deplatforming, hypothesis-superspreader-supply-substitution and misinformation-spread exist."
  fixes:
    - "Backlash bullet: the closest group's engagement inside the audience rose in counts but fell as a share of its total engagement (Results, Fig. 4). The note gave only the rise."
    - "Measurement bullet: states what the 0.4 figure means (roughly four in ten flagged items violating in a check of about 50 posts) and that the hate outcome therefore includes borderline content."
    - "What it changes: 'the strongest causal estimate in the library' replaced with a plain description. The design is observational on six clusters, the authors hold Meta stock and the data cannot be re-run; and the claim that the audience did not replace the lost hate is limited to Facebook and to the average user."
---
## Thesis
When Facebook removed the core members of hate organizations all at once, the people who had been watching those members saw and posted less hate on average. The users closest to the removed core pushed back at first, but within about two months they too had cut their contact with hate content.

## Method
Records opened on 2026-12-14: Crossref (verified_via; two authors, PNAS 120(24), e2214080120, published 5 June 2023, CC BY 4.0, no update notice), OpenAlex (https://api.openalex.org/works/doi:10.1073/pnas.2214080120, W4379468430, is_retracted false, PMC10268571, PMID 37276418) and the full text at Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10268571/fullTextXML). The full text has no page numbers; locations below are section names.

Design (Materials and Methods):
- Six "strategic network disruptions" against four hate organizations designated as dangerous by Meta. In each, several hundred core members were removed at once. The organizations are not named, for security reasons (footnote).
- Audience: users who viewed more than four distinct items from removed members, or engaged with them directly, in the month before removal. A 10% random sample of each audience gave daily data on 26,359 de-identified users over 44 days.
- Staggered difference-in-differences with counterfactual estimators: audiences of groups not yet disrupted serve as controls. Standard errors clustered by disruption and bootstrapped 500 times.
- A second dataset adds six never-treated control groups of similar users, matched in an embedding space (cosine similarity 0.8 to 0.9) and on activity, and extends the window to 73 days.
- Audience split by pre-removal views of the removed accounts: top quartile, some views, and zero views.
- Hate was measured with Facebook's production classifier, with a threshold set at about 0.4 precision for violating content after a manual check of about 50 posts (footnote). Results are reported as robust to a dictionary measure.

## Key findings
From the Results section.
- Consumption: on average, audience members viewed nearly half an item of hateful content less per day, against a mean of 4.9 hateful items viewed per day. The drop held after removing the content posted by the banned accounts, so it is not just the deleted posts missing.
- Production: a small average drop in hateful posts; no change in the share of hateful content, because users posted less overall.
- Network: audience members engaged less with one another, in counts and as a share of all their engagement.
- Backlash: the quartile that watched the core most increased its consumption and production of hate in the short term. Its engagement within the audience rose in counts but fell as a share of its total engagement, so it also engaged more outside the audience (Figs. 2 to 4).
- Longer run (73-day data, Fig. 5): that backlash turned negative. The closest group viewed and posted less hate and did not raise hateful engagement in other communities. The authors report that per-organization effects fall or turn negative in the longer run for nearly every organization and outcome, with one exception (hateful comments for one cluster).

## Replication and critique
- No retraction (OpenAlex is_retracted false; Crossref shows no update). No comment, reply or failed replication found: OpenAlex works citing W4379468430 (47 records) screened by title on 2026-12-14.
- Conflict of interest: both authors were Meta employees and declare Meta stock. The data are internal; only cluster-day aggregates are shared, so outside researchers cannot rerun the user-level analysis.
- Small number of clusters: six disruptions. The authors add wild-cluster bootstrap p-values and other estimators, and report that a placebo test fails under one p-value approach but passes under the equivalence test (footnote).
- Timing: removal dates came from the pace of investigations, which the authors argue was unrelated to user behaviour; it was not random.
- Scope: Facebook only. Movement to other platforms is not observed. The authors infer it was limited because the closest users stayed active on Facebook. Compare [[mitts-2022-anti-vaccine-removal]], which did see more anti-vaccine talk on Twitter after Facebook group removals, and [[horta-ribeiro-2023-parler-deplatforming]].
- Measurement: the classifier threshold was set where roughly four in ten flagged items broke the hate-speech rules, judged on a manual check of about 50 posts; the authors say precision is higher once borderline content is counted (footnote). So the hate outcome is a mix of rule-breaking and borderline content, and a 50-post check is a small base for the threshold.

## What it changes in the map
It is a quasi-experimental estimate, from inside the platform, of what removing a group's leaders does to its audience on the same platform: average hate exposure falls, the audience network loosens, and the inner circle reacts first and then fades. It rests on six disruptions, on data only Meta can re-run, and on authors who hold Meta stock; hold it as one study. It pairs with [[mitts-2022-anti-vaccine-removal]] as the same-platform half of the moderation picture, where Mitts is the cross-platform half. It bears on [[hypothesis-superspreader-supply-substitution]]: within Facebook, the average audience member did not replace the lost hate from other sources, while the closest quartile saw more in the short term. It measures hate content, not low-credibility news, and it does not observe other platforms.

## Cards that depend on it
None yet. Candidates: [[misinformation-spread]] (moderation effects); leadership decapitation of online movements.
