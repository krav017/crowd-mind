---
id: go-2026-coordinated-llm-comments
type: source-note
title: "Forewarned Is Not Forearmed: How Coordinated LLMs Shift Reader Opinions in News Comment Sections"
authors: ["Go, Wooyoung", "Potter, Yujin", "Kim, Hyoungshick", "Ryu, Seungjin", "Kim, Yongdae"]
year: 2026
venue: "Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing (EMNLP 2026, main), Association for Computational Linguistics, pp. 42361-42391"
doi_or_url: 10.18653/2026.emnlp-main.1862
verified: true
verified_via: https://api.openalex.org/works/doi:10.18653/2026.emnlp-main.1862
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: go-kim-kaist-llm-comments
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-28
review:
  verdict: minor
  date: 2026-12-13
  notes:
    - "Record re-opened 2026-12-14 at Crossref (title, five authors, pp. 42361-42391, Budapest) and OpenAlex (abstract, cc-by, is_retracted false, 0 citing works). Full text opened at the ACL Anthology PDF and every located line checked against its page: design, pipelines and 400-account pools pp. 42362-42364; 1,000 adults, $6.00, 165-168 per cell, d = 0.15 at 80% power p. 42364; 80 articles, 20 per category (Table 7, appendix); XDAC F1 90.2%, 2.69%, 83.4% and 81.0%, outcome and models p. 42365; +0.29, +0.27, +0.02, 32.9% against 24.9%, p = .781, d = +0.17, 55.2%, 48.2%, 46.4%, -11.9% with CI 0.83-0.93 p. 42366; d = -0.26 to -0.34, 33.2% to 32.7%, OR 0.97, d' 0.36 and 1.07 p. 42367; own-comment d = 0.12 p. 42380; limitations p. 42370. No preregistration link found in the text (searched the extracted text for preregist, OSF, registered). No retraction or correction."
    - "Fixed in place: the two majority-alignment items are QPost.6 and QPost.7 on p. 42386 (section J.4 starts on p. 42385); no results for them anywhere in the text. No 7-word run shared with the abstract or full text other than the title, the badge wording and table numbers. Single study, so it supports no solid grade on its own; its limits are stated fairly."
librarian_wording_p8: {date: 2026-12-20, runs: 4, change: "reworded runs shared with the source text; no fact changed"}
redteam_fix_r1: {date: 2026-12-26, changed: "Dependents line corrected: it now lists the files that cite the note and marks the two cards that do not cite it as candidates."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full fresh review; git diff ebc3b01 read line by line. The ACL Anthology PDF opened and the figures in Method, Key findings and limits compared with it (participants and power, detector figures, the opinion shifts, 32.9% against 24.9%, 55.2/48.2/46.4%, -11.9% with its interval, the label results, d = 0.12 on p. 42380, limitations on p. 42370). Crossref (title, five authors, no update) and OpenAlex (0 citing works, not retracted) re-opened. No preregistration link in the text. Dependents line compared with grep: the two candidate cards do not cite the note. Only a string of statistics is shared with the text.", verdict: pass}
r6t_p8: {date: 2026-12-28, changed: "Key findings: the believability bullet now says what was rated (one item per article about the whole thread shown, not flagged comments alone; pp. 42365, 42368, 42386); new bullet for the post-session trust item, 69% with M = 1.99, and its null link to persuasion (pp. 42367, 42368, 42389); ACL Anthology PDF re-opened 2026-12-28"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read. ACL Anthology PDF fetched and the changed bullets compared with it: believability is QTreat.5, a 7-point item given once per article after the comments (p. 42365; item text p. 42386; p. 42384 says the items rate a 20-comment thread once per article); all 20 comments from one source and only flagged ones badged (p. 42365); 69% reported less trust in labelled comments, QPost.29b, M = 1.99 with 3 as no change (p. 42367); base 502, 26% no change, 6% more trust (p. 42389); QPost.29 split, n = 233 against n = 61, d = 0.08, p = .57 (pp. 42368, 42389). All match. Both parts of the lead cured. Fixed in place: the range of 8 to 20 flagged comments (mean 16.3) is reported with the LGCM and MACM analysis and cannot hold for human threads, where 43 of 1,600 comments were flagged (p. 42376); the sentence now says so. Shared runs with the paper are strings of statistics plus one 6-token phrase. wording_check --offline --cross: 0 hits.", verdict: minor}
---
## Thesis
A coordinated team of language-model accounts, posting in a news comment section, does not move the average reader more than the same number of independent AI comments. It does pull in more readers who started out disagreeing, and it narrows the spread of opinion. A per-comment "Likely AI-generated" badge makes readers rate the comments as less believable but does not reliably stop the opinion shift.

Record: OpenAlex (verified_via) and Crossref (https://api.crossref.org/works/10.18653/2026.emnlp-main.1862) agree on title, five authors, venue and pages 42361-42391; Crossref gives Budapest, October 2026. Abstract read in OpenAlex. Full text read in the ACL Anthology PDF (https://aclanthology.org/2026.emnlp-main.1862.pdf, CC BY per OpenAlex). Page numbers below are the proceedings pages of that PDF.

## Method
- Online between-subjects experiment, 3 comment sources x 2 label settings, six conditions (p. 42363).
- Sources: real human Reddit comments; independently generated AI comments from 11 models with no shared context ("LGCM"); a coordinated multi-agent AI campaign ("MACM") with a central plan, assigned roles (weak "villain" opponents, "hero" rebutters, supporters, background), sequential writing that sees earlier comments, and hero comments given upper-quartile upvote scores (pp. 42362-42363).
- Both AI pipelines draw on 400-account persona pools and take timestamps and scores from Reddit distributions (p. 42363, Figure 1).
- Participants: 1,000 U.S. adults from CloudResearch Connect, quota-balanced at 30% Republican, 30% Democrat, 40% Independent, paid $6.00 for about 30 minutes; 165-168 per cell (p. 42364).
- Sample size set in advance to detect d = 0.15 at 80% power (p. 42364). I found no preregistration or OSF link in the full text (text search for "preregist", "registered", "OSF"). Label effects are called pre-specified at the source x direction level (p. 42365).
- Stimuli: 80 real r/news articles from early 2026, 20 per topic category, no outlets that AllSides rates Left or Right; each reader saw 5 articles with 20 comments each (p. 42364).
- AI comments were matched to each reader's baseline agreement and political orientation, then pushed in one of two directions, for the article's claim (promote) or against it (suppress) (p. 42365).
- Labels came from the authors' own detector (XDAC, from an earlier paper by the same lab). On the study corpus it had F1 = 90.2%, flagged 2.69% of human comments as AI, and caught 83.4% of LGCM and 81.0% of MACM comments (p. 42365).
- Outcome: agreement on a 7-point scale, change from before to after seeing comments, signed toward the campaign direction; opinion diversity = change in variance of agreement across readers (p. 42365). Mixed models with crossed participant and article intercepts, bootstrap intervals, Benjamini-Hochberg correction for the four label cells (p. 42365).

## Key findings
- AI comments moved readers toward the campaign: mean change +0.29 (LGCM) and +0.27 (MACM) on the 7-point scale, against +0.02 for human comments; d = 0.19 and 0.16 vs human, both p < .005 (p. 42366, Table 1).
- 32.9% of AI-exposed readers moved toward the campaign goal, against 24.9% with human comments (+8.0 points, p < .001) (p. 42366).
- Coordinated and independent AI did not differ on the whole sample (+0.27 vs +0.29, p = .781) (p. 42366).
- Among readers who started opposed to the campaign, the coordinated campaign was stronger (d = +0.17, p = .028); 55.2% of these readers moved with MACM vs 48.2% with LGCM and 46.4% with human comments (p. 42366).
- Only the coordinated campaign cut opinion diversity: variance fell 11.9% (bootstrap variance-ratio CI 0.83-0.93); independent AI showed no change (CI 0.94-1.07) (p. 42366, Table 1).
- Labels lowered perceived believability in all four source x direction cells (d = -0.26 to -0.34, all corrected p < .001) (p. 42367, Table 2). What was rated: believability is one item (QTreat.5), on a 7-point scale, answered once per article about the comments shown under it (p. 42365; item text on p. 42386, Appendix J.3). All 20 comments under an article came from one source, and in the label conditions only those the detector flagged wore the badge (p. 42365). The paper gives the count with its LGCM and MACM analysis: between 8 and 20 flagged comments per article, 16.3 on average (p. 42368). Human threads carried few badges, since the detector flagged 43 of the 1,600 human comments (Appendix D, p. 42376). So the rating is of the whole thread as displayed, badged and unbadged comments together. It is not a rating of the flagged comments alone.
- Readers said the label lowered their trust. In the survey after the session, 69% of the participants in the label conditions said the label had reduced their trust in labelled comments (QPost.29b; mean 1.99 on a scale from 1 to 5, with 3 meaning no change) (p. 42367). Appendix N gives the base, all 502 label-condition participants, and adds that 26% reported no change and 6% more trust (p. 42389). That stated distrust did not track resistance. On a separate 7-point item (QPost.29), readers of labelled AI comments who reported a large loss of trust (5 or above, n = 233) were not detectably less persuaded than those who reported little (3 or below, n = 61; d = 0.08, p = .57) (p. 42368; Appendix N, p. 42389).
- Labels did not cut the overall rate of campaign-direction change (33.2% to 32.7%; OR = 0.97, p = .76). By cell: one reduction (LGCM promote, d = -0.19), two nulls, one increase (MACM suppress, d = +0.19) (p. 42367).
- Without labels, readers told AI from human comments near chance (d' = 0.36); with labels d' = 1.07 (p. 42367).
- Readers' own written comments also shifted toward the campaign after AI exposure (d = 0.12 for each AI source), but this measure uses LLM coding and the same participants, so it is not independent of the rating result (p. 42380, Appendix G).
- Exploratory moderators: susceptibility was higher among Republicans, older adults and readers whose baselines were extreme; more AI-tool experience went with more, not less, susceptibility (pp. 42367-42368).
- The paper reports opinion change, not perceived majority. The authors read the variance drop as a false look of agreement; that is an inference, not a measured perception. Two self-report items on alignment with majority opinion are listed in the questionnaire (section J.4 starts on p. 42385; the items, QPost.6 and QPost.7, are on p. 42386), but I found no results for them in the text.

## Replication and critique
- Not retracted: OpenAlex `is_retracted` false; Crossref shows no update or correction relation (both checked 2026-12-13). OpenAlex lists 0 citing works, so no published critique or replication exists yet. No arXiv preprint found by title search.
- Single study, single exposure session. The authors say repeated exposure could build or fade the effect and is untested (p. 42370).
- The human condition is undirected, mixed-stance Reddit threads, while the AI conditions are directed campaigns. The authors state the human-vs-AI gap measures adding AI campaigns to existing talk, not whether AI out-persuades an equally directed human campaign (p. 42370). So this study gives no AI-versus-human persuader comparison at matched intent.
- The coordination contrast bundles planning, roles, context and upvote placement; the paper does not isolate which part drives dissenter conversion (p. 42370). Comment volume was not cost-matched.
- Labels came from an imperfect detector built by the same lab; there was no oracle-label arm (p. 42370).
- Online panel of U.S. adults, English only, an imitation Reddit interface, and articles from about two months of early 2026 (p. 42370).
- Many tests; the moderator analyses are labelled exploratory.
- On labels it agrees with [[rauchfleisch-2026-persuasive-intent-disclosure]], where an AI-identity disclosure left most of the persuasion in place. [[ballot-2026-chatbots-conspiracy-ai-label]] found a label mattered in a dialogue setting. The authors frame their result as early evidence for the swarm risk set out in [[schroeder-2026-ai-swarms]].
- Its nearest predecessor on comments and consensus is [[lewandowsky-2019-science-by-social-media]], which used human-written comments and measured perceived consensus directly.

## What it changes in the map
- Synthetic consensus: first controlled test with real readers that planted, coordinated AI comments narrow the spread of opinion and win over dissenters. It measures private agreement, not perceived majority share, and it does not vary the share of fake accounts, so the perceived-majority step stays untested.
- AI disclosure: adds a large, multi-cell result that per-comment labels lower believability without reliably lowering persuasion.
- AI persuasion edge: it shows AI comments beat an undirected human baseline in one sitting. It does not test AI against directed human persuaders or over weeks.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[synthetic-consensus]]`; claims: `[[troll-farms-shift-opinion]]`; cases: `[[ira-troll-farm-2016]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-ai-persuasion-attention-cap]]`, `[[hypothesis-ai-persuasion-edge-fades]]`, `[[hypothesis-synthetic-majority-perception]]`, `[[review]]`; mind: `[[08-ethics-line]]`, `[[detect-synthetic-consensus]]`; synthesis: `[[unified-model]]`; other notes: `[[jakesch-2023-ai-language-heuristics]]`, `[[schroeder-2026-ai-swarms]]`.

Of the cards, only [[synthetic-consensus]] cites it. Candidate cards, which do not cite it yet: [[ai-persuasion]] and [[social-proof]].
