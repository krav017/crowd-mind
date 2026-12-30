---
id: rathje-2025-unfollowing-hyperpartisan-influencers
type: source-note
title: "Unfollowing hyperpartisan social media influencers durably reduces out-party animosity"
authors: ["Rathje, Steve", "Pretus, Clara", "He, James Kunling", "Harjani, Trisha", "Roozenbeek, Jon", "Gray, Kurt", "van der Linden, Sander", "Van Bavel, Jay Joseph"]
year: 2025
venue: "PsyArXiv preprint, version 2"
doi_or_url: 10.31234/osf.io/acbwg_v2
verified: true
verified_via: https://api.crossref.org/works/10.31234/osf.io/acbwg_v2
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
shares_authors_with: [rathje-2021-outgroup-animosity]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: minor
  date: 2026-12-13
  checks:
    - "Record re-fetched at Crossref (8 authors, posted content, version 2 issued 23 August 2025, CC BY 4.0, is-version-of acbwg) and OpenAlex (is_retracted false; serves the version 1 abstract and dates the work 2024). Year 2025 for the version 2 DOI is correct."
    - "Version 2 full text re-opened (https://osf.io/download/uwjsm/). Checked at location: 494 and 1,133 participants, 803 Democrats; 60 and 112 accounts (56 each side), 17 science accounts, placebo accounts such as Walmart; follow-ups at 1, 6 and 11 months and weekly X data from one week before to 12 weeks after (Experiment 2, Procedure); March 2023 to March 2024; compliance 9.11 (7.89 to 10.33); beta = 0.14 (0.05 to 0.24, p = 0.003) and pilot 0.13 (p = 0.025); in-party null and polarization index p = 0.089; feed rating 0.13; durability 0.13 (p = 0.017), 0.14 (p = 0.019), 11 months p = 0.238, non-refollowers p = 0.049; follow treatment 0.15 versus unfollow-only, p = 0.107 versus control."
    - "Abstract inconsistency confirmed in version 2 itself: 1,447 in the abstract, 1,477 in the correlational section. The 23.5% figure is absent from version 2, as the note says."
    - "Retraction and comment search: 23 citing works in OpenAlex screened by title; none is a comment, reply or replication. Still a preprint."
    - "Close wording: one 7-word run with the full text (the behavioural-outcome bullet) was reworded."
  fixes:
    - "The one- and six-month durability results come from a section the authors title 'Exploratory Analysis of Enduring Effects'. The note gave the section name but did not say the analyses were exploratory; now it does. The title word 'durably' rests on exploratory follow-ups."
    - "Behavioural-outcome bullet reworded to remove a 7-word run shared with the text, and the two significant coefficients (0.45 and 0.90) added from the same paragraph; locator given as the full section title."
redteam_fix_r1: {date: 2026-12-26, changed: "Twin of the feed-reranking note: the duration of that experiment is now given as in its preprint (10-day experiment, 7 days of reranking); nothing else changed."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read: one changed phrase. arXiv 2411.14652 version 2 opened: a 10-day experiment, 3 baseline days without intervention, then 7 days with the reranked feed. Its six authors and the eight authors here have no name in common, so 'from a different team' holds. The rest of the note is unchanged since its signed review and was not re-checked. Open point, not part of this fix: the three cards in the dependents line do not cite this note.", verdict: pass}
librarian_twin_r1: {date: 2026-12-27, changed: "shares_authors_with set for rathje-2021 (Rathje, Van Bavel and van der Linden are on both Crossref author lists, opened today) and the unit count stated; deps line lists the two cards and seven frontier files that cite the note"}
skeptic_twin_r1: {date: 2026-12-27, checked: "git diff HEAD read. Crossref author lists of 10.31234/osf.io/acbwg_v2 (8 names) and 10.1073/pnas.2024292118 (3 names) opened: Rathje, Van Bavel and van der Linden on both. The two notes already counted as one unit through the first author, so no count changes (run on HEAD and on the working tree). Deps line matches a grep: moral-outrage does not cite the note; affective-polarization and engagement-ranking do. This closes the open point in the record above.", verdict: pass}
---
## Thesis
Paying X (Twitter) users to unfollow a set of hyperpartisan accounts made them feel warmer toward the other party, and the effect lasted at least six months. Removing a few accounts, rather than quitting the platform, was enough.

## Method
Three studies. A correlational study linked follower lists to survey answers. Experiment 1, a pilot, randomly assigned 494 US users to unfollow 60 hyperpartisan accounts and follow science accounts for a month, or to unfollow placebo accounts such as @Walmart; the authors treat it as largely exploratory. Experiment 2, preregistered, recruited users through targeted X ads and randomly assigned 1,133 analysed participants to unfollow 112 hyperpartisan accounts (56 leaning left, 56 right), to unfollow those and follow 17 science accounts, or to a placebo control, for one month. Incentives were paid for compliance. Follow-up surveys came 1, 6 and 11 months after treatment; X data were collected weekly via the API from one week before to 12 weeks after treatment (Experiment 2, Procedure). The experiment ran from March 2023 to March 2024. Outcomes: feeling thermometers toward each party over the past month, well-being, feelings about one's feed, and NewsGuard quality of news shared and liked. Models: mixed-effects condition-by-time interactions, with standardized betas.

Sources opened on 2026-12-13. Record: Crossref (above): 8 authors, posted content, Center for Open Science, version 2 issued 23 August 2025, CC BY 4.0, is-version-of 10.31234/osf.io/acbwg. OSF API (https://api.osf.io/v2/preprints/acbwg_v1/) shows version 1 posted 3 October 2024. Abstract: OpenAlex, https://api.openalex.org/works/doi:10.31234/osf.io/acbwg_v2 (is_retracted false; OpenAlex dates the work 2024). Full text of version 2: https://osf.io/download/uwjsm/ (UnfollowPreprint.pdf, the primary file listed at https://api.osf.io/v2/files/68aa293fa032e35f57bcf42e/). Year correction: the brief said 2024, which is version 1; the DOI given is version 2, dated 2025 in Crossref, so the note uses 2025.

## Key findings
From the version 2 full text, with locations.
- Compliance in Experiment 2: the unfollow groups followed 9.11 fewer hyperpartisan accounts on average than control during the treatment month (95% CI 7.89 to 10.33) (Experiment 2, Compliance). In the pilot the gap was under one account (Experiment 1, Compliance).
- Out-party feeling, Experiment 2: warmer in the unfollow groups than control, beta = 0.14 (95% CI 0.05 to 0.24, p = 0.003). The pilot found beta = 0.13 (p = 0.025) (Experiment 2, main outcomes; Experiment 1, Results).
- Durability, from analyses the authors label exploratory: beta = 0.13 at one month (p = 0.017) and 0.14 at six months (p = 0.019) after treatment ended; not significant at 11 months (p = 0.238). An exploratory subset analysis of people who did not re-follow found an effect at 11 months, p = 0.049 (Exploratory Analysis of Enduring Effects).
- In-party feeling did not change; the polarization index (in-party minus out-party) was not significant in Experiment 2 (p = 0.089) (Experiment 2, main outcomes).
- The unfollow groups rated their feeds more positively (beta = 0.13) and reported seeing less political content, less news and fewer politicians; some of these reports persisted at 11 months (Effects on Information Diet).
- NewsGuard scores of the news accounts people reposted (beta = 0.45) and liked (beta = 0.90) went up; scores of the news links they posted or liked did not change significantly (Impact of Unfollowing on Pre-Registered Behavioral Outcomes).
- No drop in self-reported use, likes or posts (Exploratory Analysis of Long-Term Changes).
- Following science accounts raised well-being relative to unfollowing alone (beta = 0.15), but not relative to control (p = 0.107) (Impact of Follow Treatment).
- Mediation through out-party meta-perceptions is reported in an appendix not opened (Discussion).
- The 23.5% improvement in out-party feeling appears in the abstract OpenAlex serves (version 1 wording). The version 2 abstract and text do not state it, so it is not verified against the current version.

## Replication and critique
Preprint, not peer reviewed as of 2026-12-13. No retraction. Among 23 citing works in OpenAlex, none has a title marking it as a comment, reply or replication (searched 2026-12-13). Experiment 2 is the preregistered replication of the pilot, by the same team; there is no independent replication.

Limits. Participants were recruited through ads aimed at followers of partisan accounts and skewed Democrat (803 of 1,133); heavy users. Incentives were paid. Outcomes are self-reported feelings over the past month, and the polarization gap did not move significantly. The durable effect fades by 11 months except in a self-selected subset who chose not to re-follow. The study ran during large platform changes after Elon Musk's purchase, which the authors analyse separately. A small inconsistency: the abstract gives the correlational sample as 1,447, while the text gives 1,477. Steve Rathje, Jay Van Bavel and Sander van der Linden also wrote [[rathje-2021-outgroup-animosity]]; the data differ, but the two count as one independent unit.

It changes the social graph, not the ranking. It removes whole accounts at one strength, so it is not a test of ranked demotion of hostile posts or of dose.

## What it changes in the map
It is a field experiment, months long, showing that cutting exposure to a small set of hyperpartisan accounts warms feelings toward the other side. That supports the view that specific content sources, not social media as a whole, carry the polarizing load. It sits beside [[piccardi-2025-feed-reranking]] (a 10-day experiment with 7 days of reranking) as a second design pointing the same way, from a different team.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[affective-polarization]]`, `[[engagement-ranking]]`; claims: `[[algorithms-drive-polarization]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-hostile-content-dose]]`, `[[hypothesis-network-level-feed-effects]]`, `[[hypothesis-science-trust-fall-is-partisan]]`, `[[hypothesis-superspreader-supply-substitution]]`, `[[review]]`; methods: `[[computational-social-science]]`; other notes: `[[piccardi-2025-feed-reranking]]`.
