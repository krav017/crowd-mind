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
last_checked: 2026-12-28
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full fresh review; diff against ebc3b01. Crossref and OpenAlex opened for this paper (abstract supports Thesis, Method and Key findings; no update, not retracted). Crossref record of 10.1073/pnas.2522011122 opened: authors, title, 122(47), e2522011122, no abstract. OpenAlex records of Freiling, Thorp, Wagner and Fraxanet and the arXiv abstract of Bagchi opened; the Freiling note read. Full text of the paper and of the 2025 letter not opened, as the note says. Dependents line matches grep. Fixed in place: three criticisms became four responses, not all aimed at this paper (the text names four); the Fraxanet dataset is called released for research, not public, as its abstract has it; a grade word applied to a single source was removed from the map section.", verdict: minor}
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "It rises at each step: potential exposure first, then actual exposure, then"
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- Most content that the Third-Party Fact-Checking Program at Meta rated as"
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- On the platform, sources that conservative audiences favoured were more prevalent"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0124 to X0127, X0130, X0212 to X0214 (L-B); L-C; Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2522924122 (200): Freiling and Scheufele, abstract read.'
  - 'https://api.openalex.org/works/doi:10.1126/science.adt2983 (200): Thorp and Vinson, abstract read.'
  - 'https://export.arxiv.org/api/query?id_list=2409.18393 (200): Bagchi and colleagues, abstract read; journal reference Science eLetter 26 Sep 2024.'
  changed:
  - 'Replication and critique: the Freiling and Scheufele letter, the Thorp and Vinson editorial and the Bagchi letter are now linked to their notes.'
  - 'Replication and critique: the stale sentence that the Bagchi letter was not opened is replaced by what its arXiv abstract says (emergency ranking changes cut misinformation in the algorithmic control group).'
redteam_fix_r1: {date: 2026-12-26, changed: "Added the 2025 letter by this paper's first two authors that the Freiling letter answers, from its Crossref record opened today (text not read); the sentence on the emergency ranking changes now names the Bagchi letter as its source; the two points that follow are marked as the note's own reading; dependents line regenerated."}
librarian_twin_r7: {date: 2026-12-27, changed: "Replication: the objection that the project papers were silent on Meta's emergency changes is now limited to the 2023 papers, since the project's 2026 paper mentions them (its full text opened); deps line regenerated"}
skeptic_twin_r7: {date: 2026-12-27, checked: "The added sentence about the 2026 paper of the project checked in its full text (PMC13418747): match. Dependents list equals a fresh grep. wording_check offline: 0 prose hits", verdict: pass}
r6t_p8: {date: 2026-12-28, changed: "Replication and critique: the independence line now says the four project papers share one company, since the feed experiment ran on Facebook and Instagram (abstracts of all four re-opened at OpenAlex, 2026-12-28)"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read. OpenAlex abstracts of the four 2023 project papers re-opened: 10.1126/science.abp9364 names the feed algorithms of Facebook and Instagram; 10.1126/science.add8424, 10.1126/science.ade7138 and 10.1038/s41586-023-06297-w name Facebook only. So one company is exact and one platform was not. The linked feed note says Facebook and Instagram. Lead cured. Advisory: the library holds six notes in this independence group, so the four papers are the four of 2023. wording_check --offline --cross: 0 hits.", verdict: pass}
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
No retraction or correction (OpenAlex flag is false; Crossref `updated-by` is empty, rechecked by the skeptic on 2026-12-13). The companion feed-algorithm paper has two errata; see [[guess-2023-feed-algorithms]]. The four Meta 2020 papers share one collaboration, one company and one election, so they count as one independent source. The company, not the platform, is what they share: the feed experiment ran on Facebook and Instagram ([[guess-2023-feed-algorithms]], abstract re-opened 2026-12-28). Four responses were found, and not all of them target this paper. Wagner's commissioned commentary in Science (doi 10.1126/science.adi2430, record opened via OpenAlex) is titled Independence by permission; only its record was opened, so its argument is not summarized here. A 2025 PNAS letter, [[freiling-2025-industry-control-reply]], objects that the team relied on Meta's internal classifiers, which outsiders cannot audit, and that Meta ran emergency "break glass" ranking changes during the study window that the papers did not mention. It credits [[bagchi-2024-algorithms-curb-misinformation]] with reporting this. The charge of silence is about the 2023 papers. A later paper of the same project, [[bergeron-boutin-2026-untrustworthy-sources-meta]], does mention temporary changes by Meta during its experiment and says the academic authors had not known of them (its full text, opened 2026-12-27). The Freiling letter answers one written by this paper's first two authors (González-Bailón and Lazer 2025, "Scientific standards suffer from misrepresenting past work", PNAS 122(47), e2522011122, doi 10.1073/pnas.2522011122; Crossref record opened 2026-12-26, no abstract, text not read). So the authors' side of that exchange is not represented in this note. The Bagchi letter, read as an arXiv abstract, says temporary emergency ranking changes after the election cut misinformation in the control group, which used the algorithmic feed, and that the feed paper did not account for them. A 2024 Science editorial, [[thorp-2024-context-matters]], revisits the papers. Two points bear on this paper directly; they are this note's reading of the criticisms above, not a quotation from any one of them. The misinformation label depends on which items Meta's fact-checking partners chose to rate. And the ideology scores for users come from a Meta classifier. Both feed straight into the headline asymmetry and cannot be rechecked from outside. A separate team's analysis of the Facebook URL dataset released for academic research, covering 2017 to 2020 (Fraxanet and colleagues, 2025, doi 10.1140/epjds/s13688-025-00585-3, abstract opened via OpenAlex search) also finds an ideological gap in news engagement and links shifts in it to feed updates.

## What it changes in the map
This is the descriptive anchor for echo chambers on Facebook: they exist for political news, and they are asymmetric. Segregated exposure is described here at platform scale; its causal effect on beliefs is not shown.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[echo-chambers]]`, `[[engagement-ranking]]`, `[[homophily]]`; claims: `[[algorithms-drive-polarization]]`, `[[echo-chambers-enclose-most-users]]`, `[[identity-first-sorting-by-feeds]]`; cases: `[[meta-election-studies-2020]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[review]]`; methods: `[[computational-social-science]]`; other notes: `[[allcott-2024-deactivation-2020-election]]`, `[[bakshy-2015-ideologically-diverse-news]]`, `[[chen-2023-youtube-subscriptions]]`, `[[flaxman-2016-filter-bubbles]]`, `[[freiling-2025-industry-control-reply]]`, `[[guess-2021-online-media-diets]]`, `[[thorp-2024-context-matters]]`.
