---
id: affective-polarization
type: model-card
title: Affective polarization
branch: 7
grade: contested
sources: [iyengar-2012-affect-not-ideology, boxell-2024-cross-country-affective-polarization, boxell-2017-internet-use-polarization, holliday-2025-depolarization-hard, broockman-2022-affective-polarization-norms, piccardi-2025-feed-reranking, allcott-2024-deactivation-2020-election, allcott-2020-welfare-effects-social-media, rathje-2021-outgroup-animosity, asimovic-2021-facebook-deactivation-bosnia, asimovic-2023-deactivation-replication-cyprus, stray-2026-prosocial-ranking-challenge, rathje-2025-unfollowing-hyperpartisan-influencers, levy-2021-social-media-news-polarization, hobolt-2023-partisan-echo-chambers, fishkin-2021-america-one-room, yu-2024-partisanship-social-media, marks-2025-ingroup-solidarity-crises, martin-gutierrez-2024-in-party-love, gauthier-2026-x-feed-algorithm, guess-2023-feed-algorithms, nyhan-2023-like-minded-sources, jaidka-2026-elite-effect, lorenz-spreen-2022-digital-media-democracy]
related: [ingroup-and-outgroup, social-identity-theory, echo-chambers, group-polarization, engagement-ranking, moral-outrage, virality-drivers, homophily, collective-narcissism, demagoguery]
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-27
skeptic_recheck_4_p8: {date: 2026-12-26, checked: "git diff 944ad4b: one bullet changed, Best counter-evidence, Platforms as cause. Compared with the allcott-2020-welfare-effects-social-media note as it stands (Key findings; Replication and critique) and with the authors' copy fetched again today (https://web.stanford.edu/~gentzkow/research/facebook.pdf, 200, 121 pages). Table A12, OA p. 24: polarization index -0.16 SD, SE 0.04. Table A10, OA p. 22: party affective polarization -0.06 SD, SE 0.04, p 0.16; congenial news exposure -0.20 (SE 0.05) and issue polarization -0.10 (SE 0.04, p 0.01) are the two largest of the seven and the only two with p under 0.05; party anger p 0.18, Trump affective polarization p 0.96, belief polarization p 0.43, vote polarization p 0.91. Page 22 of the text says the same and calls the effects on party anger and party affective polarization not significant; p. 3 says affective polarization was not significantly reduced. So the sentence that neither US trial detected a change in party feeling holds, and so does the closing summary. The 2020 sentences are unchanged and match the allcott-2024 note (affective and issue polarization near zero). Grade contested, unchanged; every source in the list is verified true. validate.py: no grade-label warning. wording_check --offline --cross: 0 prose hits. Own 7-word run check of the new sentences against the authors' copy: no shared run.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: two Evidence bullets and one line of the crossfile_fix record changed. Hard-to-lower bullet compared with the Method and Key findings of the holliday-2025-depolarization-hard note (verified true): 77 treatments from 25 published studies, out-party warmth up 5.4 points (SE 0.4) on a scale of 101 points, decay within two weeks; the figure now names its measure and direction, and the bullet heading still fits because warmth up is animosity down. The dissenting one-week study is kept as that note records it. Hostile-content bullet compared with the Key findings of the rathje-2021-outgroup-animosity note (verified): 2,730,215 posts, out-group posts shared about twice as often as in-group posts; count and ratio unchanged. Record line: five words about the thermometer reworded, facts unchanged. Grade labels beside links equal the linked grades (validate.py: no label warning). wording_check --offline --cross: 0 prose hits.", verdict: pass}
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/fix-librarian-A-handoffs.md, theorist item 4 (the Holliday figure left its measure unnamed)'
  - 'work/wording-cross-report.md: lines 100 and 101 (three runs shared with the Rathje and Holliday abstracts) and one run in the crossfile_fix record (Piccardi abstract)'
  - 'Pass of 2026-12-26 (R4 part 3 and librarian-E handoffs): work/fix-librarian-E-handoffs.md, T4'
  opened:
  - 'Notes holliday-2025-depolarization-hard (Method; Key findings: out-party warmth rose by 5.4 points, SE 0.4, scale of 101 points; verified true, status draft, skeptic re-sign under way), rathje-2021-outgroup-animosity (Key findings) and piccardi-2025-feed-reranking (Key findings) read. No page outside the repository opened; no number changed.'
  - 'python3 tools/twins.py --slug holliday-2025-depolarization-hard: the only other copy of the 5.4 figure is frontier-feeds-and-polarization, fixed in the same pass.'
  - 'Pass of 2026-12-26 (R4 part 3 and librarian-E handoffs): note allcott-2020-welfare-effects-social-media read in full as it stands after the librarian extension of 2026-12-26, and read again after the skeptic re-sign of the same day (verified true, status verified; three small fixes by the skeptic, none to a figure used here): Method, Key findings, Replication and critique, What it changes in the map. Every 2018 figure and page locator in the new sentences is the note''s, and the locators are those of the authors'' copy, not the journal''s print. The theorist fetched that copy (https://web.stanford.edu/~gentzkow/research/facebook.pdf, 200, 121 pages by pdfinfo) for the copied-run check only and read no figure from it. python3 tools/twins.py --slug allcott-2020-welfare-effects-social-media: this card is the only copy in map; the two frontier copies were fixed in the same pass.'
  changes:
  - 'Evidence, hard-to-lower bullet: the 5.4 points now name the measure and direction (out-party warmth rose) and the standard error; the sentence on the pooled set reworded (77 treatments, 25 studies unchanged).'
  - 'Evidence, hostile-content bullet: the sharing comparison reworded (same finding).'
  - 'crossfile_fix record, resolved line: five words about the Piccardi thermometer reworded; nothing else in that record touched.'
  - 'Pass of 2026-12-26 (R4 part 3 and librarian-E handoffs): Best counter-evidence, Platforms as cause: the 2018 study no longer points the other way on this card measure. The sentence now gives the index drop (0.16 SD), names the two measures that carry it, and states the non-detection on party affective polarization alone (-0.06 SD, standard error 0.04, p = 0.16) with the note locators. The summary sentence now says a polarization index, and party feeling with no detected change. Grade unchanged (contested). The theorist_countersign line that calls the 2018 abstract silent on out-party feeling describes the abstract; the full text, as the note now records, reports a non-detection on that measure.'
  - 'Pass of 2026-12-26 (R4 part 3 and librarian-E handoffs): status verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
  run_check_r4_part3: 'python3 tools/wording_check.py --offline --cross --paths frontier map after the edit: no prose hit in this file. Own check, new sentences against the text of the authors'' copy of the 2018 paper, lower-case letter-and-digit tokens, 7 words: no shared run.'
glossary:
  affective polarization: the gap between warmth toward one's own party and warmth toward the other party
  ideological polarization: growing distance between camps on policy positions, a separate thing from dislike
  feeling thermometer: a survey scale, usually 0 to 100, on which people rate how warm they feel toward a group
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; each is verified: true and status verified after this batch. Re-fetched the abstracts of Iyengar 2012, Boxell 2024, Holliday 2025, Broockman 2022 and Allcott 2024: twelve countries with six falls, 77 treatments from 25 studies, 5.4 points, 12,341 participants, 19,857 and 15,585 users all match."
    - "Grade contested stands. The US rise has two independent teams but no replication or meta-analysis of the trend; causes and consequences are disputed; the nearest ledger claims are contested."
    - "No retraction flags on OpenAlex. Counter-evidence on consequences and platforms is stated fairly. Three rival explanations, ten sections, usable diagnostic questions. No trading instruction; out-group attack is framed as a risk, not a method."
  fixes:
    - "Evidence: 'gone within two weeks' overstated the abstract ('decays'); reworded, and the contrary durability study logged in the Holliday note added."
    - "Counter-evidence: added the correlational survey finding that opposes Broockman 2022, as logged in that note."
    - "Independence line: added the Lelkes overlap (Iyengar 2012 and Holliday 2025) and the Gentzkow overlap (Boxell papers and Allcott 2024)."
    - "Real example: 'paid' was not traceable to the abstract; replaced with 'randomly assigned'."
    - "How it fails: 'larger or longer' changed to 'substantially larger or longer' to match the abstract."
    - "Red-team re-audit 2026-12-13, verdict minor. All eight abstracts re-fetched on OpenAlex, plus Hall 2025 and Kingzette 2021; numbers match. Fixed: mechanism step 3 tracked the Iyengar abstract and stated a correlational finding as fact, reworded; Piccardi effect changed from 'roughly 2' to 'a little more than 2' points to match the Science abstract; the Markets line was unsourced and in tension with Broockman 2022, now hedged and cited."
    - "Second red-team re-audit 2026-12-13, verdict minor. Abstracts of all eight sources plus Allcott 2020, Hall 2025 and Kingzette 2021 re-fetched on OpenAlex; every number matches. Fixed: the Markets line stated a null on economic perceptions that the Broockman abstract does not report separately, now worded to what the abstract says; the platform counter-evidence left out the 2018 deactivation study that found lower polarization, now added with its note in sources; the Real example conclusion narrowed to the largest test."
crossfile_fix:
  - date: 2026-12-14
    agent: theorist
    where: "Best counter-evidence, Platforms as cause bullet; Real example"
    changed: "Both deactivation sentences now give the scope of allcott-2024: samples of 19,857 Facebook and 15,585 Instagram users who spent more than 15 minutes a day on the platform; 27% asked to stay off for 6 weeks; control group stayed off for 1 week. Real example no longer implies the whole samples left; its closing line now reads 'a six-week break by heavier users' instead of 'platform use as a whole'. Grade contested kept. Status set to draft, reviewer_agent cleared."
    why: "allcott-2024-deactivation-2020-election corrected in red-team round 4 (Thesis, Method, What it changes); frontier/review.md section 2 and frontier-feeds-and-polarization Shown item 2 carry the same scope."
    resolved: "2026-12-14, skeptic, verdict minor, verified; grade contested kept. Platforms-as-cause bullet and Real example checked against the allcott-2024 note (Thesis, Method) and the full text (Europe PMC fullTextXML for PMC11126999; introduction para 3, Experimental Design para 4, Empirical Strategy para 2): 19,857 and 15,585, over 15 min a day, 27% (about a quarter) to 6 weeks, control off 1 week, polarization effects close to zero (abstract). Smaller earlier study traced to the allcott-2020 note. Piccardi line re-checked against its OpenAlex abstract: 10 days, 1,256, X, 2024, preregistered, a shift of over 2 points on the thermometer, which runs to 100. Fixed in place: Piccardi sentence shared an 8-word run with the abstract, reworded; Real example said affective polarization did not move, now near zero to match the abstract; the closing line now names the one-week comparison break so the conclusion carries the same scope as the sentences before it."
theorist_fix_r5b:
  date: 2026-12-19
  agent: theorist
  scope: "Theorist fix pass 2, gate 5 (work/gate5/theorist-pass2.md), item 11."
  changes:
    - "Best counter-evidence, Platforms as cause: the two non-US deactivation trials added. Bosnia: outgroup regard 0.24 SD lower among 353 completers (asimovic-2021-facebook-deactivation-bosnia, Method and Key findings). Cyprus: zero main effect not rejected (asimovic-2023-deactivation-replication-cyprus, Key findings, abstract only). Stated as ethnic outgroup regard, not party feeling, and as one lab."
    - "Independence bullet: the two trials are one line of evidence. sources: both notes added."
    - "asimovic-2023-deactivation-replication-cyprus was verified: true and status: draft on 2026-12-19 (the librarian added a data-deposit paragraph to Method; Key findings unchanged) when this was written."
    - "Grade unchanged: contested."
recheck_r5:
  date: 2026-12-19
  auditor: skeptic
  verdict: minor
  scope: "Skeptic recheck of theorist_fix_r5b (two non-US deactivation trials), plus card template and grade."
  checked:
    - "asimovic-2021 note re-read: one week off Facebook in July 2019, 353 endline completers (159 treated, 194 control), outgroup regard index down 0.24 SD. asimovic-2023 note (verified: true, status: verified on 2026-12-19) and its abstract re-opened at OpenAlex: preregistered rerun in Cyprus, null of no effect not rejected. The card states both as ethnic outgroup regard, not party feeling, and as one lab. Match."
    - "allcott-2020 abstract re-opened at OpenAlex: it reports lower political polarization, without saying that out-party feeling warmed."
    - "Template: all ten sections present. Grade contested still fits and matches the nearest ledger claims. All 11 sources verified: true and status: verified. No 7-word run with the four abstracts opened."
    - "Twins: ledger claim algorithms-drive-polarization and frontier-feeds-and-polarization describe the two trials the same way (Bosnia worsened outgroup regard; Cyprus main effect not distinguishable from zero)."
  fixes:
    - "Best counter-evidence: 'a break from a platform has warmed feeling toward the other side, left it unchanged, or cooled it' overstated the 2018 result, which the note records as lower political polarization; reworded to 'lowered a polarization measure, left the measure unchanged, or lowered regard for the other group'."
    - "Independence bullet: one sentence added. Tucker is an author of both ethnic-setting trials and of the 2020 deactivation study, whose outside scholars he co-led (asimovic-2021 note, Replication and critique, the 2026 PNAS correction; allcott-2024 author list)."
theorist_countersign:
  date: 2026-12-19
  agent: theorist
  verdict: countersigned
  scope: "Second key on the two sentences the skeptic added or rewrote in recheck_r5. status: verified and reviewer_agent: skeptic left as they were."
  sources_opened:
    - "Notes read in full: allcott-2020-welfare-effects-social-media, allcott-2024-deactivation-2020-election, asimovic-2021-facebook-deactivation-bosnia, asimovic-2023-deactivation-replication-cyprus. All four are verified: true and status: verified."
    - "Crossref records and abstracts re-opened for 10.1257/aer.20190658, 10.1073/pnas.2321584121, 10.1073/pnas.2022819118 and 10.1177/20531680231205157."
    - "The 2026 PNAS correction to the Bosnia paper, read through NCBI efetch (PMC13187782); Europe PMC returned 503 on 2026-12-19."
  checked:
    - "Best counter-evidence, the summary sentence ('lowered a polarization measure, left the measure unchanged, or lowered regard for the other group'). 2018 study: the abstract reports lower political polarization and says nothing about warmer out-party feeling, so the skeptic's rewording is the right scope (allcott-2020, Key findings). 2020 study: effects on affective and issue polarization precisely estimated and close to zero (allcott-2024, Key findings; abstract). Bosnia: outgroup regard 0.24 SD lower, 353 completers (asimovic-2021, Method and Key findings; the abstract gives the direction). Cyprus: null of no effect not rejected (asimovic-2023, Key findings; abstract). 'Left the measure unchanged' covers a near-zero estimate and a null not rejected; the sentences before it give each result exactly."
    - "Independence bullet, the Tucker sentence. Tucker is an author of both ethnic-setting trials and of the 2020 deactivation study (Crossref author lists: 4, 3 and 32 authors). The correction names him as one of two heads of the outside academic team of the 2020 Facebook and Instagram election study, and the note records it (asimovic-2021, Replication and critique)."
    - "Grade. contested follows the rules: the US rise has two verified, independent sources (iyengar-2012, boxell-2024), but neither is a replication, a meta-analysis or a large preregistered study of the trend; the one meta-analysis among the sources (holliday-2025) pools treatments, not the trend; causes and consequences have evidence on both sides. All 11 sources are verified: true and status: verified. All ten template sections are present."
    - "Copying: no 7-word or 6-word run shared between this card's body and the four abstracts or the correction text (script check)."
  fixes:
    - "Independence bullet: 'co-led its outside scholars' attached the role to the deactivation study. The correction and the note attach it to the whole 2020 election research project, of which that study is one paper. Reworded to say so."
redteam_fix_r1: {date: 2026-12-27, changed: "Reranking bullet: baseline and reranking days, preprint intervals and the overlapping follow-up added; the ranked-feed nulls and the engagement boundary added from their notes; Real example brought into line (work/redteam-r1-C2.md, unit 7)."}
carryback_p8: {date: 2026-12-27, added: [stray-2026-prosocial-ranking-challenge, rathje-2025-unfollowing-hyperpartisan-influencers, levy-2021-social-media-news-polarization, hobolt-2023-partisan-echo-chambers, fishkin-2021-america-one-room, yu-2024-partisanship-social-media, marks-2025-ingroup-solidarity-crises, martin-gutierrez-2024-in-party-love, gauthier-2026-x-feed-algorithm, guess-2023-feed-algorithms, nyhan-2023-like-minded-sources, jaidka-2026-elite-effect, lorenz-spreen-2022-digital-media-democracy], thin_lines_changed: 0}
---
## Claim
Partisans can grow to dislike the other camp without moving apart on policy, and this dislike has risen in the United States but not in every rich democracy.

## Mechanism
1. Party becomes a social identity, not only a set of policy views ([[social-identity-theory]]).
2. Identity splits the world into us and them ([[ingroup-and-outgroup]]). Warmth goes to the in-group. Distrust goes to the out-group.
3. Campaigns and partisan media attack the other side. People who see more of those attacks may come to hold a more lopsided picture of the other camp.
4. Posts about the enemy earn more shares than posts about one's own side. Posters learn this, and ranking systems can pick it up ([[engagement-ranking]], [[moral-outrage]]).
5. People picture the other side as its loudest elites, not as ordinary voters.
6. The gap in feeling widens. Policy distance does not have to change.

Steps 3 to 5 are proposed causes of the rise. Each is disputed.

## Boundary conditions
- Most evidence is from the United States. Trends elsewhere differ.
- The standard measure is a survey thermometer. It may capture dislike of party elites more than dislike of fellow citizens. A 2019 study found that people answering such questions think mostly of elites (Druckman and Levendusky, recorded in the iyengar-2012 note; no source note of its own).
- A shift in feeling is not a shift in behaviour. The step from dislike to political harm is the weakest link.

## Evidence
- Founding study. Pooled US surveys over time show Democrats and Republicans increasingly dislike each other. The link between that feeling and policy attitudes is inconsistent ([[iyengar-2012-affect-not-ideology]]). Size of the trend: not verified. The journal printed an erratum whose text has not been read (same note).
- Independent trend check. A second team measured twelve OECD countries over about forty years. The United States had the largest increase. Five countries rose less. Six fell ([[boxell-2024-cross-country-affective-polarization]]).
- Content can move it. A preregistered 10-day field experiment on X with 1,256 people reranked hostile political posts down or up. Out-party feeling moved by a little over 2 points on a 0-100 feeling thermometer, in opposite directions ([[piccardi-2025-feed-reranking]]). The 10 days were 3 of baseline and 7 of reranking, and in the preprint both 95% intervals come close to zero (0.15 to 4.06 and -4.79 to -0.17). They rest on 622 and 468 people who answered the end survey. A longer trial by an overlapping team ran five rankers on three platforms with 9,386 people. Pooled, the gap between in-party and out-party ratings fell by 1.5 points ([[stray-2026-prosocial-ranking-challenge]]; preprint, not independent). Two separate teams used other levers and found the same direction. Paying X users to unfollow hyperpartisan accounts for a month warmed out-party feeling (beta = 0.14), though the gap between the parties did not move significantly ([[rathje-2025-unfollowing-hyperpartisan-influencers]]; preprint). News from the other side in the Facebook feed lowered negative attitudes toward the opposing party ([[levy-2021-social-media-news-polarization]]).
- Talk can move it both ways. In a preregistered experiment in England, 30 minutes of discussion with fellow partisans raised affective polarization by about 5 points on a scale from -100 to +100, compared with mixed groups ([[hobolt-2023-partisan-echo-chambers]]). In the United States, a moderated weekend with balanced briefings and mixed groups lowered it by a large amount ([[fishkin-2021-america-one-room]]; run by the method's own developers).
- Hostile content travels. In 2,730,215 posts from news media and members of Congress, a post about the out-group drew roughly double the shares of a post about the in-group ([[rathje-2021-outgroup-animosity]]). Observational; elite accounts only. A different team found the same direction in 1,195,844 tweets from 564 US political figures ([[yu-2024-partisanship-social-media]]). It has limits. After the July 2024 crises of each US party, posts of in-group solidarity led instead ([[marks-2025-ingroup-solidarity-crises]]), and on Spanish Twitter communities sharing in-party content spread it more efficiently than hostile ones ([[martin-gutierrez-2024-in-party-love]]).
- It is hard to lower. A meta-analysis pooled 77 treatments taken from 25 published studies. On average out-party warmth rose by 5.4 points (SE 0.4), on a thermometer with 101 points, and the gain decayed within two weeks ([[holliday-2025-depolarization-hard]], Method and Key findings). One longitudinal experiment logged in that note disagrees: three brief treatments over a week had effects lasting at least a month.

## Best counter-evidence
- Consequences. Five survey experiments with 12,341 participants moved affective polarization a lot and found no change in many feared outcomes, such as excusing norm violations or opposing compromise ([[broockman-2022-affective-polarization-norms]]). The manipulations were brief. A megastudy by another team, with 32,059 participants, fits: the treatments that best lowered animosity were not the ones that best lowered support for undemocratic practices (Voelkel and colleagues 2024, recorded in that note; no source note of its own). Correlational survey work logged in that note points the other way: polarized partisans backed or opposed constitutional protections depending on which party held power.
- Platforms as cause. A randomized deactivation test ran before the 2020 US election. Its Facebook sample (19,857 users) and Instagram sample (15,585 users) were people who spent more than 15 minutes a day on the platform. The 27% asked to stay off for 6 weeks were compared with a control group that stayed off for 1 week, and the effects on affective polarization were near zero ([[allcott-2024-deactivation-2020-election]], Thesis and Method). The test does not cover light users or compare a break with no break. An earlier, smaller study by an overlapping team found that four weeks off Facebook before the 2018 midterm election lowered an index of political polarization by 0.16 SD (standard error 0.04). The index has seven measures; its largest moves, and the significant ones, were in exposure to congenial news and in issue polarization. On party affective polarization alone, the gap in warmth between one's own party and the other, that trial did not detect an effect: -0.06 SD, standard error 0.04, p = 0.16 ([[allcott-2020-welfare-effects-social-media]], Key findings; authors' copy of the full text, pp. 3, 22; Tables A10 and A12, OA pp. 22 and 24; the journal's print was not opened). So on this card's measure the 2018 trial does not point the other way: neither US trial detected a change in party feeling. What the larger study did not repeat is the drop in issue polarization: its effects on affective and issue polarization were both close to zero (same note, Replication and critique). Outside the United States, one lab ran two deactivation trials in ethnically divided societies; they measure regard for the other ethnic group, not party feeling. In Bosnia and Herzegovina, a week off Facebook left outgroup regard 0.24 SD lower, not higher, among 353 people who finished ([[asimovic-2021-facebook-deactivation-bosnia]], Method and Key findings). A preregistered rerun in Cyprus could not reject a zero main effect ([[asimovic-2023-deactivation-replication-cyprus]], Key findings, from the abstract). Across these studies a break from a platform has lowered a polarization index, left party feeling with no detected change, or lowered regard for the other group. US polarization grew most among older groups that use the internet least ([[boxell-2017-internet-use-polarization]]).
- Ranking as cause. Moving 4,965 X users onto or off the platform's ranked feed for about 7 weeks left affective polarization unchanged in both directions ([[gauthier-2026-x-feed-algorithm]]). A time-ordered feed on Facebook and Instagram for 3 months also changed nothing on this measure ([[guess-2023-feed-algorithms]]; two errata unread), and neither did fewer posts from like-minded sources ([[nyhan-2023-like-minded-sources]]; same project). Hiding political leaders from X timelines for about a month cut partisan posts and left affective polarization where it was ([[jaidka-2026-elite-effect]]; preprint, with the arms recruited at different times). That speaks against steps 4 and 5 as strong short-run causes.
- The wider literature leans the other way. A systematic review links digital media use to more polarization, more strongly in established democracies, and an outside team's update kept that direction ([[lorenz-spreen-2022-digital-media-democracy]]). It mixes causal and correlational studies and covers digital media in general.
- Independence. Holliday and Broockman share an author (Westwood). Holliday and Iyengar share an author (Lelkes). The two Boxell papers share a team, and Gentzkow is also an author of the deactivation study. The Bosnia and Cyprus trials share a lead author and lab, so they are one line of evidence. Tucker, an author of both, is also an author of the 2020 deactivation study and co-led the outside scholars of the 2020 election research project that study belongs to, so the three are not fully separate teams ([[asimovic-2021-facebook-deactivation-bosnia]], Replication and critique; [[allcott-2024-deactivation-2020-election]], author list).
- The ledger has no claim for the rise itself. The nearest claims, [[algorithms-drive-polarization]] and [[moral-outgroup-content-spreads-further]], are contested. So is this card: the US rise has two independent sources, but neither is a replication or meta-analysis of the trend, and causes and consequences are both in dispute.

## Rival explanations
- Independent people responding to the same signal. Party elites did grow more hostile and more distinct. Voters may each be reacting to real elite behaviour.
- Selection, not influence. People sorted into parties that match their race, religion and region. The parties look more alien because their membership changed, not because media made anyone angrier.
- Measurement artifact. If respondents think of politicians when rating a party, the rise is partly rising dislike of elites.

## Real example
The 2020 US election. Researchers working with Meta recruited people who spent more than 15 minutes a day on Facebook or Instagram. They randomly picked about a quarter of them to leave for 6 weeks before the vote; the rest left for 1 week. Against that control, the effect on affective polarization was near zero ([[allcott-2024-deactivation-2020-election]]). Four years later, during the 2024 campaign, an outside team reranked hostile posts on X and did move it, by a little more than 2 points ([[piccardi-2025-feed-reranking]]). Read together: specific hostile content matters a little. A six-week break by heavier users, set against a one-week break, showed no short-run effect in the largest test, and switching a platform's own ranking on or off showed none either ([[gauthier-2026-x-feed-algorithm]]).

## How to use it
- Analysis: say which polarization you mean. Dislike and policy distance are separate measures with separate trends.
- Marketing and sales: a brand that takes a party-coded stance should expect the reaction to follow identity, not product quality. Test with real customer data before assuming a boycott or a rally.
- Messaging: out-group attack earns reach. That describes a risk, not a method; see [[pile-ons]] and [[demagoguery]].
- Markets: party-split readings of economic sentiment may be partly expressive. No source here measures that. Misperceiving the economy is one of the feared outcomes the experiments set out to test, and they found no evidence of change in many political outcomes ([[broockman-2022-affective-polarization-norms]]). The abstract does not report the economy result separately. No trading instruction follows.

## How it fails or backfires
- Treating dislike as the cause of every democratic problem. Lowering it in experiments did not restore support for norms.
- Blaming one technology. The cross-country and age-group trends do not fit a simple internet story.
- Expecting a quick fix. Stacking or repeating treatments did not make the drop substantially larger or longer ([[holliday-2025-depolarization-hard]]).

## Diagnostic questions
1. Is the measure feeling toward the other side, or distance on issues?
2. Does the survey item ask about party elites or about ordinary voters?
3. Did the trend start before the proposed cause, and does it appear in groups with low exposure to that cause?
4. Does the same cause exist in countries where polarization fell?
5. Is there evidence of changed behaviour, or only changed thermometer scores?
