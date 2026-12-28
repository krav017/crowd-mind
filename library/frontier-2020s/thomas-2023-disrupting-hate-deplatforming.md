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
last_checked: 2026-12-20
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
librarian_fix_2026_12_19:
  date: 2026-12-19
  agent: librarian
  reason: "Three timing details were missing. Full text of PMC10268571 opened again on 2026-12-19 from two URLs, which gave the same article text: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10268571/fullTextXML (HTTP 200 on this request; a skeptic got 500 earlier the same day) and https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10268571&rettype=xml (HTTP 200). The introduction, Materials and Methods and the longer-run Results were read."
  changes:
    - "Method: 44 and 73 days are lengths of the data panel, which starts before the first removal and contains the staggered removals. They are not days elapsed since removal."
    - "Method: the subgroup split uses views of the removed users' content in the two weeks before the first disruption."
    - "Key findings: the authors' own timing for the reversal, within two months, is in the introduction; the longer-run data also add one treated organization."
  status_note: "Status set to draft and reviewer cleared for a skeptic re-check of the added lines."
review_2026_12_19b:
  verdict: minor
  date: 2026-12-19
  reviewer: skeptic
  scope: "The three additions of librarian_fix_2026_12_19: what the 44 and 73 days measure, the audience split, and the timing of the reversal. Older text was covered by the review block of the same day and was re-read only for agreement with the additions."
  checks:
    - "Sources opened 2026-12-19: full text of PMC10268571 at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10268571&rettype=xml (HTTP 200, 75,220 bytes; title, DOI and PMID 37276418 match), read whole with footnotes; Crossref for 10.1073/pnas.2214080120 (verified_via; two authors, volume 120, issue 24, 5 June 2023, no update-to or relation); OpenAlex W4379468430 (is_retracted false; cites filter returns 47 works, titles screened for comment, reply, correction, replication and critique: none)."
    - "Not opened: the Europe PMC copy. Eight requests on 2026-12-19 returned HTTP 503 or 500. The NCBI copy is the same PMC record. SI Appendix was not opened, as the note says."
    - "Panel lengths (Materials and Methods, Data; Empirical Approach): the primary dataset spans 44 days and stops before the last cluster is treated; the sampled control groups extend the data to 73 days; the longer-run models compare data ending 44 days into the panel with data extending 73 days; trends are compared in the days before the initial disruptions (Fig. 1); placebo tests use the last two pre-treatment periods. Confirmed. Neither figure is time since a removal, as the note says."
    - "Audience split (Target Audience Subgroups): engagement measured as views of the removed users' content in the two weeks before the first disruption; top quartile, more than zero up to that quartile, and zero views. Confirmed."
    - "Reversal (introduction; Longer-Term Results): within two months even the closest subgroup pulls back from hateful content and from the other audience members; the longer dataset has one more treated organization; organization-specific effects are less positive or negative for nearly every organization and outcome, with one exception (hateful comments, Cluster 4). Confirmed."
    - "Agreement inside the note: Thesis, Key findings and Replication and critique do not contradict the additions. evidence_type primary-study kept."
    - "Copying: script check for 7-word runs against the full text; the only shared run is the title in the frontmatter. One short quoted label (the name of the intervention)."
  fixes:
    - "Audience split: the note said the two-week window is anchored on the first disruption for everyone and not on each cluster's own removal date. The text says only 'the first disruption' and does not settle which reading is meant; Fig. 1 speaks of the initial disruptions. Narrowed to what the text says."
    - "Panel bullet: 'the six removals are staggered inside the panel' fitted only the 73-day panel. In the 44-day panel the last cluster is never treated, so five removals fall inside it; the footnote to Longer-Term Results says the longer dataset needs the sampled controls as never-treated clusters. Reworded."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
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
- What the 44 and 73 days measure (Materials and Methods, Data and Empirical Approach; read 2026-12-19). Both are lengths of the data panel, not time since a removal. The first panel runs 44 days and is cut so that the last cluster is not yet treated inside it. The second runs 73 days from the same start. Each panel opens before the first removal: the authors compare trends in the days ahead of the initial disruptions (Fig. 1) and use the final two periods before treatment for placebo tests. The removals are staggered inside the panels (their dates are in SI Appendix, Fig. A.1, which was not opened). Five fall inside the 44-day panel, since its last cluster is never treated there; the 73-day panel also takes in the last removal, which is why it needs the sampled control groups as never-treated clusters (footnote to Longer-Term Results). So the follow-up after any one removal is shorter than 73 days and differs by cluster. The main text does not give the days elapsed per cluster.
- Audience split (Materials and Methods, Target Audience Subgroups; read 2026-12-19): by each user's views of the removed users' content during the two weeks before the first disruption. Three groups: the top quartile of views, users with some views below that quartile, and users with zero views. The paper's words are the first disruption, in the singular. It does not say whether that means the earliest of the six removals or each audience's own first removal, and the caption of Fig. 1 speaks of the initial disruptions in the plural. So the anchor date of the two-week window is not settled by the main text.
- Hate was measured with Facebook's production classifier, with a threshold set at about 0.4 precision for violating content after a manual check of about 50 posts (footnote). Results are reported as robust to a dictionary measure.

## Key findings
From the Results section.
- Consumption: on average, audience members viewed nearly half an item of hateful content less per day, against a mean of 4.9 hateful items viewed per day. The drop held after removing the content posted by the banned accounts, so it is not just the deleted posts missing.
- Production: a small average drop in hateful posts; no change in the share of hateful content, because users posted less overall.
- Network: audience members engaged less with one another, in counts and as a share of all their engagement.
- Backlash: the quartile that watched the core most increased its consumption and production of hate in the short term. Its engagement within the audience rose in counts but fell as a share of its total engagement, so it also engaged more outside the audience (Figs. 2 to 4).
- Longer run (73-day data, Fig. 5): that backlash turned negative. The authors date the turn themselves: the introduction says that within two months even the subgroup nearest the organization had pulled back both from hate content and from the other members of the network. Given the panel design above, two months is an outer bound set by the 73-day panel, not a measured day of reversal. The longer panel also has one more treated organization than the short one; the per-organization estimates below are the authors' check that this does not drive the change (Results; read 2026-12-19). The closest group viewed and posted less hate and did not raise hateful engagement in other communities. The authors report that per-organization effects fall or turn negative in the longer run for nearly every organization and outcome, with one exception (hateful comments for one cluster).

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
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[freud-leader-identification]]`; cases: `[[qanon-2017-2021]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[frontier-movements-and-mobilization]]`, `[[hypothesis-network-level-feed-effects]]`, `[[hypothesis-superspreader-supply-substitution]]`, `[[review]]`; other notes: `[[mitts-2022-anti-vaccine-removal]]`.

Earlier plan: Candidates: [[misinformation-spread]] (moderation effects); leadership decapitation of online movements.
