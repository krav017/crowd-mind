---
id: prebunking
type: model-card
title: Prebunking
branch: 7
grade: contested
sources: [mcguire-1961-belief-defense-immunity, banas-2010-inoculation-meta, roozenbeek-2022-inoculation-videos, lu-2023-inoculation-meta, higham-2024-difference-scores-discernment, simchon-2026-inoculation-sdt-meta, modirrousta-galian-2023-gamified-inoculation, capewell-2024-decay-without-posttest, maertens-2025-booster-shots, maertens-2021-long-term-inoculation, tay-2026-short-format-claims]
related: [inoculation-theory, debunking, misinformation-spread, conspiracy-belief, epistemic-vigilance, propaganda, source-credibility, ai-persuasion]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD: the Sun 2025 sentence against the higham-2024 note that records it and the preprint abstract opened at OpenAlex (10.21203/rs.3.rs-6660774/v1): individual data of 30 experiments and 30,530 people, stricter but no better at telling true from false, a gain after three to four weeks beside the stricter threshold: match. Worded as second hand. The line on no neutral party now follows from an outside preprint and stays fair. In step with the ledger claim prebunking-durability. Grade contested unchanged. All 11 sources verified and cited, 6 units. carryback.py at score 3 read. wording_check offline cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f read in full. The three failed lines are cured. Compared with the roozenbeek-2022 note (verified today): two of the five videos ran on YouTube, 22,632 participants, one question within 24 hours, median 18.4 hours, h = 0.09 over six items against a registered minimum of 0.10, 0.13 and 0.05 by video, duration not studied, Google Jigsaw funding and design role, the 2025 re-run by the critics' lab. Compared with the lu-2023 note: sharing intention d = -0.35 (-0.79 to 0.09) and the timing cells. Agrees with the ledger claim prebunking-durability. Grade and Claim kept. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  prebunking: warning people about a false claim or a manipulation technique before they meet it
  technique-based prebunk: a prebunk that teaches a manipulation move, such as scapegoating, instead of rebutting one claim
  testing effect: the memory gain from being quizzed on a lesson, which here acts as a hidden reminder
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; each is verified: true and status verified. Re-fetched the abstracts of Roozenbeek 2022, Capewell 2024, Lu 2023 and Maertens 2025: 6,464 and 22,632, 503 and 673 with d = 0.416 and 0.010, 42 studies with 42,530 and d = 0.20, 11,759 and one month all match."
    - "Grade contested stands and equals the ledger claim prebunking-durability. Most modern evidence is one research group; the outside meta-analysis has a published critique. McGuire 1961 is framed as history and not read at source."
    - "No retraction flags on OpenAlex. Decay and response-bias critiques are stated fairly, with the reply and its conflict of interest. Five rival explanations, ten sections, usable diagnostic questions. The marketing line requires true examples and a named source."
critscan_fix:
  - date: 2026-12-14
    agent: theorist
    where: "Evidence (Modern scale, Outside pool, Grade), Real example; sources adds higham-2024-difference-scores-discernment"
    changed: "Roozenbeek 2022 sharing gains restated as choices inside study tasks, with the 2025 Twitter/X field test (no change in posting or retweeting, about 7.5% exposed). Lu 2023 restated: false-item credibility d = -0.36 kept; discernment d = 0.20 named as a difference score under dispute (Higham 2024, Modirrousta-Galian 2023); Loughnan letter scope widened to five of six pooled outcomes and the moderator. Grade paragraph no longer counts two independent meta-analyses. Grade stays contested."
    why: "lu-2023-inoculation-meta failed red-team round 3 and was corrected; roozenbeek-2022-inoculation-videos gained a field test in the critique scan."
    resolved: "2026-12-14, skeptic, verdict minor. Re-read the lu-2023, higham-2024, roozenbeek-2022, modirrousta-galian-2023 and simchon-2026 notes as they now stand, and re-fetched at OpenAlex the abstracts of Lu 2023, Higham 2024, Roozenbeek 2022, the RSOS 2025 field study (10.1098/rsos.251377) and the Loughnan letter. Every changed sentence matches: 967,640 targeted users (the card does not call them prior misinformation sharers; the note records them as followers of 3,829 accounts with Birdwatch-flagged tweets), no meaningful change in posting or retweeting, about 7.5% exposed, results that flip with the analysis window; d = -0.36 (-0.50 to -0.23) and d = 0.20 (0.13 to 0.28) as a difference score; the letter reaching five of six pooled outcomes and the moderator; 35.7% of weight. Grade contested equals the ledger claim prebunking-durability. No other line overstates lu-2023 or roozenbeek-2022. No 7-word run shared with any abstract except statistics. Frontmatter parses with no duplicate keys. Fixed in place: 'No one has re-run Lu's pool' narrowed to the cited reanalyses; Real example 'no change' corrected to 'no meaningful change', as the field-study abstract says."
redteam_fix_r1: {date: 2026-12-27, changed: "Best counter-evidence, Decay bullet: the two d values are now given as study 1 figures, study 2 as a similar result, from the capewell-2024 note; maertens-2021 added (work/redteam-r1-C2.md, unit 5)."}
carryback_p8: {date: 2026-12-27, added: [maertens-2021-long-term-inoculation, tay-2026-short-format-claims], thin_lines_changed: 0, r2_handon: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "Decay bullet: all three timing cells of the lu-2023 pool given, in line with the ledger claim prebunking-durability; Pennycook 2024 marked as an overlapping team; Claim checked and unchanged"}, r2_sign58: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "YouTube field study: two of the five videos ran, one question within 24 hours, h = 0.09 against a registered minimum of 0.10, duration not studied, Google Jigsaw funding and design role stated; the null on sharing intention in the outside pool added; claim and grade untouched"}, r3_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "The reply bullet: the outside pooled preprint by Sun and colleagues 2025 added as recorded in the higham-2024 note"}, r7_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "Decay and blanket-doubt bullets: the 2026 Instagram field study and the Dutch Bad News trial added as outside finds without weight; both opened 2026-12-27 (full text; abstract); grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Both bullets against the capewell-2024 and roozenbeek-2022 notes, the 2026 Instagram study read in full and the abstract of the Dutch trial (2,010). Outside finds marked as without a note and without weight. Contested stands. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
---
## Claim
Warning people about a manipulation technique before they meet it improves their ability to spot it right away, but the gain fades within days to months unless it is refreshed.

## Mechanism
1. Warn. Tell the audience that someone will try to mislead them.
2. Show a weak dose. Present a mild example of the technique or claim.
3. Rebut. Explain why the example misleads.
4. Rehearse. A quiz or practice round right after the lesson fixes it in memory.
5. Encounter. Later, the person meets the real thing and recognises the move.
6. Forget. Memory of the lesson fades. Without a reminder, so does the protection.

Prebunking is the applied, misinformation-era form of [[inoculation-theory]].

## Boundary conditions
- It needs lead time. It cannot be used after the false claim has landed. Then see [[debunking]].
- Technique lessons protect against the techniques taught. Transfer to judging real true and false headlines is less clear.
- Passive viewing at scale lacks the rehearsal step that the lasting effects depend on.
- Games appear to fade faster than text and video.

## Evidence
- Origin. The idea comes from laboratory work in 1961 on which prior defence best protects a belief ([[mcguire-1961-belief-defense-immunity]]). Its design and results were not read at source. Cite it as history.
- Classic pool. A meta-analysis of 54 cases found inoculation beat both supportive messages and no treatment. Resistance decayed after two weeks. Threat and involvement did not help, against the theory ([[banas-2010-inoculation-meta]]). Outcomes were attitudes, not news discernment.
- Modern scale. Seven preregistered studies tested short technique videos: six randomised studies with 6,464 participants and a YouTube field study with 22,632. Viewers recognised the techniques better, and their sharing choices inside the study tasks improved. On YouTube the gain was small, h = 0.09, just under the h = 0.10 the authors had registered as the smallest effect of interest. The abstract does not say how soon people were tested; on YouTube the one test question came within 24 hours. Google Jigsaw paid for the study and helped design the videos, and one author works there ([[roozenbeek-2022-inoculation-videos]], Key findings; Replication and critique). Spotting a technique is not the same as judging news. In five studies with 7,286 participants by Pennycook and colleagues (2024, recorded in the same note; no source note of its own; two of its authors also wrote the video paper, so it is not a fully outside test), an inoculation against emotional manipulation helped people spot the move but not tell true headlines from false, unless an accuracy prompt came with it. The YouTube study did not track what viewers later watched or shared. A 2025 field test ran one of the videos as Twitter/X ads aimed at 967,640 users and found no meaningful change in their posting or retweeting. Only about 7.5% of the targets were actually exposed, and results flipped with the analysis window, so the test was too noisy to settle the question (Replication and critique of the same note).
- Outside pool. A meta-analysis of 42 studies and 42,530 participants found that inoculation lowered the rated credibility of false items, d = -0.36 (95% CI -0.50 to -0.23; abstract) ([[lu-2023-inoculation-meta]]). The effect on the intention to share false items was not significant (d = -0.35, 95% CI -0.79 to 0.09). It also reports credibility discernment of d = 0.20 (95% CI 0.13 to 0.28), but that is a difference score: the mean rating of real items minus the mean rating of false items (Introduction; definition added by the 2025 correction). Such a score can rise when people only become readier to call anything false ([[higham-2024-difference-scores-discernment]]), and the same lab found that pattern for two games ([[modirrousta-galian-2023-gamified-inoculation]]). None of these reanalyses re-runs Lu's pool with a criterion-free measure. A 2025 letter also reports inclusion, extraction and coding errors that reach five of the six pooled outcomes and the active-versus-passive moderator; for example, at least 11 studies carrying 35.7% of the weight should have left the false-item credibility analysis. No author reply was found. Treat every pooled figure as provisional.
- Boosters. Five preregistered experiments with 11,759 participants found text and video can stay effective for one month and that memory boosters strengthen fading effects ([[maertens-2025-booster-shots]]).
- Grade. The immediate effect rests on the developers' own trials, a signal detection meta-analysis whose authors include two of the developers ([[simchon-2026-inoculation-sdt-meta]]), and one outside meta-analysis whose study set and discernment measure are both disputed ([[lu-2023-inoculation-meta]]). Durability has less support still. The ledger grades [[prebunking-durability]] as contested. The card stays contested.

## Best counter-evidence
- Decay. Two preregistered studies compared people tested right after the lesson with people tested only at 48 hours. In study 1 (a video, 503 participants) the gain held with the immediate test, d = 0.416, and was absent without it, d = 0.010. Study 2 (a game, 673 participants) gave much the same picture ([[capewell-2024-decay-without-posttest]]). An earlier set of three small experiments with the Bad News game (151, 194 and 170 participants) found the effect lasting at least 3 months with repeated tests, and no longer significant after 2 months without them ([[maertens-2021-long-term-inoculation]]). Both papers come from the developers' group. The outside pool settles nothing on timing. The drop in belief in false items was d = -0.37 at once (24 studies), -0.43 at one week (4 studies) and -0.19 at two weeks or more (3 studies), and the timing test was not significant ([[lu-2023-inoculation-meta]]). One outside find leans toward a longer effect and carries no weight here (van der Linden and colleagues 2026, no source note; see [[prebunking-durability]]). In this Instagram study by the developers, 66% of viewers named the technique in a one-question poll five months after a 19-second video, against 44% of controls. The groups were set by birth month, only people who had watched at least half the video counted as treated, and in the first round fewer than 1% of those reached replied.
- Blanket doubt. A reanalysis of five studies with signal detection methods found two inoculation games did not improve discrimination. Players called more of everything false ([[modirrousta-galian-2023-gamified-inoculation]]). The same critics' lab later re-ran one of those games in a preregistered test with 150 Indian participants and found no gain in discrimination once the headline sets were counterbalanced (Seabrooke and colleagues 2025, recorded in the roozenbeek-2022 note; no source note of its own). A 2026 trial of a Dutch version with 2,010 young people, by another team, leans the same way: false items were rated slightly less reliable, and discernment did not improve (den Elzen and colleagues, abstract only; no source note and no weight; see [[prebunking-durability]]).
- The reply. A reanalysis of 33 experiments and 37,025 participants found better discrimination and no rise in response bias ([[simchon-2026-inoculation-sdt-meta]]). Two of its authors built the interventions. An outside preprint sides with the critics: from the individual data of 30 experiments and 30,530 people, Sun and colleagues (2025) conclude that inoculation and media literacy training made people stricter but no better at telling true from false, although one further analysis shows a gain after three to four weeks, alongside the stricter threshold (recorded in the [[higham-2024-difference-scores-discernment]] note; no source note of its own). No neutral party has settled the dispute.
- Narrow outcome. A 2026 critique argues that rating short claims shows how people judge a short claim, not whether they are protected when a real decision is at stake ([[tay-2026-short-format-claims]]). It is an argument, not a test.

## Rival explanations
- Demand effects. Participants who just watched a lesson on manipulation guess what the researchers want and rate items to match.
- Response bias, not skill. The lesson raises general suspicion. Ratings of false items fall, and so do ratings of true items.
- Testing, not teaching. The practice quiz produces the lasting effect. The video or game alone does little.
- Selection, not influence. People who choose to play a media literacy game or watch to the end are already more careful. This applies to opt-in field use, not to the randomised studies.
- Independent people responding to the same signal. In the field, a news event that exposes a manipulation raises vigilance in treated and untreated people alike.

## Real example
Researchers made five short prebunking videos, one per technique, and ran two of them as advertisements on YouTube: one on emotional language, one on false dichotomies. The field study had 22,632 participants. Each was asked one test question within 24 hours, at a median of 18.4 hours. Viewers did slightly better than the control group, h = 0.09 over six questions. The false dichotomies video gave 0.13 and the emotional language video 0.05. The authors say they could not study how long the effect lasts ([[roozenbeek-2022-inoculation-videos]], Key findings; Replication and critique). When the same group later ran one of the videos as Twitter/X ads, it found no meaningful change in what targeted users posted or retweeted, though most targets never saw the ad.

## How to use it
- Analysis: before a predictable wave of false claims, such as an election or a product launch, ask whether the audience was warned and whether the warning was refreshed. Forecast short protection without boosters.
- Marketing and sales: tell customers in advance what misleading claims they are likely to hear and why those claims mislead. Use true examples and name yourself as the source. Repeat near the moment of exposure.
- Trading: retail crowds meet the same promotion techniques again and again. A warned crowd may discount them for a short time. This describes a mechanism, not a signal to act on.

## How it fails or backfires
- A single exposure can fade within two days when nobody is tested right after it.
- It can teach general cynicism, which also discounts true reports.
- A partisan sponsor turns the warning into one more message to distrust. See [[source-credibility]].

## Diagnostic questions
1. Did the warning arrive before the false claim, and by how many days?
2. Was there a practice step, or only passive viewing?
3. Was the lesson repeated?
4. Did the audience get better at telling true from false, or only more doubtful of everything?
5. Is the outcome technique recognition, belief, or sharing?
6. Who sponsored the prebunk, and does the audience trust that source?
