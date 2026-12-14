---
id: asimovic-2021-facebook-deactivation-bosnia
type: source-note
title: "Testing the effects of Facebook usage in an ethnically polarized setting"
authors: ["Asimovic, Nejla", "Nagler, Jonathan", "Bonneau, Richard", "Tucker, Joshua A."]
year: 2021
venue: "Proceedings of the National Academy of Sciences, 118(25), e2022819118"
doi_or_url: 10.1073/pnas.2022819118
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2022819118
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: nyu-csmap-deactivation-ethnic
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-14
---
## Thesis
In Bosnia and Herzegovina, people who switched off their Facebook accounts for one week around the Srebrenica genocide remembrance came out of that week with cooler feelings toward the other ethnic groups, not warmer ones. The authors had preregistered the opposite. Their exploratory reading is that, for people living in ethnically uniform towns, Facebook was one of the few places they met the other groups at all.

## Method
Preregistered randomized field experiment, with the NYU Institutional Review Board protocol stated in the text. Record opened at Crossref (title, four authors, PNAS 118(25), published online 15 June 2021, CC BY-NC-ND licence). Abstract read at Crossref and OpenAlex (W3171472364). Full text read through Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8237683/fullTextXML); the design details below come from its Research Design and Results sections.

- Recruitment by Facebook ads across the country, in Cyrillic and Latin script. Kept only people who followed at least one Bosnian news or political page and who said they were never or almost never on Twitter or Reddit.
- 556 eligible people were block-randomized on how much ethnic identity mattered to them. The treatment group deactivated Facebook from 7 to 14 July 2019, a week that contains the 11 July Remembrance Day. The control group kept using it.
- Endline surveys came back from 159 treated and 194 control participants (353 in all). More people dropped out after assignment in the treatment arm (92 against 64 who never confirmed). The authors report balance on observed traits among those who left.
- Deactivation was checked twice a day by script plus random manual checks; the text gives compliance above 98%.
- The final sample was about 59% Bosniak, 16% Serb and 7% Croat; 13% called themselves Bosnian.
- Outcomes were self-reports. The main one is a principal-component index of five outgroup measures: social distance, a feeling thermometer, readiness to cooperate, trait ratings and how the outgroup is thought to see one's own group. Estimates are intent-to-treat with covariates and robust standard errors.

## Key findings
All from the full text, Results section and Figure 1 (effects in control-group SD units).
- Outgroup regard index: down 0.24 SD in the deactivated group (SE 0.105, P < 0.05). The feeling thermometer fell 0.24 SD (P < 0.05) and willingness to cooperate 0.21 SD (P < 0.10). Trait ratings and perceived outgroup evaluations barely moved.
- News knowledge, an eight-headline true-or-false quiz: down 0.27 SD (P < 0.05; SE 0.106). Deactivated people answered "unsure" more often (3.62 against 3.29 of 8 items).
- Anxiety: down 0.37 SD (P < 0.01), and this survives a false-discovery-rate correction. The overall well-being index rose 0.18 SD at P < 0.10, which does not survive the correction.
- Subgroups, not preregistered: splitting towns at the median of 2013-census ethnic diversity, the drop in outgroup regard sits almost entirely in the less diverse towns; in the more diverse towns the effect is near zero. This holds across three diversity indexes and passes a Benjamini-Hochberg correction (Discussion, Figure 3; subgroup n = 172 to 179).
- Online network diversity, measured from friend lists shared by 134 participants (38%), points the same way but with wide uncertainty.
- The authors compare the 0.24 SD drop to one third of the rise in US partisan affective polarization from 1978 to 2016.

## Replication and critique
- **Failed direct replication by the same lab.** The preregistered rerun in Cyprus could not reject a zero main effect on outgroup attitudes ([[asimovic-2023-deactivation-replication-cyprus]]). It did find the same moderation by offline-network diversity, in one subsample only. The FORRT replication atlas (https://forrt.org/flora-replication-atlas/doi/10.1073/pnas.2022819118/, opened 2026-12-14) lists one replication with outcome "mixed". Both studies come from one team, so they are one independence group, not two confirmations.
- **Correction, 2026.** PNAS published a correction on 11 May 2026 (doi 10.1073/pnas.2614308123; Crossref record https://api.crossref.org/works/10.1073/pnas.2614308123; text read at Europe PMC, PMC13187782). It adds competing interests: in 2020 the handling editor had accepted two small, unrestricted Facebook gifts and had co-written a non-research article with Tucker; and Tucker co-led the outside academics on Meta's 2020 US election research project ([[allcott-2024-deactivation-2020-election]]), which started planning in February 2020. No data or estimate changes.
- **No retraction** (searched 2026-12-14: OpenAlex `is_retracted` false; Crossref `updated-by` lists only the correction). OpenAlex citing works (115) searched for comment, reply, critique and reanalysis: no published critique of this study found.
- **Limits stated by the authors or visible in the design.** 353 completers, so the effect may be overstated (the authors say so). Treatment-arm attrition was higher. The subgroup story is post hoc. All outcomes are self-reports made by people who knew their arm. One week during a charged commemoration; the authors say the effect may differ in calmer weeks. People who use Facebook to spread hatred were unlikely to join a US university study.
- The news-knowledge and anxiety results line up with [[allcott-2020-welfare-effects-social-media]]; the outgroup result runs against that paper's drop in polarization.

## What it changes in the map
It is the clearest causal evidence that leaving a platform can make intergroup attitudes worse, not better. It turns "social media divides people" into a conditional claim: what a platform does to outgroup feeling may depend on whether offline life offers any contact with the outgroup. That moderator is exploratory and its main effect did not reappear in Cyprus, so it is a lead, not a law. Grade any card resting on it no higher than `contested`.

## Cards that depend on it
Should cite it: frontier/frontier-feeds-and-polarization.md (Unknown, Outside the United States); frontier/review.md (section 2 Unknown); ledger/claims/algorithms-drive-polarization.md (Why this grade, currently cites the DOI with no note); [[allcott-2020-welfare-effects-social-media]] (Replication and critique). Relevant cards: [[affective-polarization]]; intergroup contact; deactivation experiments.
