---
id: nyhan-2023-like-minded-sources
type: source-note
title: "Like-minded sources on Facebook are prevalent but not polarizing"
authors: ["Nyhan, Brendan", "Settle, Jaime", "Thorson, Emily", "Wojcieszak, Magdalena", "Barberá, Pablo", "Chen, Annie Y.", "Allcott, Hunt", "Brown, Taylor", "Crespo-Tenorio, Adriana", "Dimmery, Drew", "Freelon, Deen", "Gentzkow, Matthew", "González-Bailón, Sandra", "Guess, Andrew M.", "Kennedy, Edward", "Kim, Young Mie", "Lazer, David", "Malhotra, Neil", "Moehler, Devra", "Pan, Jennifer", "Thomas, Daniel Robert", "Tromble, Rebekah", "Velasco Rivera, Carlos", "Wilkins, Arjun", "Xiong, Beixian", "Kiewiet de Jonge, Chad", "Franco, Annie", "Mason, Winter", "Stroud, Natalie Jomini", "Tucker, Joshua A."]
year: 2023
venue: "Nature"
doi_or_url: 10.1038/s41586-023-06297-w
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41586-023-06297-w
verified_on: 2026-12-13
unverified_reason:
access: open
tier: G
evidence_type: large-preregistered
independence_group: meta-2020-election
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-28
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "which include belief in false claims, candidate evaluations, ideological extremity and affective"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0124 to X0127, X0130 (L-B, links); L-C (Bagchi line); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2522924122 (200): Freiling and Scheufele, abstract read.'
  - 'https://api.openalex.org/works/doi:10.1126/science.adt2983 (200): Thorp and Vinson, abstract read.'
  - 'http://export.arxiv.org/api/query?id_list=2409.18393 (200): Bagchi and colleagues, arXiv abstract read.'
  changed:
  - 'Replication and critique: the PNAS letter, the Science editorial and the letter on emergency ranking changes are now links to their notes.'
  - 'Replication and critique: the stale sentence that the third letter was not opened is replaced by what its arXiv abstract says, with the scope that it concerns the companion feed paper.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line. Three new links point at the PNAS reply (2025), the Science editorial (2024) and the arXiv letter, described as what they are. New sentences on bagchi-2024-algorithms-curb-misinformation checked against the cached arXiv abstract of 2409.18393: it concerns the companion feed paper, emergency ranking changes after the election, less misinformation in the control group on the algorithmic feed, not accounted for in that paper. A stored old wording was replaced by a pointer. wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
librarian_twin_r7: {date: 2026-12-27, changed: "Replication: the objection that the project papers were silent on Meta's emergency changes is now limited to the 2023 papers, since the project's 2026 paper mentions them (its full text opened); deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "The added sentence about the 2026 paper of the project checked in its full text (PMC13418747): match. Fixed in place: one hypothesis file added to the dependents list. wording_check offline: 0 prose hits", verdict: minor}
r6t_p8: {date: 2026-12-28, changed: "Replication and critique: the independence line now says the four project papers share one company, since the feed experiment ran on Facebook and Instagram (abstracts of all four re-opened at OpenAlex, 2026-12-28)"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read. OpenAlex abstracts of the four 2023 project papers re-opened: 10.1126/science.abp9364 names the feed algorithms of Facebook and Instagram; 10.1126/science.add8424, 10.1126/science.ade7138 and 10.1038/s41586-023-06297-w name Facebook only. So one company is exact and one platform was not. The linked feed note says Facebook and Instagram. Lead cured. Advisory: the library holds six notes in this independence group, so the four papers are the four of 2023. wording_check --offline --cross: 0 hits.", verdict: pass}
---
## Thesis
Most of what Facebook users see comes from sources on their own political side. Yet cutting that like-minded content by a third did not make people less polarized.

## Method
Two parts. First, a census-style description of what all active adult US Facebook users saw in 2020. Second, a field experiment with several survey waves, run on 23,377 users around the 2020 US presidential vote. For the treated group, content from like-minded sources was reduced by about one third. Attitudes were measured by survey on eight preregistered outcomes. Record and abstract opened via OpenAlex; Crossref confirms Nature volume 620, issue 7972, pages 137-144.

## Key findings
- Like-minded sources supply the majority of what users see.
- Political information and news make up only a small fraction of those exposures.
- The treatment raised exposure to cross-cutting sources and lowered exposure to uncivil language.
- It had no measurable effect on the eight outcomes, which include belief in false claims, candidate evaluations, ideological extremity and affective polarization.
- The authors describe the null results as precisely estimated.

## Replication and critique
No retraction (OpenAlex flag is false). One Author Correction exists (Nature 623, E9, 2023, doi 10.1038/s41586-023-06795-x, text opened via OpenAlex). It removes one mislabelled row from a supplementary table and does not touch the main results. The four Meta 2020 papers share one collaboration, one company and one election, so they count as one independent source. The company, not the platform, is what they share: the feed experiment ran on Facebook and Instagram ([[guess-2023-feed-algorithms]], abstract re-opened 2026-12-28). Three criticisms were found. Wagner's commissioned commentary in Science (doi 10.1126/science.adi2430, record opened via OpenAlex) is titled Independence by permission; only its record was opened, so its argument is not summarized here. A 2025 PNAS letter, [[freiling-2025-industry-control-reply]], objects that the team relied on Meta's internal classifiers, which outsiders cannot audit, and that Meta ran emergency "break glass" ranking changes during the study window that the papers did not mention. It credits [[bagchi-2024-algorithms-curb-misinformation]] with reporting this. The charge of silence is about the 2023 papers. A later paper of the same project, [[bergeron-boutin-2026-untrustworthy-sources-meta]], does mention temporary changes by Meta during its experiment and says the academic authors had not known of them (its full text, opened 2026-12-27). That letter, read as an arXiv abstract, is about the companion feed paper [[guess-2023-feed-algorithms]]: it says temporary emergency ranking changes after the election lowered misinformation in that paper's control group, which used the algorithmic feed, and that the paper did not account for them. It does not analyse this study's data. A 2024 Science editorial, [[thorp-2024-context-matters]], revisits the papers. Limits specific to this study: the dose was a one-third cut, not removal; the period was one election campaign; and only individuals were treated, not whole networks. The result sits in tension with [[bail-2021-social-media-prism]], whose Twitter experiment found that exposure to the other side pushed Republicans further right. The designs differ: that study added opposing content on Twitter, this one removed like-minded content on Facebook. Here more cross-cutting exposure did nothing detectable in either direction.

## What it changes in the map
It separates two claims that are usually fused. That feeds are dominated by like-minded sources is supported. That this exposure causes polarization, so that reducing it cures it, is not supported at this dose and time scale.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[affective-polarization]]`, `[[bounded-confidence-models]]`, `[[echo-chambers]]`, `[[engagement-ranking]]`, `[[homophily]]`; claims: `[[algorithms-drive-polarization]]`, `[[echo-chambers-enclose-most-users]]`, `[[identity-first-sorting-by-feeds]]`; cases: `[[meta-election-studies-2020]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[hypothesis-hostile-content-dose]]`, `[[hypothesis-network-level-feed-effects]]`, `[[review]]`; methods: `[[computational-social-science]]`; other notes: `[[allcott-2024-deactivation-2020-election]]`, `[[bail-2021-social-media-prism]]`, `[[bakshy-2015-ideologically-diverse-news]]`, `[[brady-2023-algorithm-mediated-social-learning]]`, `[[chen-2023-youtube-subscriptions]]`, `[[cookson-2023-echo-chambers]]`, `[[freiling-2025-industry-control-reply]]`, `[[haroon-2023-youtube-audit]]`, `[[levy-2021-social-media-news-polarization]]`, `[[lorenz-spreen-2022-digital-media-democracy]]`, `[[terren-2021-echo-chambers-systematic-review]]`.

Companion studies: [[guess-2023-feed-algorithms]], [[guess-2023-reshares]], [[gonzalez-bailon-2023-ideological-segregation]].
