---
id: mlakar-2026-consistent-minorities-tipping
type: source-note
title: "Consistently refusing to go along both helps and hinders minorities to induce social tipping"
authors: ["Mlakar, Žan", "Bolderdijk, Jan Willem", "Risselada, Hans", "Fennis, Bob M."]
year: 2026
venue: "Scientific Reports, 16(1), 10322"
doi_or_url: 10.1038/s41598-026-39481-9
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41598-026-39481-9
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: groningen-social-diffusion
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_fix:
  date: 2026-12-14
  reason: "Independence-group consistency. The group was empty although all four authors also wrote ye-2021-inertia-trend-seeking, which is in groningen-social-diffusion."
  checked:
    - "OpenAlex https://api.openalex.org/works/doi:10.1038/s41598-026-39481-9: Mlakar (A5056832961), Bolderdijk (A5011873652), Risselada (A5003935443), Fennis (A5052480262), all affiliated with the University of Groningen (Bolderdijk also Amsterdam). Crossref https://api.crossref.org/works/10.1038/s41598-026-39481-9: same four names, Scientific Reports, 24 February 2026."
    - "OpenAlex https://api.openalex.org/works/doi:10.1038/s41467-021-25953-1 and Crossref for ye-2021: seven authors, all at Groningen, including the same four OpenAlex author IDs."
  decision: "Same lab and same research line (minorities and social tipping in coordination games), with every author of this paper on ye-2021. Set to groningen-social-diffusion. The two papers report different experiments, but the group rule covers a shared lab, not only a shared dataset."
  changes:
    - "independence_group set to groningen-social-diffusion."
    - "Replication and critique and What it changes in the map now say the paper is not independent of ye-2021."
  status: "Lowered to draft and reviewer_agent cleared so the skeptic can re-sign."
  resolved: "2026-12-14, skeptic: pass, verified. OpenAlex re-opened for both papers: W7131314787 (2026-02-24, not retracted) lists Mlakar A5056832961, Bolderdijk A5011873652, Risselada A5003935443 and Fennis A5052480262, all at Groningen; W3197526462 (ye-2021) lists the same four IDs among its seven Groningen authors. Every author of this paper is on ye-2021 and both study minorities and tipping in coordination games, so groningen-social-diffusion is justified and kept. The edited Replication and critique and What it changes sentences match the records; no other text changed."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at https://api.crossref.org/works/10.1038/s41598-026-39481-9 and https://api.openalex.org/works/doi:10.1038/s41598-026-39481-9; metadata and findings match the opened abstract; no retraction flag"
    - "'the first independent human experiment' was not traceable and was softened"
    - "'consistency moved private attitudes' misdescribed the 1969 experiment, whose main measure was spoken answers; reworded"
librarian_fix_l4:
  date: 2026-12-20
  agent: librarian
  answers: "Sweep g3 finding F6-1 (work/gate5/sweep-r6-g3.md, file 6): rewrite from the full text; drop the claim that the paper did not test a share near 25%; check independence_group."
  opened:
    - "https://www.nature.com/articles/s41598-026-39481-9 (HTTP 200; open-access HTML, CC BY-NC-ND 4.0). Read in full: Introduction, Results with Table 1 text, Discussion, Methods (Participants, Experimental game, Dropout treatment, Minority consistency manipulation, DV classification task, Mediator measures, Statistical approach), Data availability, Author information. HTML has no page numbers, so locations are section names."
    - "https://api.openalex.org/works/doi:10.1038/s41598-026-39481-9 (HTTP 200; W7131314787, published 2026-02-24, is_retracted false, cited once)."
  changes:
    - "Method rewritten from Methods: 12 seats, bots, the two arms, 24-round cap, incentives, sample counts, dates, preregistration, ethics approval, rater task, analysis model, data location."
    - "Key findings rewritten from Results and the DV classification task: tipping counts under the main and the preregistered outcome, path estimates with credible intervals."
    - "Replication and critique: removed 'did not test the roughly 25% share'. The paper ran a 25% committed share in both arms. It did not vary the share, so it tests a rate at 25%, not the threshold."
    - "independence_group kept at groningen-social-diffusion. Methods say the game was used in earlier work, and the reference is Ye et al. 2021 (Nature Communications); all four authors are also on that paper."
  not_confirmed:
    - "Supplements 1 to 4 (tipping plots, rater instructions, robustness tables, convergence) were not opened; robustness is reported as the authors state it."
    - "The OSF deposit (osf.io/cp7de, view-only link in the Data availability statement) was not opened."
    - "The AsPredicted preregistration (aspredicted.org/9V3_M9Q) was not opened; its content is as the paper describes it."
  wording_check: "Script check against the extracted article text: no run of 7 or more words shared outside proper names, product names and numbers. No quote."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://www.nature.com/articles/s41598-026-39481-9 (200; open-access HTML, read in full: Introduction, Results, Discussion, Methods, Data availability, reference list)"
    - "https://api.openalex.org/works/doi:10.1038/s41598-026-39481-9 (200; W7131314787)"
  checked:
    - "Record: title, four authors, Scientific Reports 16(1) 10322, published 2026-02-24, is_retracted false, cited once. verified_via returns it."
    - "librarian_fix_l4 Method, at the sections named: 12 seats, Tao and Eta, 24-round cap; £3.20 fixed and up to £1.58 bonus decaying to zero by round 24, part paid by share of past choices of the final product; bots hidden, side with the majority, switch once all humans but one agree; 9+3 and 8+4 (2 fixed, 2 random) arms, 25% average; dropout bots copy the majority; 952 recruited, 126 left, 826 analysed, 112 groups, 56 per arm; 25 April to 13 May 2022; AsPredicted 9V3_M9Q; Groningen FEB review board; mediators one 1-5 item each, group means; Bayesian group-level mediation with bounded priors, re-run with uninformative and highly informative priors; 5 raters, 1 dropped, reliability 0.80, 13 of 41 tipping (11 unanimous, 2 by 3 of 4), 2 split cases counted as not tipping; ref. 7 is the 2024 Mlakar methods paper and ref. 27 is Ye 2021; OSF cp7de. All match."
    - "Key findings, Results and DV classification task: 37/56 (66%) and 28/56 (50%); beta 0.17 (-0.01 to 0.36); 30/56 (54%), 22/56 (39%), 52/112 (46%); 0.22 (0.07 to 0.38), 0.33 (0.11 to 0.53), indirect 0.07 (0.01 to 0.15); 0.17 (-0.02 to 0.34), -0.33 (-0.52 to -0.16), indirect -0.06 (-0.13 to 0.01); direct 0.15 (-0.03 to 0.33); robustness in Supplement 3. My arithmetic: 37-30 = 7 and 28-22 = 6, sum 13, matches the rater count."
    - "Replication and critique: 'did not test the roughly 25% share' is gone; the note now says a fixed 25% share was run, which the Minority consistency manipulation section states. Limits (no expulsion, random switchers read as a split minority, novel products) match the Discussion."
    - "Own words: no 6-word run shared with the extracted article text (script). No quote. evidence_type primary-study, access open, independence_group groningen-social-diffusion (same game platform as ye-2021, all four authors on it): right."
  fixes: []
---
## Thesis
A minority that never gives way sends two signals at once. Holding firm makes it look confident, which helps a group abandon its old convention. Holding firm also makes it look unwilling to bend, which works against tipping. In this experiment the two paths roughly cancelled, leaving a small positive total effect whose interval touches zero.

## Method
Source: the open article at nature.com (Methods; Data availability), read in full on 2026-12-20.
- Game: an online coordination game with 12 seats per group. Each round, every player picked one of two invented products, Tao or Eta, then saw what share of the group, and which players, had picked each. The game stopped when all players chose the same product in one round, or after 24 rounds (Experimental game).
- Pay: a fixed £3.20 for finishing, plus a group bonus of up to £1.58. The bonus for reaching agreement shrank every round and hit zero at round 24. Part of it was paid in proportion to how often a player had picked the product that became the final choice, which rewards sticking with past choices (Participants; Experimental game).
- Bots: participants were not told that some players were bots. Bots first sided with the majority so that a status quo formed. Once every human but one picked the same product, the bots switched to the other product (Experimental game).
- Two arms (Minority consistency manipulation): consistent, 9 people and 3 bots that picked the alternative every round (3 of 12, 25%); inconsistent, 8 people and 4 bots, 2 always picking the alternative and 2 switching at random, so average support for the alternative was also 25%.
- Dropouts: a missed choice or a dropout was filled by a bot that copied the majority that round (Dropout treatment).
- Sample (Participants): 952 recruited on Prolific, all with English as first language, a 100% approval record, at most 200 earlier studies, and consent to deception. 126 left before the game, leaving 826. They were spread over 112 groups, 56 per arm. Sessions ran 25 April to 13 May 2022. Preregistered on AsPredicted; approved by the Groningen economics faculty review board.
- Mediators (Mediator measures): after the game, one 1-to-5 item each for how confident and how unlikely to switch the minority players seemed. Group means were used.
- Analysis (Statistical approach): Bayesian parallel mediation model at group level, with priors bounded to plausible ranges; re-run with flat and with directional priors.
- Two outcomes (DV classification task). Preregistered: every real participant ended on the minority product. Main: full conversion, plus sessions that blind raters judged as tipping. 41 sessions had a majority follow the bots at some point without full conversion. Five social psychologists rated them; one failed the check items and was dropped; agreement among the other four was 0.80. Thirteen of the 41 were counted as tipping (11 by all four raters, 2 by three of four); two split cases were counted as not tipping.
- Platform and data: the game is the one used in [[ye-2021-inertia-trend-seeking]] and described in a 2024 methods paper by Mlakar and colleagues. Data and R code are on OSF (osf.io/cp7de; Data availability).

## Key findings
All from Results and the DV classification task of the opened article. Intervals are Bayesian credible intervals.
- Main outcome: 37 of 56 consistent groups tipped (66%) against 28 of 56 inconsistent groups (50%). Total effect of consistency, β = 0.17 (−0.01 to 0.36); the authors call the evidence small to moderate.
- Preregistered outcome (full conversion only): 30 of 56 consistent groups (54%) and 22 of 56 inconsistent groups (39%); 52 of 112 overall (46%).
- My arithmetic from these counts: of the 13 rater-classified tipping sessions, 7 were consistent and 6 inconsistent.
- Confidence path: consistency raised perceived confidence (β = 0.22, 0.07 to 0.38), and perceived confidence raised tipping (β = 0.33, 0.11 to 0.53). Indirect effect 0.07 (0.01 to 0.15).
- Uncompromising path: consistency raised perceived uncompromisingness a little (β = 0.17, −0.02 to 0.34), and perceived uncompromisingness lowered tipping (β = −0.33, −0.52 to −0.16). Indirect effect −0.06 (−0.13 to 0.01). The preregistration predicted the opposite sign.
- Direct effect of consistency after both paths: β = 0.15 (−0.03 to 0.33).
- The authors report that the same pattern holds under the preregistered outcome, under the outcome that counts the two split cases as tipping, and under flat and directional priors (Supplement 3, not opened).

## Replication and critique
- No retraction (OpenAlex W7131314787, re-opened 2026-12-20, `is_retracted` false). Published February 2026; no replication or comment found.
- Not independent of [[ye-2021-inertia-trend-seeking]]: same game platform, and all four authors are on that paper. Treat the two as one line of evidence (independence group groningen-social-diffusion).
- Relation to [[centola-2018-tipping-points]]: a different lab and a different game. This study did run a 25% committed share, with bots, in groups of 12. It held the share fixed, so it gives a success rate at 25% (66% on the main outcome, 54% on the preregistered one, consistent arm) and says nothing about where a threshold lies. Centola's design used pairwise naming, no group-wide view of choices, and shares on both sides of 25%.
- The headline outcome is not the preregistered one. Of the 65 groups counted as tipped on the main outcome (37 plus 28), 13 rest on rater judgment; the preregistered full-conversion result is reported only as a robustness check.
- Mediators were rated after the game ended, so the design does not fix whether perceptions came before tipping.
- Limits the authors state (Discussion): majority players could not expel the minority; two bots switching at random may read as a split minority rather than wavering individuals; products were new, so no prior attitudes were in play.
- Earlier evidence on consistency and influence: [[moscovici-1969-consistent-minority]] and [[wood-1994-minority-influence-meta-analysis]] measured individual answers, not group tipping. This paper finds a cost of consistency at group level that those studies did not test.

## What it changes in the map
- It gives a measured tipping rate at a 25% committed share in groups of 12 with neutral labels: about two in three groups on the main outcome and about one in two on the preregistered outcome. Plans that assume a higher rate at 25% need a reason.
- It argues against "never yield" as a universal rule for a minority that wants to shift a convention.
- It is not a second independent source next to [[ye-2021-inertia-trend-seeking]]. Hold it loosely until another lab repeats it.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[committed-minorities]]`, `[[critical-mass]]`, `[[minority-influence-and-conversion]]`, `[[synthetic-consensus]]`; claims: `[[committed-minorities-flip-conventions]]`, `[[consistent-minorities-convert-private-judgment]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[frontier-movements-and-mobilization]]`, `[[hypothesis-identity-tags-block-tipping]]`, `[[hypothesis-synthetic-majority-perception]]`, `[[review]]`; exams: `[[exam-evidence-and-dead-claims]]`; synthesis: `[[unified-model]]`; other notes: `[[centola-2018-tipping-points]]`, `[[ye-2021-inertia-trend-seeking]]`.

Committed minorities and tipping of conventions. Minority influence and conversion. Consistency as a persuasion lever.
