---
id: mlakar-2026-consistent-minorities-tipping
type: source-note
title: "Consistently refusing to go along both helps and hinders minorities to induce social tipping"
authors: ["Mlakar, Žan", "Bolderdijk, Jan Willem", "Risselada, Hans", "Fennis, Bob M."]
year: 2026
venue: "Scientific Reports, 16(1), 10322"
doi_or_url: 10.1038/s41598-026-39481-9
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41598-026-39481-9
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: groningen-social-diffusion
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
librarian_fix:
  date: 2026-12-14
  reason: "Independence-group consistency. The group was empty although all four authors also wrote ye-2021-inertia-trend-seeking, which is in groningen-social-diffusion."
  checked:
    - "OpenAlex https://api.openalex.org/works/doi:10.1038/s41598-026-39481-9: Mlakar (A5056832961), Bolderdijk (A5011873652), Risselada (A5003935443), Fennis (A5052480262), all affiliated with the University of Groningen (Bolderdijk also Amsterdam). Crossref https://api.crossref.org/works/10.1038/s41598-026-39481-9: same four names, Scientific Reports, 24 February 2026."
    - "OpenAlex https://api.openalex.org/works/doi:10.1038/s41467-021-25953-1 and Crossref for ye-2021: seven authors, all at Groningen, including the same four OpenAlex author IDs."
  decision: "Same lab and same research line (minorities and social tipping in coordination games), with every author of this paper on ye-2021. Set to groningen-social-diffusion. The two papers report different experiments, but the group rule covers a shared lab, not only a shared dataset."
  changes:
    - "independence_group set to groningen-social-diffusion."
    - "Replication and critique and What it changes in the map now say the paper is not independent of ye-2021."
  status: "Lowered to draft and reviewer_agent cleared so the skeptic can re-sign."
  resolved: "2026-12-14, skeptic: pass, verified. OpenAlex re-opened for both papers: W7131314787 (2026-02-24, not retracted) lists Mlakar A5056832961, Bolderdijk A5011873652, Risselada A5003935443 and Fennis A5052480262, all at Groningen; W3197526462 (ye-2021) lists the same four IDs among its seven Groningen authors. Every author of this paper is on ye-2021 and both study minorities and tipping in coordination games, so groningen-social-diffusion is justified and kept. The edited Replication and critique and What it changes sentences match the records; no other text changed."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at https://api.crossref.org/works/10.1038/s41598-026-39481-9 and https://api.openalex.org/works/doi:10.1038/s41598-026-39481-9; metadata and findings match the opened abstract; no retraction flag"
    - "'the first independent human experiment' was not traceable and was softened"
    - "'consistency moved private attitudes' misdescribed the 1969 experiment, whose main measure was spoken answers; reworded"
---
## Thesis
Never giving way is a double-edged tactic for a minority that wants to tip a convention. Consistency makes the minority look confident, which helps. It also makes the minority look uncompromising, which hurts. The two classic literatures, minority influence and critical mass, meet in this test.

## Method
Group experiment run over multiple rounds. Minority members either held their choice every round or did not, and the authors tracked whether the group moved from the old convention to the new one. They also measured how the majority perceived the minority. Record and abstract opened via OpenAlex; authors, date and article number cross-checked at https://api.crossref.org/works/10.1038/s41598-026-39481-9. Sample size, group size, minority share and preregistration status are not in the abstract, so none are given here.

## Key findings
- Consistent minorities were perceived as more confident, and that perception promoted tipping.
- Consistent minorities were also perceived as uncompromising, and that perception impeded tipping.
- The authors suggest, as a direction for future work and not as a tested result, that confidence plus occasional concession may work best.
- No effect sizes are in the abstract.

## Replication and critique
No retraction is flagged in OpenAlex. The paper was published in February 2026, and no replication or critique was found. It is independent of the lab behind [[centola-2018-tipping-points]], but it did not test the roughly 25% share, so it is not a replication of that result. It is not independent of [[ye-2021-inertia-trend-seeking]]: all four authors also wrote that paper, and OpenAlex places all of them at the University of Groningen. The two papers report different experiments from one group and count as one line of evidence (independence group groningen-social-diffusion). It qualifies the consistency lever from [[moscovici-1969-consistent-minority]] and [[wood-1994-minority-influence-meta-analysis]]: consistency raised minority influence there, yet here it has a cost at the level of group tipping. The net effect of the two opposing paths was not read on an opened page.

## What it changes in the map
It is a human experiment linking minority style to convention tipping, and the only one found in this search. It is independent of the Centola lab but comes from the same Groningen group as [[ye-2021-inertia-trend-seeking]], so it does not add a second independent source next to that paper. It argues against "never yield" as a universal rule. Hold it loosely until replicated.

## Cards that depend on it
Committed minorities and tipping of conventions. Minority influence and conversion. Consistency as a persuasion lever.
