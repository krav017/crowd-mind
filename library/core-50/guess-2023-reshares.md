---
id: guess-2023-reshares
type: source-note
title: "Reshares on social media amplify political news but do not detectably affect beliefs or opinions"
authors: ["Guess, Andrew M.", "Malhotra, Neil", "Pan, Jennifer", "Barberá, Pablo", "Allcott, Hunt", "Brown, Taylor", "Crespo-Tenorio, Adriana", "Dimmery, Drew", "Freelon, Deen", "Gentzkow, Matthew", "González-Bailón, Sandra", "Kennedy, Edward", "Kim, Young Mie", "Lazer, David", "Moehler, Devra", "Nyhan, Brendan", "Velasco Rivera, Carlos", "Settle, Jaime", "Thomas, Daniel Robert", "Thorson, Emily", "Tromble, Rebekah", "Wilkins, Arjun", "Wojcieszak, Magdalena", "Xiong, Beixian", "Kiewiet de Jonge, Chad", "Franco, Annie", "Mason, Winter", "Stroud, Natalie Jomini", "Tucker, Joshua A."]
year: 2023
venue: "Science"
doi_or_url: 10.1126/science.add8424
verified: true
verified_via: https://api.openalex.org/works/doi:10.1126/science.add8424
verified_on: 2026-12-13
unverified_reason:
access: open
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
    - before: "A field experiment on Facebook during the 2020 US election."
      after: "A Facebook field experiment during the 2020 US election."
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
The reshare button is a strong pipe for political news, including low-quality news. Closing that pipe for a user changes exposure and knowledge but leaves political attitudes where they were.

## Method
A Facebook field experiment during the 2020 US election. A random set of consenting US users received feeds with all reshared content removed for 3 months. They were compared with users on normal feeds. Outcomes were exposure, clicks and reactions, news knowledge and political attitudes. Record and abstract opened via OpenAlex; Crossref confirms Science volume 381, issue 6656, pages 404-408. The abstract gives no sample size, so none is recorded.

## Key findings
- Removing reshares substantially cut the political news users saw, including content from untrustworthy sources.
- Clicks and reactions fell overall. Clicks on partisan news fell.
- News knowledge clearly declined in the sample. The authors are unsure how far that generalizes to all users.
- Political polarization and individual political attitudes did not change significantly.

## Replication and critique
No retraction or correction (OpenAlex flag is false; Crossref `updated-by` is empty, rechecked by the skeptic on 2026-12-13). The companion feed-algorithm paper has two errata; see [[guess-2023-feed-algorithms]]. The four Meta 2020 papers share one collaboration, one platform and one election, so they count as one independent source. Three criticisms were found. Wagner's commissioned commentary in Science (doi 10.1126/science.adi2430, record opened via OpenAlex) is titled Independence by permission; only its record was opened, so its argument is not summarized here. A 2025 PNAS letter by Freiling and Scheufele (doi 10.1073/pnas.2522924122, text opened at https://api.openalex.org/works/doi:10.1073/pnas.2522924122) objects that the team relied on Meta's internal classifiers, which outsiders cannot audit, and that Meta ran emergency "break glass" ranking changes during the study window that the papers did not mention. It credits Bagchi and colleagues with reporting this; their letter was not opened and its DOI is unconfirmed. A 2024 Science editorial by Thorp and Vinson (doi 10.1126/science.adt2983, abstract opened via OpenAlex) revisits the papers. A design limit is specific to this study. Only the treated user lost reshares; friends and the wider network kept sharing. The experiment therefore cannot show what would happen if resharing were removed for everyone, which is the real policy question.

## What it changes in the map
Resharing is the main viral channel for political content, so it belongs in any cascade model of a platform. But lower exposure to viral political content did not shift beliefs within 3 months. It also has a cost: people knew less news.

## Cards that depend on it
Viral cascades and resharing. Friction as an intervention. Exposure versus persuasion. Misinformation reach. Companion studies: [[guess-2023-feed-algorithms]], [[gonzalez-bailon-2023-ideological-segregation]], [[nyhan-2023-like-minded-sources]]. For cascade structure on Twitter see [[vosoughi-2018-true-false-news]].
