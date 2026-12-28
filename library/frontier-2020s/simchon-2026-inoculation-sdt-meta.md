---
id: simchon-2026-inoculation-sdt-meta
type: source-note
title: "A signal detection theory meta-analysis of psychological inoculation against misinformation"
authors: ["Simchon, Almog", "Zipori, Tomer", "Teitelbaum, Louis", "Lewandowsky, Stephan", "van der Linden, Sander"]
year: 2026
venue: "Current Opinion in Psychology"
doi_or_url: 10.1016/j.copsyc.2025.102194
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.copsyc.2025.102194
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group: cambridge-inoculation
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
librarian_twin_r7: {date: 2026-12-27, changed: "Replication: the outside preprint by Sun and colleagues (2025), which goes against this paper, added from its abstract without weight; the line asking for a neutral test adjusted; deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Abstract of Sun and colleagues 2025 opened at OpenAlex; the new sentences match it and give it no weight. wording_check offline: 0 prose hits", verdict: pass}
o3_p8: {date: 2026-12-27, added: [sun-2025-prebunking-ipd-network-meta, den-elzen-2026-bad-news-youth], changed: "Replication: the preprint is linked to its note and restated from the full text (post-test base, inoculation arm size, ability and criterion with intervals; the multi-phase base and the reading of the 3 and 4 week rows; overlap with this pool not confirmed); the registered Dutch trial of the Bad News game added with its authors' account of the gap"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD, every changed sentence. Sun: Crossref record (preprint, 26 May 2025, relation empty), OpenAlex abstract, the Research Square main PDF and the supplement docx downloaded and read today: 14 papers, 25 experiments, 19,260 and 15 papers, 30 experiments, 30,530 (Results; Table S3, inoculation arm 729), Table S7 rows, Table S6 formula (treatment by phase), Table S9 phase rows and the inoculation by 4 week row; 29 of 44 papers without data; OpenAlex and Crossref title searches, no journal version. den Elzen: Crossref record (volume 24, December 2026, 70 references, no relation) and the publisher PDF from the Utrecht repository read today: 2,010 people, sections 2.2 to 3.5 (registration statement, AUC in place of the registered difference score, d = 0.18, AUC 0.75 against 0.76, p = .071, d = 0.22, d = -0.12), the Simchon passage of the Discussion. OpenAlex and Crossref for this paper: not retracted, no update. Fixed in place, wording only: the trial's authors say the method and the wider pool may partly account for the gap, so 'partly' was added. Impact bullets for this file: cured, none over-corrected. Stale no-note, 30,530-base and late-gain wording: none left in the body. wording_check --offline --cross: 0 hits; own 7-word scan against both full texts, the supplement and three abstracts: identifiers and the method's name only.", verdict: minor}
---
## Thesis
Inoculation improves the ability to tell reliable from unreliable news and does not simply make people doubt everything.

## Method
A re-analysis of 33 inoculation experiments with a combined 37,025 participants, using signal detection theory in a hierarchical Bayesian model. It covers games and videos. Crossref dates the issue to February 2026, volume 67, article 102194. OpenAlex lists 2025, the year it went online. Record and abstract were read via OpenAlex.

## Key findings
- Gamified and video interventions consistently improved discrimination.
- Response bias did not increase. Participants did not become more sceptical or more credulous across the board.
- The authors conclude there is no side effect on trust in credible news.
- The abstract gives no numeric estimates, so none are recorded here.

## Replication and critique
No retraction found. This answers [[modirrousta-galian-2023-gamified-inoculation]], which used a related method on five studies and found the reverse for games. Two of the authors, Lewandowsky and van der Linden, co-wrote intervention studies such as [[roozenbeek-2022-inoculation-videos]], so it is not an independent check. The abstract makes no claim about how long the gain lasts. Two outside results now stand against it.

- A preprint, [[sun-2025-prebunking-ipd-network-meta]] (Research Square, version 1, not peer reviewed; no journal version found on 2026-12-27). A team with no author on any held note on this question pooled individual participant data in a network meta-analysis that also rests on signal detection theory. Its comparison straight after treatment covers 14 papers, 25 experiments and 19,260 people, 729 of them in inoculation arms. Against control, inoculation did not raise discrimination ability, 0.002 (95% credible interval -0.127 to 0.144), and the criterion was stricter, 0.104 (0.008 to 0.212). That interval only just clears zero. On both points the main comparison goes against this paper. The 30 experiments and 30,530 people in the preprint's abstract are the base of a separate multi-phase analysis. The abstract reads that analysis as a gain in ability after three to four weeks. In the supplement those rows are shifts over time that the control arm shares, and the inoculation row at 4 weeks is negative: -0.221 (-0.329 to -0.112) on ability (Tables S6 and S9; this reading is the note's and its reviewer's, not the authors'). The preprint does not name its papers, so overlap with the 33 experiments pooled here is likely and not confirmed. It is an outside analysis of other teams' data, not a fresh sample.
- A fresh sample, [[den-elzen-2026-bad-news-youth]]: a randomised trial of the Bad News game in Dutch by a Utrecht team, registered by the paper's own statement (the registry page returned 403). 2,010 people aged 16 to 25 played once and were tested straight after. Discernment did not improve (adjusted AUC 0.75 after Bad News against 0.76 after Tetris, p = .071). In exploratory analyses true posts were rated lower (d = 0.22) and response bias was slightly more conservative (d = -0.12). The trial does not match this paper. Its authors suggest that the different method, or the wider set of interventions pooled here, may partly explain the gap (that note, Replication and critique). It covers one game in one language and no videos.

Neither settles the dispute: one is a preprint on other teams' data and the other is a single trial of one game. An adjudication with shared data and agreed item sets would still help.

## What it changes in the map
Rebuts the blanket-scepticism objection but leaves it contested. It adds nothing on durability, which is the weak half of the prebunking claim.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[inoculation-theory]]`, `[[prebunking]]`; claims: `[[prebunking-durability]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[review]]`; mind: `[[08-ethics-line]]`; other notes: `[[den-elzen-2026-bad-news-youth]]`, `[[higham-2024-difference-scores-discernment]]`, `[[lu-2023-inoculation-meta]]`, `[[modirrousta-galian-2023-gamified-inoculation]]`, `[[sun-2025-prebunking-ipd-network-meta]]`.
