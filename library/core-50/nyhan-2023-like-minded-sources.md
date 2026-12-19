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
last_checked: 2026-12-19
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "which include affective polarization, ideological extremity, candidate evaluations and belief in false"
      after: "which include belief in false claims, candidate evaluations, ideological extremity and affective"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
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
No retraction (OpenAlex flag is false). One Author Correction exists (Nature 623, E9, 2023, doi 10.1038/s41586-023-06795-x, text opened via OpenAlex). It removes one mislabelled row from a supplementary table and does not touch the main results. The four Meta 2020 papers share one collaboration, one platform and one election, so they count as one independent source. Three criticisms were found. Wagner's commissioned commentary in Science (doi 10.1126/science.adi2430, record opened via OpenAlex) is titled Independence by permission; only its record was opened, so its argument is not summarized here. A 2025 PNAS letter by Freiling and Scheufele (doi 10.1073/pnas.2522924122, text opened at https://api.openalex.org/works/doi:10.1073/pnas.2522924122) objects that the team relied on Meta's internal classifiers, which outsiders cannot audit, and that Meta ran emergency "break glass" ranking changes during the study window that the papers did not mention. It credits Bagchi and colleagues with reporting this; their letter was not opened and its DOI is unconfirmed. A 2024 Science editorial by Thorp and Vinson (doi 10.1126/science.adt2983, abstract opened via OpenAlex) revisits the papers. Limits specific to this study: the dose was a one-third cut, not removal; the period was one election campaign; and only individuals were treated, not whole networks. The result sits in tension with [[bail-2021-social-media-prism]], whose Twitter experiment found that exposure to the other side pushed Republicans further right. The designs differ: that study added opposing content on Twitter, this one removed like-minded content on Facebook. Here more cross-cutting exposure did nothing detectable in either direction.

## What it changes in the map
It separates two claims that are usually fused. That feeds are dominated by like-minded sources is supported. That this exposure causes polarization, so that reducing it cures it, is not supported at this dose and time scale.

## Cards that depend on it
Echo chambers and filter bubbles. Group polarization online. Exposure versus persuasion. Backfire from cross-cutting exposure. Limits of platform interventions. Companion studies: [[guess-2023-feed-algorithms]], [[guess-2023-reshares]], [[gonzalez-bailon-2023-ideological-segregation]].
