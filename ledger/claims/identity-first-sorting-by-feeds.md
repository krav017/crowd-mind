---
id: identity-first-sorting-by-feeds
type: claim
claim: "Recommendation feeds sort people by identity first and information second"
grade: hypothesis
supporting: [milli-2025-engagement-divisive-content, rathje-2021-outgroup-animosity, huszar-2022-algorithmic-amplification-politics, gonzalez-bailon-2023-ideological-segregation, piccardi-2025-feed-reranking, brady-2017-moral-contagion, brady-2023-algorithm-mediated-social-learning, yu-2024-partisanship-social-media, brady-2025-moral-contagion-replication, brady-2026-redesigning-algorithms-norms, gauthier-2026-x-feed-algorithm]
opposing: [chen-2023-youtube-subscriptions, guess-2023-feed-algorithms, nyhan-2023-like-minded-sources, guess-2023-reshares, hosseinmardi-2021-radical-content-youtube]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; two changed sentences. First sentence now scoped to the library (no study in the library tests the claim as stated): a narrower statement than before, and no note read today contradicts it. New Freiling sentence against the freiling-2025 note (Method; Key findings): published letter, Meta's own classifiers, emergency ranking changes during the study window, argument and not new data: match; the caveat is the same one the parent claim algorithms-drive-polarization carries. Lists: 11 slugs exist, all verified true (gonzalez-bailon-2023, guess-2023-feed-algorithms and guess-2023-reshares read draft pending the g-k signatures). The three Meta notes in opposing are one unit (meta-2020-election), as the body says. Grade hypothesis unchanged since 2026-12-13 and still fits: no direct test in the library, and the file names one. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: hypothesis, reason: "seed grade from the build brief"}
skeptic_fix_r6:
  date: 2026-12-20
  agent: skeptic
  trigger: "work/gate5/r6-fixlist.md item 8: 'Identity came first and the feed followed' states a causal order the chen-2023 paper disclaims."
  changes:
    - "Why this grade, counter-evidence paragraph. Old: extremist viewing sat with people who already held resentful views and subscribed; identity came first and the feed followed. New: hostile sexism measured in 2018 went with time on alternative and extremist channels (chen-2023 note, Key findings; Results, Correlates of exposure); subscribers to the channel on screen made 54.7% of extremist-channel views (Results, Fig. 1); rabbit-hole events reached 3.0% of participants (Results, Recommendations and YouTube rabbit holes); the order fits but is not shown, because the authors make no causal claim (Discussion, limitation 2)."
    - "'resentful views' dropped: the note records that racial resentment is not a significant predictor once hostile sexism is in the model (Key findings, Fig. 3)."
    - "Boundary conditions: 'Marks et al. 2025, OpenAlex URL, no note in the library' replaced by a link to [[marks-2025-ingroup-solidarity-crises]], a verified note for the same DOI (10.1073/pnas.2512765122). Mechanical: the note exists."
  grade_effect: "none. hypothesis stands; the paper stays in opposing as the strongest evidence that YouTube sorting in 2020 ran through subscriptions and outside links."
  status_change: "verified to draft; reviewer_agent cleared for a librarian countersign."
countersign_r6:
  date: 2026-12-20
  agent: librarian
  checked:
    - "chen-2023 paragraph against the chen-2023-youtube-subscriptions note and the full text (PMC10468121 through NCBI efetch, re-opened 2026-12-20): 1,181 tracked in 2020; hostile sexism of 2018 goes with time on alternative and extremist channels, racial resentment not significant once hostile sexism is in the model (Results, Correlates of exposure); 54.7% of extremist-channel views by subscribers to the channel on screen (Fig. 1); rabbit-hole events for 3.0% of participants (Recommendations and YouTube rabbit holes); no causal claim, recommender may have acted before the 2019 change (Discussion, limitation 2). Number, scope, direction and locators all match."
    - "Boundary line: marks-2025-ingroup-solidarity-crises exists, verified, DOI 10.1073/pnas.2512765122; preregistered, 62,118 posts, solidarity led after the July 2024 crises (note, Method and Key findings)."
    - "Lists: 7 supporting and 4 opposing notes, all verified true with status verified."
    - "Grade hypothesis: allowed; no source tests the claim as stated, and a proposed test is given."
    - "Wording: no 7-token run shared between the body or skeptic_fix_r6 and the OpenAlex abstracts of the cited notes, or the chen-2023 full text (script check)."
    - "Frontmatter loads with no duplicate keys."
  verdict: "signed; status verified"
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0124 block (L-B downstream, optional caveat; twin of the Meta-null line in algorithms-drive-polarization)'
  opened:
  - 'library/frontier-2020s/freiling-2025-industry-control-reply.md, read in full (verified: true).'
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2522924122 (200): abstract rebuilt; is_retracted false.'
  changes:
  - 'Why this grade, counter-evidence paragraph: one caveat sentence added after the Meta 2020 null.'
  lists: unchanged; the letter is in neither list.
  grade_effect: none; the grade is unchanged.
  twins: Twin of the Meta-null caveat in ledger/claims/algorithms-drive-polarization.md.
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
  pass_2:
    date: 2026-12-20
    triage:
    - 'absence-triage-T3: T3-18 (A1092), wording only'
    changes:
    - 'Why this grade, first sentence: the universal absence line is scoped to the library.'
    lists: unchanged.
    grade_effect: none; hypothesis stands.
carryback_p8: {date: 2026-12-27, added: [yu-2024-partisanship-social-media, brady-2025-moral-contagion-replication, brady-2026-redesigning-algorithms-norms, gauthier-2026-x-feed-algorithm, hosseinmardi-2021-radical-content-youtube, bagchi-2024-algorithms-curb-misinformation, stray-2026-prosocial-ranking-challenge], thin_lines_changed: 1}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; yu-2024, brady-2025 (1.13, 1.06 to 1.20, 27 studies, five labs), brady-2026, gauthier-2026 (3.7 points, 0.12 standard deviations), hosseinmardi-2021, stray-2026 (0.03) and bagchi-2024 match. No study compares the two kinds of sorting: tried by library grep, holds. Hypothesis with a proposed test, right. The body gives no unit total; by author lists the supporting side is fewer than its 11 notes (rathje-2021 shares two authors with brady-2025; Brady is on four of the listed papers). Advisory, not a fail: levy-2021 and bakshy-2015 bear on ranking against own choice on Facebook, are carried by the sibling cards, and could be named here. wording_check --offline --cross: 0 prose hits.", verdict: pass}
---
## Why this grade
No study in the library tests the claim as stated. No source compares sorting by identity with sorting by information on the same users. The evidence is nearby, and it points both ways.

Feeds do select on identity signals. [[rathje-2021-outgroup-animosity]] analysed 2,730,215 posts. Each out-group term raised the odds of a share by 67%, more than emotional or moral wording. A different team, in a preregistered project on United States politicians, also found that attacks on the other party were liked and shared more than praise of the own party ([[yu-2024-partisanship-social-media]]). [[brady-2017-moral-contagion]] found a similar boost that worked mostly inside one camp. That model is disputed: [[burton-2021-reconsidering-moral-contagion]] reports that it predicts no better than a nonsense model. The original lab replied with a preregistered repeat and a pool of 27 studies from five labs: a rate ratio of 1.13 (1.06 to 1.20), and a model that beat the nonsense ones ([[brady-2025-moral-contagion-replication]]). No third party has settled it. [[milli-2025-engagement-divisive-content]], a preregistered audit, found that Twitter's engagement ranking pushed up out-group-hostile posts that users did not prefer. [[huszar-2022-algorithmic-amplification-politics]] used a control group of nearly 2 million accounts and showed that ranking changes the political mix. On Bluesky, a feed ranked by engagement and built by researchers served more posts about groups, and more moral and toxic ones, than a newest-first feed; people did not clearly engage with such posts more ([[brady-2026-redesigning-algorithms-norms]]). [[gonzalez-bailon-2023-ideological-segregation]] found that segregation of news audiences on Facebook rises from potential exposure to ranked exposure to engagement. [[piccardi-2025-feed-reranking]] showed that reranking hostile posts moves feelings toward the other party by about 2 points on a 100-point scale. A longer test on three platforms, a preprint with overlapping authors, found a small shift: 0.03 standard deviations on its index ([[stray-2026-prosocial-ranking-challenge]]). [[brady-2023-algorithm-mediated-social-learning]] gives a mechanism but no data.

The nearest test of who follows whom is [[gauthier-2026-x-feed-algorithm]], a preregistered experiment on X in 2023. People moved onto the ranked feed became 3.7 points more likely to follow conservative accounts, and kept following them. Their views on issues moved to the right by 0.12 standard deviations. Switching the ranked feed off had no comparable effect. Feelings toward the parties and party identity did not move. These were existing users, and the study does not set identity against topic or source quality.

The counter-evidence is strong. [[chen-2023-youtube-subscriptions]] tracked 1,181 people on YouTube in 2020. Time on alternative and extremist channels went with hostile sexism measured in 2018 (note, Key findings; Results, Correlates of exposure). People subscribed to the channel on screen made 54.7% of extremist-channel views (Results, Fig. 1), and rabbit-hole events reached only 3.0% of participants (Results, Recommendations and YouTube rabbit holes). This fits a path from prior attitude to feed, but it does not establish one: the authors make no causal claim, since YouTube's recommender could have influenced these people in the years before its 2019 redesign (Discussion, limitation 2). A second panel of YouTube viewers from another team found no evidence that recommendations systematically cause far-right viewing ([[hosseinmardi-2021-radical-content-youtube]]). The Meta 2020 experiments removed ranking or reshares for three months, or cut like-minded content by about a third during the campaign. Attitudes did not move: [[guess-2023-feed-algorithms]], [[guess-2023-reshares]], [[nyhan-2023-like-minded-sources]]. These papers share one collaboration, one platform and one election, so they count as one independent source. Science has published two errata to the ranking paper; their text was not read here. A published letter objects that they relied on Meta's own classifiers and that Meta changed its ranking in an emergency during the study window, so the null may not describe the usual feed ([[freiling-2025-industry-control-reply]], Key findings; argument, not new data). An earlier critique of the ranking experiment reports that those changes cut misinformation in its comparison group ([[bagchi-2024-algorithms-curb-misinformation]]; a letter and preprint, answered by the original team). Huszar also found no extra amplification of the political extremes.

Boundary conditions. Rathje studied elite accounts only, and so did the 2024 study of politicians. A later preregistered study found that in-group solidarity, not hostility, led engagement after the party crises of July 2024 ([[marks-2025-ingroup-solidarity-crises]]). Amplified exposure is not the same as sorted people. The book [[bail-2021-social-media-prism]] is not counted, because its argument was not confirmed on an opened page.

## What would change the grade
Proposed test. Create or recruit at least 2,000 new accounts with no follow history. Randomize them to an engagement-ranked feed or a chronological feed for three months. Record, week by week, how exposure and follow graphs cluster by identity markers (party, group terms) and by information markers (topic, source quality). The X experiment above did part of this, for existing users and for political follows only; the comparison of the two kinds of clustering is still missing.

- Supports the claim: under engagement ranking, identity clustering appears earlier and grows faster than topic or quality clustering, and more than in the chronological arm.
- Refutes the claim: the two arms cluster alike, or clustering tracks the user's own follows and searches. That would match [[chen-2023-youtube-subscriptions]].
- One preregistered study of this kind would move the grade to `contested`. Two independent ones would be needed for `solid`.
