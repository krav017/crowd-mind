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
last_checked: 2026-12-27
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "A Facebook field experiment during the 2020 US election."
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
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; Old DOIs equal the doi_or_url of the Freiling and Thorp notes. Bagchi sentence against the arXiv abstract of 2409.18393 (journal reference Science eLetter 26 Sep 2024).", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
librarian_twin_r7: {date: 2026-12-27, changed: "Replication: the objection that the project papers were silent on Meta's emergency changes is now limited to the 2023 papers, since the project's 2026 paper mentions them (its full text opened); deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "The added sentence about the 2026 paper of the project checked in its full text (PMC13418747): match. Fixed in place: pile-ons added to the dependents list. wording_check offline: 0 prose hits", verdict: minor}
r6t_p8: {date: 2026-12-27, changed: "Replication and critique: the four papers are said to share one company, since the feed-algorithm paper covers Instagram as well as Facebook (abstract of 10.1126/science.abp9364 opened at OpenAlex)"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read. OpenAlex abstract of 10.1126/science.abp9364 re-opened: the feed algorithms of Facebook and of Instagram, 2020 US election: match, so one company is exact and one platform was not. Abstract of 10.1126/science.add8424 re-opened: this paper is Facebook only, as Method says. Lead cured. Advisory, not changed: the group meta-2020-election now holds six notes, and the sentence speaks of the four 2023 papers. wording_check offline cross: 0 prose hits; a 7-word check against both abstracts: 0 runs. Pages opened on 2026-12-28 UTC.", verdict: pass}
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
No retraction or correction (OpenAlex flag is false; Crossref `updated-by` is empty, rechecked by the skeptic on 2026-12-13). The companion feed-algorithm paper has two errata; see [[guess-2023-feed-algorithms]]. The four Meta 2020 papers share one collaboration, one company and one election, so they count as one independent source. The company is Meta and not one platform: the feed-algorithm paper covers Instagram as well as Facebook (its abstract, opened at OpenAlex). Three criticisms were found. Wagner's commissioned commentary in Science (doi 10.1126/science.adi2430, record opened via OpenAlex) is titled Independence by permission; only its record was opened, so its argument is not summarized here. A 2025 PNAS letter, [[freiling-2025-industry-control-reply]], objects that the team relied on Meta's internal classifiers, which outsiders cannot audit, and that Meta ran emergency "break glass" ranking changes during the study window that the papers did not mention. It credits [[bagchi-2024-algorithms-curb-misinformation]] with reporting this. The charge of silence is about the 2023 papers. A later paper of the same project, [[bergeron-boutin-2026-untrustworthy-sources-meta]], does mention temporary changes by Meta during its experiment and says the academic authors had not known of them (its full text, opened 2026-12-27). That letter, read as an arXiv abstract, says temporary emergency ranking changes after the election cut misinformation in the control group, which used the algorithmic feed, and that the feed paper did not account for them. A 2024 Science editorial, [[thorp-2024-context-matters]], revisits the papers. A design limit is specific to this study. Only the treated user lost reshares; friends and the wider network kept sharing. The experiment therefore cannot show what would happen if resharing were removed for everyone, which is the real policy question.

## What it changes in the map
Resharing is the main viral channel for political content, so it belongs in any cascade model of a platform. But lower exposure to viral political content did not shift beliefs within 3 months. It also has a cost: people knew less news.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[engagement-ranking]]`; claims: `[[algorithms-drive-polarization]]`, `[[identity-first-sorting-by-feeds]]`; cases: `[[meta-election-studies-2020]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-network-level-feed-effects]]`, `[[review]]`; methods: `[[computational-social-science]]`; other notes: `[[allcott-2024-deactivation-2020-election]]`, `[[freiling-2025-industry-control-reply]]`, `[[thorp-2024-context-matters]]`.

Companion studies: [[guess-2023-feed-algorithms]], [[gonzalez-bailon-2023-ideological-segregation]], [[nyhan-2023-like-minded-sources]]. For cascade structure on Twitter see [[vosoughi-2018-true-false-news]].
