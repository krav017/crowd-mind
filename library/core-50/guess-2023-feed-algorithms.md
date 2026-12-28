---
id: guess-2023-feed-algorithms
type: source-note
title: "How do social media feed algorithms affect attitudes and behavior in an election campaign?"
authors: ["Guess, Andrew M.", "Malhotra, Neil", "Pan, Jennifer", "Barberá, Pablo", "Allcott, Hunt", "Brown, Taylor", "Crespo-Tenorio, Adriana", "Dimmery, Drew", "Freelon, Deen", "Gentzkow, Matthew", "González-Bailón, Sandra", "Kennedy, Edward", "Kim, Young Mie", "Lazer, David", "Moehler, Devra", "Nyhan, Brendan", "Velasco Rivera, Carlos", "Settle, Jaime", "Thomas, Daniel Robert", "Thorson, Emily", "Tromble, Rebekah", "Wilkins, Arjun", "Wojcieszak, Magdalena", "Xiong, Beixian", "Kiewiet de Jonge, Chad", "Franco, Annie", "Mason, Winter", "Stroud, Natalie Jomini", "Tucker, Joshua A."]
year: 2023
venue: "Science"
doi_or_url: 10.1126/science.abp9364
verified: true
verified_via: https://api.openalex.org/works/doi:10.1126/science.abp9364
verified_on: 2026-12-13
unverified_reason:
access: open
tier: G
evidence_type: primary-study
independence_group: meta-2020-election
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD. OpenAlex abstract and author list of the paper; PubMed 39637002 and 41855352 and their Europe PMC records (errata, no text); arXiv 2603.19626v2 PDF pp. 5 and 8 and its reference 17, dated 18 August 2026: the null is restated, and Guess, Tucker and Wojcieszak are on both papers. Fixed: the reworded finding read as if the untrustworthy content were part of the political content; the abstract gives two separate increases. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: minor}
last_checked: 2026-12-27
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
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; Old DOIs equal the doi_or_url of the Freiling and Thorp notes. Bagchi sentence against the arXiv abstract of 2409.18393 (journal reference Science eLetter 26 Sep 2024).", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
librarian_twin_r5: {date: 2026-12-27, changed: "errata records re-opened, still without text; the August 2026 version of the Stray preprint, which restates this null, recorded with its three shared authors; one phrase reworded, no fact changed; deps line lists the citing files"}
librarian_twin_r7: {date: 2026-12-27, changed: "Replication: the objection that the project papers were silent on Meta's emergency changes is now limited to the 2023 papers, since the project's 2026 paper mentions them (its full text opened); deps line regenerated"}
skeptic_twin_r7: {date: 2026-12-27, checked: "The added sentence about the 2026 paper of the project checked in its full text (PMC13418747): match. Dependents list equals a fresh grep. wording_check offline: 0 prose hits", verdict: pass}
librarian_twin_r8: {date: 2026-12-27, changed: "Replication and critique: the restatement of this null in the project's 2026 paper (Discussion, para 9) added with its acceptance date, read today in PMC13418747; the errata texts stay unread"}
skeptic_twin_r8: {date: 2026-12-27, checked: "PMC13418747 opened: accepted 25 June 2026, Discussion para 9 groups the ranking, reshare and like-minded tests; no erratum in its text. Both errata records opened at Crossref (5 December 2024, 19 March 2026); their texts not opened. wording_check offline: 0 prose hits", verdict: pass}
r6t_p8: {date: 2026-12-27, changed: "Replication and critique: what the project papers share is given as one company, since this experiment ran on Facebook and Instagram (abstract and affiliations re-opened at OpenAlex); the count of papers is replaced by the dated count of notes under the group label"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read. OpenAlex abstract of 10.1126/science.abp9364: the feed algorithms of Facebook and Instagram, 2020 US election, 3 months: match, so one company is exact. Fresh grep of library for the group label meta-2020-election: 6 notes, as written. No other count of the project papers left in the body. wording_check offline cross: 0 prose hits; 7-word run test against the abstract: 0 hits", verdict: pass}
---
## Thesis
Swapping the ranking algorithm for a plain newest-first feed changes what people see and how long they stay. It does not move their political attitudes over three months.

## Method
A field experiment on Facebook and Instagram during the 2020 US election, run by academics together with Meta researchers. Consenting users were randomly assigned to a reverse-chronological feed in place of the default algorithmic feed. The study period was 3 months. Outcomes were on-platform behaviour, content exposure and survey measures of attitudes. Record and abstract opened via OpenAlex; Crossref confirms Science volume 381, issue 6656, pages 398-404. The abstract gives no sample size, so none is recorded.

## Key findings
- Users on the chronological feed spent substantially less time on the platforms and were less active.
- On both platforms they saw more political content. They also saw more content from untrustworthy sources.
- On Facebook they saw less uncivil content and fewer slurs, and more content from moderate friends and from sources with mixed audiences.
- Issue polarization, affective polarization, political knowledge and other key attitudes did not change significantly.

## Replication and critique
No retraction (OpenAlex flag is false). Corrections exist: Science published two errata for this paper, on 2024-12-05 (doi 10.1126/science.adu8261) and 2026-03-19 (doi 10.1126/science.aeh2575). Both records were opened at Crossref and PubMed by the skeptic; the erratum texts could not be opened (science.org blocks scripts), so what they change is not verified. The PubMed and Europe PMC records of the two (PMID 39637002 and 41855352, re-opened 2026-12-27) carry no text either. [[stray-2026-prosocial-ranking-challenge]] still lists this test among null results on polarization in version 2 of 18 August 2026, which is later than both errata (arXiv PDF pp. 5 and 8, opened 2026-12-27). That is a passing restatement, not a check of the errata, and Guess, Tucker and Wojcieszak are authors of both papers. The project's own 2026 paper, [[bergeron-boutin-2026-untrustworthy-sources-meta]], accepted on 25 June 2026 and so after both errata, also still counts this test among those that moved exposure and behaviour a lot and beliefs and attitudes little (Discussion, para 9; PMC13418747, opened 2026-12-27). That is the same team repeating its result; the paper does not cite the errata, whose text stays unread. The abstract read here is the one currently served by OpenAlex. The Meta 2020 papers share one collaboration, one company and one election, so they count as one independent source. The company is Meta; this experiment ran on two of its platforms, Facebook and Instagram (abstract). Six notes in the library carry the group label `meta-2020-election` (grep of `library/`, 2026-12-27). Three criticisms were found. Wagner's commissioned commentary in Science (doi 10.1126/science.adi2430, record opened via OpenAlex) is titled Independence by permission; only its record was opened, so its argument is not summarized here. A 2025 PNAS letter, [[freiling-2025-industry-control-reply]], objects that the team relied on Meta's internal classifiers, which outsiders cannot audit, and that Meta ran emergency "break glass" ranking changes during the study window that the papers did not mention. It credits [[bagchi-2024-algorithms-curb-misinformation]] with reporting this. The charge of silence is about the 2023 papers. A later paper of the same project, [[bergeron-boutin-2026-untrustworthy-sources-meta]], does mention temporary changes by Meta during its experiment and says the academic authors had not known of them (its full text, opened 2026-12-27). That letter, read as an arXiv abstract, says temporary emergency ranking changes after the election cut misinformation in the control group, which used the algorithmic feed, and that the feed paper did not account for them. A 2024 Science editorial, [[thorp-2024-context-matters]], revisits the papers. For this paper the ranking point matters most: the default algorithm that the control group saw may itself have been an unusually cautious version. A null over 3 months in one election also says nothing about effects that build over years or about a whole network switching at once.

## What it changes in the map
It weakens the claim that feed ranking, by itself, drives short-run polarization of individuals. It confirms that ranking strongly shapes attention and exposure. Exposure effects are large; attitude effects were not detected.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[affective-polarization]]`, `[[agenda-setting]]`, `[[echo-chambers]]`, `[[engagement-ranking]]`, `[[lippmann-pseudo-environment]]`; claims: `[[algorithms-drive-polarization]]`, `[[identity-first-sorting-by-feeds]]`, `[[time-ordered-feed-leaves-affective-polarization-unchanged]]`, `[[us-elite-outparty-posts-draw-more-engagement]]`; cases: `[[meta-election-studies-2020]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[hypothesis-hostile-content-dose]]`, `[[hypothesis-hostility-edge-from-ranking]]`, `[[hypothesis-network-level-feed-effects]]`, `[[review]]`; methods: `[[computational-social-science]]`; other notes: `[[allcott-2024-deactivation-2020-election]]`, `[[bagchi-2024-algorithms-curb-misinformation]]`, `[[bergeron-boutin-2026-untrustworthy-sources-meta]]`, `[[brady-2023-algorithm-mediated-social-learning]]`, `[[brady-2026-redesigning-algorithms-norms]]`, `[[chen-2023-youtube-subscriptions]]`, `[[eady-2019-political-bubbles]]`, `[[freiling-2025-industry-control-reply]]`, `[[gauthier-2026-x-feed-algorithm]]`, `[[gonzalez-bailon-2023-ideological-segregation]]`, `[[guess-2023-reshares]]`, `[[haroon-2023-youtube-audit]]`, `[[hosseinmardi-2021-radical-content-youtube]]`, `[[huszar-2022-algorithmic-amplification-politics]]`, `[[ibrahim-2026-tiktok-partisan-skew]]`, `[[kleinberg-2023-inconsistent-preferences-engagement]]`, `[[levy-2021-social-media-news-polarization]]`, `[[liu-2025-youtube-filter-bubble]]`, `[[lorenz-spreen-2022-digital-media-democracy]]`, `[[luo-2018-agenda-setting-meta]]`, `[[milli-2025-engagement-divisive-content]]`, `[[nyhan-2023-like-minded-sources]]`, `[[pariser-2011-filter-bubble]]`, `[[stray-2026-prosocial-ranking-challenge]]`, `[[thorp-2024-context-matters]]`.

Companion studies: [[guess-2023-reshares]], [[gonzalez-bailon-2023-ideological-segregation]], [[nyhan-2023-like-minded-sources]].
