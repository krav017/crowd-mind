---
id: gonzalez-bailon-2023-ideological-segregation
type: source-note
title: "Asymmetric ideological segregation in exposure to political news on Facebook"
authors: ["González-Bailón, Sandra", "Lazer, David", "Barberá, Pablo", "Zhang, Meiqing", "Allcott, Hunt", "Brown, Taylor", "Crespo-Tenorio, Adriana", "Freelon, Deen", "Gentzkow, Matthew", "Guess, Andrew M.", "Iyengar, Shanto", "Kim, Young Mie", "Malhotra, Neil", "Moehler, Devra", "Nyhan, Brendan", "Pan, Jennifer", "Velasco Rivera, Carlos", "Settle, Jaime", "Thorson, Emily", "Tromble, Rebekah", "Wilkins, Arjun", "Wojcieszak, Magdalena", "Kiewiet de Jonge, Chad", "Franco, Annie", "Mason, Winter", "Stroud, Natalie Jomini", "Tucker, Joshua A."]
year: 2023
venue: "Science"
doi_or_url: 10.1126/science.ade7138
verified: true
verified_via: https://api.openalex.org/works/doi:10.1126/science.ade7138
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: G
evidence_type: primary-study
independence_group: meta-2020-election
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "It rises at each step from potential exposure, to actual exposure, to"
      after: "It rises at each step: potential exposure first, then actual exposure, then"
    - before: "- Most content rated as misinformation by Meta's Third-Party Fact-Checking Program sits"
      after: "- Most content that the Third-Party Fact-Checking Program at Meta rated as"
    - before: "- Sources favoured by conservative audiences were more prevalent on the platform"
      after: "- On the platform, sources that conservative audiences favoured were more prevalent"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
Political news audiences on Facebook are highly segregated by ideology, and the segregation is lopsided. Conservatives have a large set of news sources that almost only conservatives see. Liberals have no matching corner.

## Method
An observational study, not an experiment. It uses aggregated data on 208 million US Facebook users during the 2020 election. The authors compare three layers: all political news a user could have seen from their network, what the feed actually showed after ranking, and what the user engaged with. Record and abstract opened via OpenAlex; Crossref confirms Science volume 381, issue 6656, pages 392-398.

## Key findings
- Ideological segregation is high. It rises at each step: potential exposure first, then actual exposure, then engagement.
- A substantial part of the news ecosystem is consumed only by conservatives.
- Most content that the Third-Party Fact-Checking Program at Meta rated as misinformation sits in that conservative-only corner.
- On the platform, sources that conservative audiences favoured were more prevalent than sources favoured by liberals.

## Replication and critique
No retraction or correction (OpenAlex flag is false; Crossref `updated-by` is empty, rechecked by the skeptic on 2026-12-13). The companion feed-algorithm paper has two errata; see [[guess-2023-feed-algorithms]]. The four Meta 2020 papers share one collaboration, one platform and one election, so they count as one independent source. Three criticisms were found. Wagner's commissioned commentary in Science (doi 10.1126/science.adi2430, record opened via OpenAlex) is titled Independence by permission; only its record was opened, so its argument is not summarized here. A 2025 PNAS letter by Freiling and Scheufele (doi 10.1073/pnas.2522924122, text opened at https://api.openalex.org/works/doi:10.1073/pnas.2522924122) objects that the team relied on Meta's internal classifiers, which outsiders cannot audit, and that Meta ran emergency "break glass" ranking changes during the study window that the papers did not mention. It credits Bagchi and colleagues with reporting this; their letter was not opened and its DOI is unconfirmed. A 2024 Science editorial by Thorp and Vinson (doi 10.1126/science.adt2983, abstract opened via OpenAlex) revisits the papers. Two points bear on this paper directly. The misinformation label depends on which items Meta's fact-checking partners chose to rate. And the ideology scores for users come from a Meta classifier. Both feed straight into the headline asymmetry and cannot be rechecked from outside. An independent analysis of Facebook's public URL dataset for 2017 to 2020 (Fraxanet and colleagues, 2025, doi 10.1140/epjds/s13688-025-00585-3, abstract opened via OpenAlex search) also finds an ideological gap in news engagement and links shifts in it to feed updates.

## What it changes in the map
This is the descriptive anchor for echo chambers on Facebook: they exist for political news, and they are asymmetric. Segregated exposure is solid as description; its causal effect on beliefs is not shown here.

## Cards that depend on it
Echo chambers and filter bubbles. Selective exposure versus algorithmic curation. Asymmetric polarization. Misinformation concentration. Companion studies: [[guess-2023-feed-algorithms]], [[guess-2023-reshares]], [[nyhan-2023-like-minded-sources]].
