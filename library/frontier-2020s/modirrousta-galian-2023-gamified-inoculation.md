---
id: modirrousta-galian-2023-gamified-inoculation
type: source-note
title: "Gamified inoculation interventions do not improve discrimination between true and fake news: Reanalyzing existing research with receiver operating characteristic analysis"
authors: ["Modirrousta-Galian, Ariana", "Higham, Philip A."]
year: 2023
venue: "Journal of Experimental Psychology: General"
doi_or_url: 10.1037/xge0001395
verified: true
verified_via: https://api.openalex.org/works/doi:10.1037/xge0001395
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: critique
independence_group: southampton-higham-sdt
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
librarian_twin_r7: {date: 2026-12-27, changed: "Replication: the outside preprint by Sun and colleagues (2025), which lands close to this paper, added from its abstract without weight; the line that no independent party had looked is corrected; deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Abstract of Sun and colleagues 2025 opened at OpenAlex: 30 experiments, N = 30,530, no gain in discrimination, stricter answers, a later gain; match. higham-2024 records it too. wording_check offline: 0 prose hits", verdict: pass}
o3_p8: {date: 2026-12-27, added: [den-elzen-2026-bad-news-youth, sun-2025-prebunking-ipd-network-meta], changed: "Replication: the registered Dutch trial of Bad News added as the first large outside test of one of the two games; the preprint linked to its note and restated from the full text (post-test base, inoculation arm size, ability and criterion with intervals; the multi-phase base and the reading of the 3 and 4 week rows; overlap not confirmed); What it changes: the opening line narrowed to what this paper was first to argue, with the fresh outside sample named; the same lab's 2025 rerun recorded in the higham-2024 note is named without weight"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD, every changed sentence. Sun: Crossref record (preprint, 26 May 2025, relation empty), OpenAlex abstract, the Research Square main PDF and the supplement docx downloaded and read today: 14 papers, 25 experiments, 19,260 and 15 papers, 30 experiments, 30,530 (Results; Table S3, inoculation arm 729), Table S7 rows, Table S6 formula (treatment by phase), Table S9 phase rows and the inoculation by 4 week row; 29 of 44 papers without data; OpenAlex and Crossref title searches, no journal version. den Elzen: Crossref record (volume 24, December 2026, 70 references, no relation) and the publisher PDF from the Utrecht repository read today: 2,010 people, sections 2.2 to 3.5 (registration statement, AUC in place of the registered difference score, d = 0.18, AUC 0.75 against 0.76, p = .071, d = 0.22, d = -0.12), the Simchon passage of the Discussion. The trial takes AUC and the bias index from this paper (sections 2.2 and 2.3). Seabrooke 2025 abstract at OpenAlex: no change in discrimination or bias over both orders, a stricter bias in the original order only. Grep of library for Bad News and Go Viral: no other outside test of either game is held; no older held note makes the response-bias argument. OpenAlex: not retracted. Impact bullets for this file: cured, none over-corrected. Stale no-note, 30,530-base and late-gain wording: none left in the body. wording_check --offline --cross: 0 hits; own 7-word scan against both full texts, the supplement and three abstracts: identifiers and the method's name only.", verdict: pass}
---
## Thesis
The inoculation games Bad News and Go Viral! do not make players better at telling true news from fake. They make players more likely to call any item false.

## Method
A re-analysis of five earlier studies using receiver operating characteristic curves from signal detection theory. This separates discrimination, the ability to tell true from fake, from response bias, the general lean toward one answer. Earlier work compared mean ratings and could not separate the two. Record and abstract were read via OpenAlex; volume 152, issue 9, pages 2411 to 2437 via Crossref.

## Key findings
- When comparable true and fake items were used, the games did not improve discrimination.
- Players gave more false responses to all items, a shift to more conservative responding.
- The authors say the games are less effective than thought and "may even be counterproductive".
- The abstract gives no numeric estimates, so none are recorded here.

## Replication and critique
No retraction found. A later re-analysis of 33 experiments by a team that includes the games' developers reports improved discrimination and no rise in response bias, see [[simchon-2026-inoculation-sdt-meta]]. The two results conflict. Two outside teams have since tested the question, and both land close to this paper.

- The first large outside test of one of the two games held in the library is [[den-elzen-2026-bad-news-youth]] (grep of `library/` for Bad News and Go Viral, 2026-12-27): a randomised trial, registered by the paper's own statement (the registry page returned 403), in which 2,010 Dutch-speaking people aged 16 to 25 played Bad News in Dutch or Tetris once. It takes its AUC and bias measures from this paper and finds the same pattern. Discernment did not improve (adjusted AUC 0.75 against 0.76, p = .071). Manipulative posts were rated a little lower (d = 0.18, 95% CI 0.09 to 0.27). In exploratory analyses true posts were rated lower too (d = 0.22) and response bias was slightly more conservative (d = -0.12). It is a fresh sample by a Utrecht team with no author on any held note on this question. Its limits: one game, one language, one age group, two true posts per set, and a test straight after one play.
- A preprint, [[sun-2025-prebunking-ipd-network-meta]] (Research Square, version 1, not peer reviewed; no journal version found on 2026-12-27), is a network meta-analysis of individual participant data that also rests on signal detection theory. Its comparison straight after treatment covers 14 papers, 25 experiments and 19,260 people, 729 of them in inoculation arms. Against control, inoculation did not raise discrimination ability, 0.002 (95% credible interval -0.127 to 0.144), and made the criterion stricter, 0.104 (0.008 to 0.212), an interval that only just clears zero. That is close to the finding here, for inoculation in general and not for these two games alone. The 30 experiments and 30,530 people in its abstract are the base of a separate multi-phase analysis. The abstract reads that analysis as a gain in ability after three to four weeks. In the supplement those rows are shifts over time that the control arm shares, and the inoculation row at 4 weeks is negative: -0.221 (-0.329 to -0.112) on ability (Tables S6 and S9; this reading is the note's and its reviewer's, not the authors'). The data are other teams' experiments and the papers are not named, so overlap with the five studies re-analysed here is likely and not confirmed.

So two outside results lean toward this paper, one of them a fresh sample. The 33-experiment analysis still stands against them, and the conflict is not settled. The bias half of the finding is the weaker half. The [[higham-2024-difference-scores-discernment]] note records a 2025 preregistered rerun by this paper's own lab (150 people, no note of its own, no weight here): over the whole sample neither discrimination nor response bias changed, and the lean toward calling items false showed only in the condition that kept the original headline order. This critique covers two games only. It does not test the videos in [[roozenbeek-2022-inoculation-videos]], and the Dutch trial does not either.

## What it changes in the map
The first held source to argue that prebunking games shift response bias and do not improve discrimination. It no longer stands alone on that side: a fresh outside sample shows the same pattern for Bad News ([[den-elzen-2026-bad-news-youth]]), so the objection does not rest on one lab's re-analysis. General suspicion is not protection: a crowd that distrusts everything also discounts true reports. Check discernment, not only ratings of false items.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[inoculation-theory]]`, `[[prebunking]]`; claims: `[[prebunking-durability]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[review]]`; mind: `[[08-ethics-line]]`; other notes: `[[den-elzen-2026-bad-news-youth]]`, `[[higham-2024-difference-scores-discernment]]`, `[[lu-2023-inoculation-meta]]`, `[[maertens-2021-long-term-inoculation]]`, `[[maertens-2025-booster-shots]]`, `[[mcguire-1961-belief-defense-immunity]]`, `[[roozenbeek-2022-inoculation-videos]]`, `[[simchon-2026-inoculation-sdt-meta]]`, `[[sun-2025-prebunking-ipd-network-meta]]`.
