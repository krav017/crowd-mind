---
id: moral-outgroup-content-spreads-further
type: claim
claim: Moral-emotional and outgroup-hostile content spreads further online
grade: contested
supporting: [brady-2017-moral-contagion, brady-2025-moral-contagion-replication, rathje-2021-outgroup-animosity, yu-2024-partisanship-social-media, milli-2025-engagement-divisive-content, candia-2026-moral-saturation, klinger-2023-campaigns-uglier]
opposing: [burton-2021-reconsidering-moral-contagion, candia-2026-moral-saturation, martin-gutierrez-2024-in-party-love, marks-2025-ingroup-solidarity-crises, kyrychenko-2024-social-identity-ukraine, kasper-2025-ingroup-outgroup-sharing, rebasso-2026-moral-content-selection, brady-2026-redesigning-algorithms-norms]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "Second-key review. The moral-emotional half has only a same-lab replication, and an independent re-analysis contradicts it on the same test with no adjudication. The out-group half holds for US political elites but a Spanish Twitter study, opened in review, reports the opposite. The claim joins both halves, so the lower grade stands."}
skeptic_fix_r6:
  date: 2026-12-20
  agent: skeptic
  trigger: "work/gate5/r6-fixlist.md item 9: the file leaned on 'preregistered' for yu-2024. The yu-2024 note (Replication and critique; librarian fix of 2026-12-19) records that the engagement test was a registered open question, RQ1, with no predicted direction (pp. 806-807; OSF hn2f5), and that the registered supply hypothesis H1 was rejected (pp. 805, 813)."
  changes:
    - "Out-group half paragraph. Old: Yu 2024 'is a preregistered study'. New: a preregistered project whose engagement comparison was RQ1, an open question with no predicted direction (pp. 806-807); H1 on supply rejected (pp. 805, 813); the engagement result is a registered analysis, not a confirmed prediction."
    - "Why not solid. Old: 'two preregistered studies'. New: preregistered work from more than one team, with the RQ1 status of the Yu engagement test stated."
    - "Narrow-version line in What would change the grade. Old: 'the preregistered yu-2024'. New: yu-2024 with its engagement test named as a registered open question (RQ1, pp. 806-807)."
    - "Against the out-group half: 'Martin-Gutierrez and colleagues ..., no note yet' replaced by a link to [[martin-gutierrez-2024-in-party-love]], a verified note for the same DOI (10.1038/s41598-024-65688-9). Mechanical: the note exists, as the New search paragraph already says."
  grade_effect: "none. contested stands; the change removes a strength the file had claimed for one supporting source."
  status_change: "verified to draft; reviewer_agent cleared for a librarian countersign."
countersign_r6:
  date: 2026-12-20
  agent: librarian
  checked:
    - "All four skeptic_fix_r6 changes hold. The yu-2024 note (Replication and critique) records RQ1 as an open registered question with no direction (pp. 806-807; OSF hn2f5) and H1 rejected (pp. 805, 813); the three edited sentences say that. martin-gutierrez-2024-in-party-love exists, verified, DOI 10.1038/s41598-024-65688-9."
    - "Lists: all 8 notes verified true with status verified. Grade contested: allowed."
    - "Wording: no 7-token run shared with the OpenAlex abstracts of the cited notes (script check)."
  withheld:
    - line: "It is the only non-US test opened, and it points the other way."
      location: "Why this grade, paragraph 'Against the out-group half', last sentence (body line 35)."
      problem: "Wrong against the library and against this file's own New search paragraph. klinger-2023-campaigns-uglier (verified) finds more engagement for negative campaigning by parties in 12 European countries, and kyrychenko-2024-social-identity-ukraine (verified) finds an out-group edge in Ukraine before the 2022 invasion and an in-group edge after it. The New search paragraph already says non-US evidence is mixed."
      fix: "Replace with: It is one of three non-US tests in the library and the only one that points the other way. [[klinger-2023-campaigns-uglier]] found more engagement for attacks on opponents in party posts from 12 European countries, and [[kyrychenko-2024-social-identity-ukraine]], linked to the Rathje group, found an out-group edge in Ukraine before the 2022 invasion that gave way to in-group solidarity after it."
    - line: "The out-group result is confirmed only for US political elites, and the one test opened from another country disagrees."
      location: "Why this grade, paragraph 'Why not solid', fourth sentence (body line 43)."
      problem: "Same error: three non-US tests are in the library and linked in this file, and they do not all disagree."
      fix: "Replace with: The out-group result per post is confirmed only for US political elites; the three non-US tests in the library are mixed (one agrees, one disagrees, one agrees before a crisis and reverses after it)."
  verdict: "withheld; status stays draft"
skeptic_fix_r6b:
  date: 2026-12-20
  agent: skeptic
  trigger: "countersign_r6 withheld two sentences as false against the library: klinger-2023-campaigns-uglier and kyrychenko-2024-social-identity-ukraine are verified non-US tests linked in this file."
  checked: "Both notes opened. klinger-2023: 14,293 Facebook posts by parties in 12 countries, 2014 and 2019 EP campaigns; negative campaigning drew more engagement than other posts; team independent of the US studies; comparison is with all other posts, not in-party praise; no preregistration in the abstract. kyrychenko-2024: authors Kyrychenko, Brik, van der Linden, Roozenbeek; van der Linden is a co-author of rathje-2021, and the note says the two are not independent; out-group mentions led engagement before the 2022 invasion, in-group solidarity after; out-group partly a foreign state. Both OpenAlex abstracts re-fetched 2026-12-20 and agree with the notes."
  changes:
    - "Against the out-group half, last sentence. Old: the Spanish study was called the only non-US test opened, pointing the other way. New: one of three non-US tests and the only one pointing the other way, then one sentence on Klinger 2023 (independent team, same sign, attacks against all other posts) and two on Kyrychenko 2024 (edge before the invasion, reversed after; shares a co-author with Rathje 2021; out-group partly a foreign state). The librarian's suggested wording was checked against both notes and tightened to state the Klinger comparison group and the Kyrychenko co-author link."
    - "Why not solid, fourth sentence. Old: the out-group result confirmed only for US elites, with the one non-US test disagreeing. New: independent confirmation against in-group posts exists only for US political elites; the three non-US tests are mixed (Klinger agrees against all other posts; Martin-Gutierrez disagrees on a community measure; Kyrychenko agrees before a crisis and reverses after)."
    - "New search paragraph. Old: Marks 2025 and Kyrychenko 2024 both share co-authors with the Rathje group. New: Kyrychenko 2024 shares a co-author with Rathje 2021, and Marks 2025 shares two authors with Kyrychenko 2024. Mechanical: Marks 2025 has no author in common with Rathje 2021 itself (author lists in the three notes)."
    - "Lists. klinger-2023-campaigns-uglier added to supporting and martin-gutierrez-2024-in-party-love added to opposing: both are cited in the body on those sides and both notes are verified."
  grade_effect: "none. contested stands. Klinger adds non-US support of the same sign, but it is not preregistered, does not compare attacks with in-party praise, and is offset by Martin-Gutierrez; the moral-emotional half is unchanged (only a same-lab replication, and an independent re-analysis against it that nobody has settled)."
  status_change: "stays draft; reviewer_agent empty for a librarian countersign."
countersign_r6b:
  date: 2026-12-20
  agent: librarian
  checked:
    - "Against the out-group half: the new sentences match klinger-2023-campaigns-uglier (12 countries; attacks on opponents drew more engagement than other posts; independent team; comparison with all other posts, not in-party praise) and kyrychenko-2024-social-identity-ukraine (out-group edge in news-page posts before the 2022 invasion, in-group solidarity edge after; shares van der Linden with rathje-2021; out-group partly a foreign state). The Spanish sentence matches martin-gutierrez-2024-in-party-love. No other per-post non-US out-group test found in library/ (grep), so 'three non-US tests in the library' holds."
    - "Why not solid: the mixed three-way summary matches the three notes. New search: Kyrychenko 2024 shares one author with Rathje 2021 (van der Linden); Marks 2025 shares two with Kyrychenko 2024 (Kyrychenko, Roozenbeek) and none with Rathje 2021. Author lists in the notes agree."
    - "Lists: klinger-2023 in supporting and martin-gutierrez-2024 in opposing match their use in the body; all 9 listed notes and the 4 linked only in the body (marks-2025, kyrychenko-2024, kasper-2025, rebasso-2026) are verified true with status verified. Spot-checked numbers (67%, 2,730,215; 1,195,844 and 564; N = 849,266, 27 studies, 5 labs, 1.13 with 1.06 to 1.20; 1,621,147; about 20%) against the notes."
    - "Grade contested: justified. Klinger adds same-sign non-US support but is not preregistered and does not test attacks against in-party praise; Martin-Gutierrez cuts the other way; the moral-emotional half still has only a same-lab replication against an unsettled independent re-analysis."
    - "Run check: abstracts re-fetched 2026-12-20 (OpenAlex for 12 DOIs; PubMed 34112981 for burton-2021; publisher page for candia-2026, which has no OpenAlex abstract). Script check over the whole file, frontmatter included: no run of 7 or more tokens shared with any of them."
  verdict: "signed; status verified"
carryback_p8: {date: 2026-12-27, added: [brady-2026-redesigning-algorithms-norms, marks-2025-ingroup-solidarity-crises, kyrychenko-2024-social-identity-ukraine, kasper-2025-ingroup-outgroup-sharing, rebasso-2026-moral-content-selection], thin_lines_changed: 3}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All cited notes opened, with their Replication and critique sections, and robertson-2023, berger-2012 and goldenberg-2020. The Wang and Inbar abstract (10.1037/xge0001247) opened at OpenAlex: matches. Units, recounted from author lists: 5 for (Brady with Rathje; Yu; Milli; Candia in part; Klinger), 6 against, with brady-2026 and candia-2026 sharing Kteily. Real evidence on both sides; contested stands. Sibling cards moral-outrage and virality-drivers agree. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["the absence line on causal effects had no scope, and the library holds a randomized headline test with clicks as the outcome; the line is now scoped and names it"]}
---
## Why this grade

The claim joins two halves. One has consistent evidence in a narrow form, for US political elites. The other has real evidence on both sides. The joined claim takes the lower grade.

All of this is about an association: among political posts, these kinds of wording go with more shares and engagement. No source cited here shows that such wording causes sharing. In randomized headline tests on one news site, negative words raised clicks, which are not shares ([[robertson-2023-negativity-news]]).

Out-group half. [[rathje-2021-outgroup-animosity]] analysed 2,730,215 posts. Each extra out-group term raised the odds of a share by 67%. [[yu-2024-partisanship-social-media]] comes from a different team with a different classifier: 1,195,844 tweets from 564 US politicians. Attacks on the other party drew more likes and shares than praise of one's own. The project was preregistered, but the engagement comparison was a registered research question, RQ1, that set no expected direction (pp. 806-807), while the registered supply hypothesis H1, that politicians post more attacks than praise, was rejected (pp. 805, 813) (yu-2024 note, Replication and critique). So the engagement result is a registered analysis, not a confirmed prediction. [[milli-2025-engagement-divisive-content]], a third team, found in a preregistered audit that engagement ranking amplified out-group hostile posts. That audit measures what ranking shows, not what users share.

Against the out-group half. A preregistered 2025 study of 62,118 posts by 484 partisan accounts ([[marks-2025-ingroup-solidarity-crises]]) set a limit. Out-group hostility usually led, but in-group solidarity led after each party's crisis in July 2024. A 2024 study of Spanish Twitter over four election campaigns from 2015 to 2019 ([[martin-gutierrez-2024-in-party-love]]) reports the reverse pattern. Communities sharing in-party content were retweeted efficiently. Communities marked by out-party hostility were not. Its measure is retweet efficiency of communities, not shares per post, so it is not a direct replication failure. It is one of three non-US tests in the library and the only one that points the other way. [[klinger-2023-campaigns-uglier]], a team independent of the US studies, found that party posts attacking opponents drew more engagement than other posts across 12 European countries; it compares attacks with all other posts, not with in-party praise. [[kyrychenko-2024-social-identity-ukraine]] found an out-group edge in Ukrainian news-page posts before the 2022 invasion and an in-group solidarity edge after it. It shares a co-author with [[rathje-2021-outgroup-animosity]], so it is not an independent voice, and its out-group was partly a foreign state.

Moral-emotional half. [[brady-2017-moral-contagion]] reported about 20% more diffusion per moral-emotional word. [[brady-2025-moral-contagion-replication]] is a preregistered replication, N = 849,266, plus a meta-analysis of 27 studies from 5 labs. The pooled ratio is 1.13, interval 1.06 to 1.20. Both papers come from the original lab. Outside that lab, the brady-2017 note records Wang and Inbar 2022 (doi 10.1037/xge0001247, abstract re-opened on 2026-12-27, no note, so no weight on the grade): tweets by US political elites with moral rhetoric spread further, but only negative moral language carried the gain. [[candia-2026-moral-saturation]], another team with 1,621,147 observations on three platforms, found moral relevance went with more engagement in every dataset. It scores moral content with word embeddings, not moral-emotional word counts, so it tests a neighbouring claim. It is a single new study.

Against the moral-emotional half. [[burton-2021-reconsidering-moral-contagion]], an independent team, found the moral contagion model predicted sharing no better than a nonsense model. The original lab reports the opposite in 2025. No third party has settled it. [[candia-2026-moral-saturation]] found that dense moral wording goes with less engagement, so more moral words do not keep adding reach. In a registered report with 2,000 Bluesky users, an engagement-ranked feed served more moral outrage than a time-ordered one, but its users were not detectably more likely to engage with moral or intergroup posts ([[brady-2026-redesigning-algorithms-norms]]; its supplement holds one small exception for intergroup posts).

Independence. Brady and Rathje share a lab and count as one voice. Yu, Milli, Candia and Klinger are four other teams with their own data and methods. One link remains: Kteily, an author of the Candia paper, is also an author of [[brady-2026-redesigning-algorithms-norms]], so Candia is not fully outside the Brady network.

Why not solid. The rule is met on paper: independent teams, one meta-analysis, and preregistered work from more than one team (in Yu 2024 the engagement test was a registered open question, not a registered prediction). But the only replication held here of the moral-emotional result is by the lab that produced it, and the one outside re-analysis of that model held here disagrees. Independent confirmation that out-group posts beat in-group posts exists only for US political elites. The three non-US tests in the library are mixed: Klinger agrees, against all other posts rather than in-party praise; Martin-Gutierrez disagrees, on a community-level measure; Kyrychenko, linked to the Rathje group, agrees before a crisis and reverses after it. Real evidence on both sides is contested.

Known limits. All evidence on what spreads is observational; the experiments listed here test choices, stated intentions or feeds. Most samples are US political accounts on Twitter.

New search, 2026-12-13. Six notes were added and passed review. The Spanish study now has a note: [[martin-gutierrez-2024-in-party-love]]. [[marks-2025-ingroup-solidarity-crises]] and [[kyrychenko-2024-social-identity-ukraine]] show the out-group edge gives way to in-group solidarity under threat. Both are linked to the Rathje group: Kyrychenko 2024 shares a co-author with Rathje 2021, and Marks 2025 shares two authors with Kyrychenko 2024. [[klinger-2023-campaigns-uglier]] finds more engagement for negative campaigning in 12 European countries, so non-US evidence is mixed. [[kasper-2025-ingroup-outgroup-sharing]] and [[rebasso-2026-moral-content-selection]] find that typical users do not prefer out-group-hostile or moral-emotional content in choice tasks. Both measure what people say or pick, not sharing on a platform. The joined claim stays contested.

Narrow version, lowered to contested at second-key review: [[us-elite-outparty-posts-draw-more-engagement]]

## What would change the grade

Up to solid:
- An independent rerun of the nonsense-model test on the 27 pooled datasets that sides with the 2025 replication.
- A preregistered test of the out-group edge outside the United States, with shares per post as the outcome, that finds the same sign.
- A field experiment that randomises moral or out-group wording and finds a gain in sharing.

Down to dead:
- The independent rerun sides with Burton and colleagues, and non-US tests keep finding no out-group edge.
- Evidence that the edge comes only from ranking systems and vanishes in chronological feeds.

A narrower claim has more behind it: "Among US political elites, posts attacking the other party draw more engagement than posts praising one's own." It rests on [[rathje-2021-outgroup-animosity]] and [[yu-2024-partisanship-social-media]], whose engagement test was a registered open question, RQ1, with no expected direction (pp. 806-807). It has its own claim file, [[us-elite-outparty-posts-draw-more-engagement]], graded contested.
