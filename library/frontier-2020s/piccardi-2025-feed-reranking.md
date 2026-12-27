---
id: piccardi-2025-feed-reranking
type: source-note
title: "Reranking partisan animosity in algorithmic social media feeds alters affective polarization"
authors: ["Piccardi, Tiziano", "Saveski, Martin", "Jia, Chenyan", "Hancock, Jeffrey", "Tsai, Jeanne L.", "Bernstein, Michael S."]
year: 2025
venue: "Science, 390(6776), eadu5584"
doi_or_url: 10.1126/science.adu5584
verified: true
verified_via: https://api.crossref.org/works/10.1126/science.adu5584
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group: stanford-feed-reranking
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  date: 2026-12-13
  fixes:
    - "independence_group set to stanford-feed-reranking (phase 5 reopen): stray-2026-prosocial-ranking-challenge shares Bernstein and Saveski and extends this study's extension method, so the two are one group. Metadata only; no text changed."
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text and with the abstract of another library source; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'library notes gauthier-2026-x-feed-algorithm (DOIs match the ones named here; statements compared with each note).'
  changed:
  - 'Studies named by DOI or record address are now links to their notes: gauthier-2026-x-feed-algorithm. No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits Links that replace a DOI or record address: doi_or_url of each linked note matches the DOI removed; the sentences about those studies are otherwise unchanged. Checked: 10.1038/s41586-026-10098-2; 10 days, 1,256 and 7 weeks unchanged.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Baseline and reranking days, arm sizes and the two estimates with intervals added from the preprint full text opened today; the held follow-up by an overlapping team and a different team's unfollowing experiment carried into Replication and critique from their notes; persistence line now says the study did not test it; dependents line regenerated."}
redteam_refix_r1: {date: 2026-12-27, changed: "Key findings: the two estimates now carry the samples they rest on (622 and 468 people, 1,090 in all) and the results for all 1,256 from Table S22 of the preprint"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Whole diff against 81371a7. Preprint version 2 PDF opened today: 727 and 529 people, 622 and 468 analysed (1,090), 2.11 and -2.48 with intervals and p values, Table S22 1.87 and -2.24, recruitment 7 July to 14 August 2024, 3 baseline and 7 treatment days, 5% political content, persistence not addressed. Science abstract opened on OpenAlex. Stray 2026 full text opened for the 1.5 and 2.1 points. One fix in place from the held rathje-2025 note: its follow-ups are exploratory and the effect is not detectable at 11 months. No run of 7 words.", verdict: minor}
librarian_twin_r4: {date: 2026-12-27, changed: "Key findings: anger and sadness results from the preprint added with intervals; deps line regenerated, with digital-emotion-contagion now in it"}
skeptic_twin_r4: {date: 2026-12-27, checked: "Whole diff against HEAD: the emotions bullet and the deps line. Preprint version 2 PDF opened today, pp. 11 and 12: anger -5.05 (-7.68 to -2.42, .002) and sadness -3.68 (-6.42 to -0.94, .024) with less exposure; anger 5.13 (2.05 to 8.22, .013) and sadness 4.38 (1.00 to 7.76, .036) with more; in-feed scale 0 to 100; calm and excited unchanged; nothing significant after the experiment; adjusted p values. All match. Deps line equals a grep of the repo. No 7-word run with the preprint.", verdict: pass}
librarian_twin_r7: {date: 2026-12-27, changed: "Replication: the timing of the end survey added (after reranking was switched off, median 25.5 hours after the last post seen, preprint supplement S11.5); the two lines that said nothing was measured after the treatment are corrected; deps line regenerated"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Preprint PDF opened, p. 14, supplement pp. S39 to S40 and Table S31: 25.5 and 42.3 hours, 2.10 and -2.44, gap not significant; match. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
What a feed ranks high changes how people feel about the other party. Pushing hostile political posts down cools feelings toward opponents. Pushing them up heats those feelings. The effect can be tested without the platform's help.

## Method
A preregistered field experiment on X lasting 10 days during the 2024 US presidential campaign, with 1,256 participants. The 10 days were 3 baseline days with no change to the feed, then 7 days of reranking. There were two separate experiments, each with its own control group: reduced exposure (727 people) and increased exposure (529). Participants were recruited between 7 July and 14 August 2024 and had to have at least 5% political content in their feed (preprint version 2, full text opened 2026-12-26 at https://arxiv.org/pdf/2411.14652v2). A tool built without platform cooperation reranked each participant's real feed in real time. A large language model scored each post for partisan animosity and antidemocratic attitudes; the tool then moved such posts down or up. The record was opened at Crossref. The abstract was read at arXiv (https://export.arxiv.org/api/query?id_list=2411.14652, version 2), which lists the Science reference, and at OpenAlex. The Science version is the version of record; the preprint is free to read.

## Key findings
- Less exposure and more exposure each moved out-party feeling by roughly 2 points on a 100-point thermometer, in opposite directions. The preprint abstract says two points; the Science abstract says more than 2. The preprint text gives the estimates from the survey taken at the end: reduced exposure warmed out-party feeling by 2.11 degrees (95% CI 0.15 to 4.06, P = 0.035); increased exposure cooled it by 2.48 degrees (95% CI -4.79 to -0.17, P = 0.036). Both intervals come close to zero. They rest on the 1,090 people who answered the end survey and at least one survey inside the feed: 622 in the reduced-exposure experiment and 468 in the increased-exposure one, treatment and control together. With all 1,256 people the picture is much the same (Table S22: warmer by 1.87 degrees, 95% CI 0.05 to 3.69; cooler by 2.24, 95% CI -4.40 to -0.08). These are the preprint's figures; the Science text was not opened, so its final figures are not confirmed here.
- Emotions, asked inside the feed on a 0 to 100 scale (preprint version 2, p. 11 and Figure 3, re-opened 2026-12-27; p values adjusted by the authors). Reduced exposure lowered anger by 5.05 points (95% CI 2.42 to 7.68, p = .002) and sadness by 3.68 (0.94 to 6.42, p = .024). Increased exposure raised anger by 5.13 points (2.05 to 8.22, p = .013) and sadness by 4.38 (1.00 to 7.76, p = .036). Calm and excitement did not change. The survey after the experiment showed no significant change in any emotion, which the authors take as a sign that the effect probably fades soon.
- No detectable difference between Democrats and Republicans.
- The authors read this as causal evidence that exposure to this content changes affective polarization.

## Replication and critique
No retraction or correction is listed in the records opened. No independent replication was found (library grep for rerank and for this slug, 2026-12-26). The effect is small and was measured in volunteers over 10 days, 7 of them with reranking. The authors say the study covers short-term effects only and does not address how long they last (preprint p. 14). One detail bears on it. The tool switched reranking off when the last day ended, and the end survey came after that, while people were back on their ordinary feeds (supplement S11.5, pp. S39-S40, opened 2026-12-27). The median gap between the last post seen and the survey was 25.5 hours, the mean 42.3. With that gap in the model the estimates hardly change (2.10 and -2.44 points), and the gap is not a significant predictor of the outcome (Table S31, p. S65). So the effect outlived the treatment by about a day; nothing beyond that was measured.

The library holds one follow-up, from an overlapping team. [[stray-2026-prosocial-ranking-challenge]], a preregistered field experiment and a preprint (arXiv record checked 2026-12-26: version 2, no journal reference), ran five researcher-built rankers on Facebook, Reddit and X from September 2024 to February 2025 with 9,386 people. Pooled across its arms the affective polarization index fell by 0.03 s.d., which includes a 1.5-point drop in the gap between in-party and out-party thermometer ratings. Its authors set that beside the 2.1 points they cite for this study. It shares Bernstein and Saveski with this paper and builds on its browser-extension method, so it is not an independent replication; the two notes carry one independence group. Its endline fell inside the treatment period, so it says nothing on what happens once reranking stops; this study does, for about a day. Its toxic-downranking arm also promoted bridging posts, so it does not isolate the demotion tested here. A different team's field experiment, [[rathje-2025-unfollowing-hyperpartisan-influencers]], paid X users to unfollow hyperpartisan accounts for a month and found warmer out-party feeling that, in exploratory follow-ups, was still there at six months and no longer detectable at 11. It points the same way with a different lever, unfollowing and not reranking.

Other feed experiments point elsewhere. A 2026 Nature experiment on X, [[gauthier-2026-x-feed-algorithm]], switched users between algorithmic and chronological feeds for 7 weeks and found no significant change in affective polarization, though opinions shifted. That abstract also notes that earlier experiments on Meta platforms, in which the algorithm was switched off, found no political effects. The results fit together if what matters is the specific content reranked, not the presence of an algorithm.

## What it changes in the map
It moves "feeds affect polarization" from assertion to a measured, small, content-specific effect. It also adds a research method: independent audits by client-side reranking.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[affective-polarization]], [[digital-emotion-contagion]], [[engagement-ranking]]; claims [[algorithms-drive-polarization]], [[emotional-contagion-through-feeds]], [[identity-first-sorting-by-feeds]], [[time-ordered-feed-leaves-affective-polarization-unchanged]], [[us-elite-outparty-posts-draw-more-engagement]]; cases [[facebook-emotional-contagion-2014]], [[meta-election-studies-2020]]; frontier files [[frontier-feeds-and-polarization]], [[frontier-misinformation-and-correction]], [[hypothesis-hostile-content-dose]], [[hypothesis-hostility-edge-from-ranking]], [[hypothesis-network-level-feed-effects]], [[hypothesis-superspreader-supply-substitution]], [[review]]; other file `methods/computational-social-science.md`.
