---
id: kyrychenko-2024-social-identity-ukraine
type: source-note
title: "Social identity correlates of social media engagement before and after the 2022 Russian invasion of Ukraine"
authors: ["Kyrychenko, Yara", "Brik, Tymofii", "van der Linden, Sander", "Roozenbeek, Jon"]
year: 2024
venue: "Nature Communications, 15(1), 8127"
doi_or_url: 10.1038/s41467-024-52179-8
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41467-024-52179-8
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: cambridge-sdml
shares_authors_with: [rathje-2021-outgroup-animosity]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "record and abstract re-fetched at OpenAlex; 1.6 million and 149 thousand are in the abstract; the shared co-author with rathje-2021 is confirmed"
librarian_wording_p8: {date: 2026-12-20, runs: 4, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-26'
  agent: librarian
  triage: 'phase 8 step 3, second countersign of us-elite-outparty-posts-draw-more-engagement: the claim counts 2 supporting units and the validator counted 3, because the shared author was recorded in the note text only.'
  opened:
  - 'https://api.crossref.org/works/10.1038/s41467-024-52179-8 (200): author list read; Kyrychenko, Brik, van der Linden (ORCID 0000-0002-0269-1744), Roozenbeek.'
  - 'https://api.crossref.org/works/10.1073/pnas.2024292118 (200): author list read; Rathje, Van Bavel, van der Linden (same ORCID).'
  - 'https://api.crossref.org/works/10.1073/pnas.2512765122 (200): author list read; Marks, Kyrychenko, Gärdebo, Roozenbeek. No author in common with the 2021 paper; the link to it runs through this note.'
  changed:
  - 'Frontmatter: shares_authors_with set to rathje-2021-outgroup-animosity (one shared author, Sander van der Linden, confirmed on two Crossref records). Body unchanged; Replication and critique already says the two papers share a co-author.'
  effect: 'Validator unit counts recomputed over every claim and card before and after: one change, supporting units of us-elite-outparty-posts-draw-more-engagement 3 to 2. No solid grade is touched.'
  status_change: 'none. The note was already draft; the skeptic re-sign it owes now also covers this field.'
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full fresh review; git diff ebc3b01 read line by line. shares_authors_with: three Crossref records opened; Sander van der Linden carries the same ORCID on this paper and on rathje-2021; Marks and colleagues 2025 have no author in common with the 2021 paper. The four reworded passages compared with the abstract: 1.6 million posts, 149 thousand tweets, direction, comparison groups and hedges kept. No run of 7 or more words shared with the abstract.", verdict: pass}
---
## Thesis
In Ukraine, mentions of the out-group went with engagement before the 2022 invasion. After it, posts expressing solidarity with the in-group drew more engagement than hostile ones.

## Method
Observational study of Ukrainian social media. The data have two parts: 1.6 million Facebook and Twitter posts taken from the pages of Ukrainian news sources, and a geolocated sample of Ukrainian tweets, 149 thousand in all. Posts were scored for mentions of group identity, for out-group hostility and for in-group solidarity. The scores were related to engagement (likes, shares and other reactions) in the periods before the 2022 invasion and after it. Record and abstract opened at OpenAlex; record also at Crossref. The abstract gives no effect sizes and does not mention preregistration.

## Key findings
- Before the invasion, out-group mentions in news-page posts generally had a stronger association with engagement than did moral-emotional, positive or negative language.
- After the invasion, identity mentions were less strongly associated with engagement.
- After the invasion, in-group solidarity posts were strongly related to engagement and out-group hostility posts showed smaller associations.
- The pattern held in both the news and the non-news data.

## Replication and critique
No retraction (OpenAlex, Crossref). The pre-invasion result is a non-US repeat of the main finding of [[rathje-2021-outgroup-animosity]], with engagement per post as the outcome. It is not independent: the two papers share a co-author. The abstract does not say the study was preregistered. The post-invasion reversal is echoed in the US by [[marks-2025-ingroup-solidarity-crises]], from the same group. The authors state that the results are correlational. The out-group here before 2022 is partly a foreign state, not a domestic party, so the match to partisan animosity is loose.

## What it changes in the map
First per-post, non-US evidence for the out-group edge in the library, with a clear boundary: under acute external threat the edge passes to in-group solidarity. Because of the lab overlap it cannot serve as the independent non-US confirmation the claim needs.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[affective-polarization]]`, `[[virality-drivers]]`; claims: `[[moral-outgroup-content-spreads-further]]`, `[[us-elite-outparty-posts-draw-more-engagement]]`; other notes: `[[marks-2025-ingroup-solidarity-crises]]`, `[[martin-gutierrez-2024-in-party-love]]`.

Out-group animosity and engagement. In-group solidarity under threat. Social identity online.
