---
id: almaatouq-2020-adaptive-networks
type: source-note
title: "Adaptive social networks promote the wisdom of crowds"
authors: ["Almaatouq, Abdullah", "Noriega-Campero, Alejandro", "Alotaibi, Abdulrahman", "Krafft, P. M.", "Moussaid, Mehdi", "Pentland, Alex"]
year: 2020
venue: "Proceedings of the National Academy of Sciences, 117(21), 11379-11386"
doi_or_url: 10.1073/pnas.1917687117
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.1917687117
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
librarian_fix:
  date: 2026-12-14
  agent: librarian
  reason: "Added the Experiment 2 feedback results and the feedback timing. Read in the Europe PMC full text (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7260971/fullTextXML). That text has no page numbers, so locations are given as section headings."
  checked:
    - "Results, 'Individual and Collective Outcomes': full versus own-only feedback cut individual error by 20% (P = 0.001) and group error by 16% (P = 0.024); own-only versus none cut group error by 11% overall (P = 0.096) and by 29% in adapted periods (P = 0.003). All four match the brief."
    - "Results, 'The Performance of the Best Individual': with no feedback the best member did not show the larger gain in adapted periods that the other conditions showed. Matches the brief, with one nuance: that member still cut overall error by 15% (P = 0.057)."
    - "Feedback timing: performance feedback came after each round's final guess (design text for E1 and E2). No delayed or noisy feedback arm in either experiment; the word 'delay' does not occur in the full text. Noise in peer feedback was varied only in the simulation (SI Fig. S11, cited, not opened)."
review:
  verdict: pass
  date: 2026-12-14
  auditor: skeptic
  scope: "full skeptic check after the librarian added the Experiment 2 results; every number in the body traced"
  checks:
    - "Crossref 10.1073/pnas.1917687117 re-fetched: six authors, PNAS, 2020-05-11, CC BY-NC-ND 4.0, no updated-by or update-to (no correction, no retraction). OpenAlex W3023751895: is_retracted false, 229 citing works."
    - "Europe PMC full text re-fetched (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7260971/fullTextXML). Method: N 719 and 702, groups of 12, 20 rounds, independent first guess each round, up to three neighbours, E2 solo arm without feedback, signal reshuffled at round 11 and participants not told signal quality (Fig. 1 legend), prizes in proportion to performance, feedback given after the final guess of each round; the word 'delay' does not occur; feedback noise only in the simulation (SI Fig. S11). All match."
    - "Results, 'Individual and Collective Outcomes': E1 17% and 18% overall, 36% and 40% adapted; E2 full against own score 20% (P = 0.001) and 16% (P = 0.024), adapted 32% and 29%; own score against none 7% (P = 0.17), 21% (P = 0.0004), 11% (P = 0.096), 29% (P = 0.003); E2 full-feedback arm treated as a replication of the E1 dynamic arm, no significant difference (SI Table S3). All match."
    - "Results, 'The Performance of the Best Individual': 30%, 21% (P = 0.009) and 15% (P = 0.057); no adaptation in the no-feedback arm; first-answer best member 12% under full feedback only. Popularity-performance r = 0.62, 0.3, 0.2. All match."
    - "Critique search: OpenAlex cites:W3023751895 with search terms replication, comment, reply, critique, failed, correction (72, 50, 17, 19, 76, 24 hits; titles screened, none a failed replication or critique of this paper); typed filter for erratum, retraction, letter, editorial: 0. The note's 'no outside replication found' stands."
    - "Copying: no 7-word run shared with the Europe PMC full text (script check). No quotes."
  fixes: []
  prior:
    - verdict: pass
      date: 2026-12-13
      checks:
        - "Crossref and OpenAlex re-fetched: metadata match; no retraction flag."
        - "Full text opened at Europe PMC (PMC7260971): 719 and 702 participants, groups of 12, three neighbours, 20 rounds, change at round 11, and 17%, 18%, 36% and 40% error reductions all found."
---
## Thesis
Crowds get wiser when people can choose whom to listen to and can see who has been right. The network rewires toward accurate members, and accurate members hold their ground.

## Method
Two web experiments and a simulation. Participants from Amazon Mechanical Turk (719 in experiment 1, 702 in experiment 2) worked in groups of 12 on 20 rounds of estimating the correlation in a scatter plot, with pay tied to accuracy. Each round began with an independent guess. Experiment 1 compared working alone, a fixed network with three neighbours each, and a dynamic network in which people could pick up to three others to follow. Experiment 2 kept the dynamic network and varied performance feedback: none, own only, or everyone's. It also had a solo arm with no feedback. Signal quality was reshuffled at round 11, and nobody was told how good their own plot was (Fig. 1 legend). Feedback, where given, arrived at the end of every round, after the final guess. Neither experiment tested late or noisy feedback; only the simulation added noise to peer scores (Results, citing SI Fig. S11). Record and abstract opened via OpenAlex; full text opened at Europe PMC (PMC7260971).

## Key findings
- Against fixed networks, dynamic networks cut mean individual error by 17% and group error by 18%.
- In the rounds after the network had adapted, the reductions were 36% for individuals and 40% for groups.
- With rewiring and feedback, collective estimates beat the group's best member.
- Two mechanisms: ties shifted toward high performers, and accurate people resisted influence more.

Experiment 2, feedback (Results, section "Individual and Collective Outcomes"; mixed models in SI Table S2, not opened):
- Everyone's scores against own score only: individual error 20% lower (P = 0.001) and group error 16% lower (P = 0.024) across all rounds. In the adapted rounds (6-10 and 16-20) the cuts were 32% and 29%.
- Own score only against no feedback: group error 11% lower across all rounds, a weak result (P = 0.096), and 29% lower in the adapted rounds (P = 0.003). For individuals the cuts were 7% (P = 0.17) and 21% (P = 0.0004).
- The full-feedback arm of Experiment 2 matched the dynamic arm of Experiment 1; the authors found no significant difference and treat it as an internal replication.
- Best member (Results, section "The Performance of the Best Individual"): judged on final answers, the group's best member cut overall error by 30% with everyone's scores, 21% with own score and 15% with none (P = 0.057). The extra gain in adapted rounds appeared in every arm except no feedback, where the best member did not adapt. Judged on first answers, the best member improved only under full feedback (12%).
- Popularity tracked past accuracy most closely under full feedback (r = 0.62, against 0.3 with own score and 0.2 with none).

## Replication and critique
No retraction in OpenAlex. Experiment 2 extends experiment 1 within the paper; no outside replication found. The task is one stylized estimate with exact feedback at the end of every round, which most real crowds lack. The experiments never delayed or degraded that feedback, so the human data say nothing about late or noisy scores; only the authors' simulation shows the gain fading toward the plain crowd average as feedback noise rises. The finding concerns earned, shifting centrality. It therefore complicates the plain "central voices hurt" reading of [[becker-2017-network-dynamics-wisdom]]: concentration on people who have proved accurate helped. See [[almaatouq-2022-initial-estimates]] for the same group's pooled analysis.

## What it changes in the map
Influence that follows proven accuracy improves the crowd. The harmful kind is influence that follows order, status or loudness. The gain depends on everyone's track record being visible: with no scores, or only one's own, rewiring helped little and the best member could not adapt to the shift at round 11.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[wisdom-of-crowds]]`; claims: `[[crowd-wisdom-needs-independence]]`, `[[exchange-after-first-estimates-helps]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`.

Wisdom of crowds. Network structure of influence. Feedback and forecaster selection.
