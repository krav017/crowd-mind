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
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-14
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
- Backlash: the quartile that watched the core most increased its consumption and production of hate and its engagement within the audience in the short term (Figs. 2 to 4).
- Longer run (73-day data, Fig. 5): that backlash turned negative. The closest group viewed and posted less hate and did not raise hateful engagement in other communities. The authors report that per-organization effects fall or turn negative in the longer run for nearly every organization and outcome, with one exception (hateful comments for one cluster).

## Replication and critique
- No retraction (OpenAlex is_retracted false; Crossref shows no update). No comment, reply or failed replication found: OpenAlex works citing W4379468430 (47 records) screened by title on 2026-12-14.
- Conflict of interest: both authors were Meta employees and declare Meta stock. The data are internal; only cluster-day aggregates are shared, so outside researchers cannot rerun the user-level analysis.
- Small number of clusters: six disruptions. The authors add wild-cluster bootstrap p-values and other estimators, and report that a placebo test fails under one p-value approach but passes under the equivalence test (footnote).
- Timing: removal dates came from the pace of investigations, which the authors argue was unrelated to user behaviour; it was not random.
- Scope: Facebook only. Movement to other platforms is not observed. The authors infer it was limited because the closest users stayed active on Facebook. Compare [[mitts-2022-anti-vaccine-removal]], which did see more anti-vaccine talk on Twitter after Facebook group removals, and [[horta-ribeiro-2023-parler-deplatforming]].
- Measurement: a classifier tuned to about 0.4 precision for violating content means many items counted as hate may be borderline.

## What it changes in the map
It is the strongest causal estimate in the library of what removing a group's leaders does to its audience on the same platform: average hate exposure falls, the audience network loosens, and the inner circle reacts first and then fades. It pairs with [[mitts-2022-anti-vaccine-removal]] as the same-platform half of the moderation picture, where Mitts is the cross-platform half. It bears on [[hypothesis-superspreader-supply-substitution]]: within Facebook, the audience did not replace the lost hate from other sources.

## Cards that depend on it
None yet. Candidates: [[misinformation-spread]] (moderation effects); leadership decapitation of online movements.
